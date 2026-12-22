#!/usr/bin/env python3
"""Tell which bytes and bits change when a watched state changes, and what they hold before and after.

A watched state is one of the lines of the table given to `events.py` (ignition, selector, brake pedal...).
A field is one byte of an answer, or one bit of a byte that takes more than two values (when a byte takes
two values, all its moving bits change with it). A change is a pair of successive readings that differ:
it happened somewhere between the two reading times. Two readings of the same list are seconds apart, so
a change of a field and a change of a state "meet" when their two intervals overlap, or are less than
`--slack` seconds apart (1 by default: a field may be refreshed a little after the state it copies).

For each field and each recording the script counts, for every watched state:

    a/b   of the b changes of the state made while the field is read, a meet a change of the field
    c/d   of the d changes of the field made while the state is read, c meet a change of the state

and gives a verdict:

    constant            never changes in the recording
    follows <states>    every change of the field meets a change of the state and every change of the state
                        meets a change of the field, at least `--events` times (three by default)
    follows? <states>   the same with fewer changes of the state
    with <states>       the field changes only when the state does, but not each time (a bit that tells one
                        position of a selector, for instance)
    with states         every change of the field meets a change of some watched state, never the same one
    varies              some change of the field meets no change of a watched state: a live quantity, or a
                        state that no watched state explains

Several states often change together (ignition, wake-up, ready): the field is then given to each of them
and only a recording where they change apart can tell which one it copies.

The script also compares steady readings. `segment_states.py` cuts the recording into segments during
which no watched state is seen to change, separated by transition zones. A field "steps" across a zone
when its last reading in the segment before and its first reading in the segment after differ.

Tables written:

    state_follow.csv    one line per field and recording: readings, distinct values, changes, changes that
                        meet no watched state, zones covered (the field is read on both sides) and stepped,
                        the states it changes with (`name a/b c/d`, as above) and the verdict
    state_steps.csv     one line per step across a zone: recording, zone (number of the segment that
                        follows it), its times, the watched states that changed in it, target, service, id,
                        byte, bit (empty for the whole byte), old and new value, whether the field was
                        steady in the segment before and in the segment after, the readings on each side
                        and the times of the two readings compared
    state_matrix.csv    one line per request and recording: readings, distinct answers, changes of the
                        whole answer (its known bytes), those that meet no watched state, partners and
                        verdict of the whole answer, then bytes known, bytes per verdict, and the fields
                        that follow a watched state
    quiet_changes.csv   every change of the fields that change at most `--quiet` times in the recording
                        (12 by default): times of the two readings, old and new value, the changes of
                        watched states it meets. The lines that meet nothing are the place to look for a
                        setting that no watched state covers
    said_changes.csv    with announcements only: the quiet changes again, seen from each announcement. One
                        line per announcement and per quiet change made near it, with the number of changes
                        of the field in the recording, how many of them are near an announcement and how
                        many are not (`elsewhere`: a field that also changes when nothing is said does not
                        belong to what was said). An announcement near no quiet change keeps one line with
                        no field: nothing quiet moved

With `--announcements` (the table of `events.py`) and `--clocks` (a table `recording;lead`, the lead being
the recording's clock minus the true time, in seconds), the steps and the quiet changes get a column
`said`: the announcements made from `--after` seconds before the change to `--before` seconds after it,
once moved to the recording's clock. People announce before, while or after they act, and a slow list
sees the change late: the column is a hint for a reader, never a proof.

Usage:

    python3 tools/analysis/state_diffs.py --recordings <dir> --lists <dir> [<dir> ...] --watch <watch.csv> \
        --out <dir outside the repository> [--only <part of a file name> ...] [--merge <seconds>] \
        [--ignore <state> ...] [--events 3] [--quiet 12] [--slack 1] \
        [--announcements <announcements.csv> --clocks <clocks.csv> [--before 15] [--after 60]]

    python3 tools/analysis/state_diffs.py --self-test

Limits: a press shorter than the list period can be seen by the state and missed by the field, or the
reverse, and breaks a "follows"; a field read more slowly than the states change meets several of their
changes at once; a zone where a state leaves a value and comes back to it shows no step; a verdict is
about one recording, never about the car.

Privacy: the inputs and the tables hold values read on a car, so the script refuses to write inside a
git work tree. Standard library only.
"""
import argparse
import bisect
import collections
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings as bytes)
import events  # noqa: E402  (sibling script: watched states and their changes)
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)
import segment_states  # noqa: E402  (sibling script: segments and transition zones)

FOLLOW_FIELDS = ["recording", "target", "service", "id", "byte", "bit", "readings", "distinct", "changes",
                 "unexplained", "zones_covered", "zones_stepped", "partners", "verdict"]
STEP_FIELDS = ["recording", "zone", "zone_start", "zone_end", "zone_clock", "entered_by", "target", "service", "id",
               "byte", "bit", "old", "new", "steady_before", "steady_after", "readings_before", "readings_after",
               "before", "after", "said"]
MATRIX_FIELDS = ["recording", "target", "service", "id", "readings", "distinct", "changes", "unexplained", "partners",
                 "verdict", "bytes_known", "bytes_constant", "bytes_following", "bytes_with_states", "bytes_varying",
                 "follows"]
QUIET_FIELDS = ["recording", "target", "service", "id", "byte", "bit", "before", "after", "after_clock", "old", "new",
                "meets", "said"]
SAID_FIELDS = ["recording", "said_clock", "said", "target", "service", "id", "byte", "bit", "before", "after", "old",
               "new", "meets", "changes", "near", "elsewhere"]

Field = collections.namedtuple("Field", "byte bit series")              # bit is None for the whole byte
State = collections.namedtuple("State", "name first last changes befores afters")


def fields_of(request):
    """The bytes of a request, then the moving bits of each byte that takes more than two values."""
    found = []
    for place in request.places():
        series = [(time, reading[place]) for time, reading in zip(request.times, request.known) if place in reading]
        if not series:
            continue
        found.append(Field(place, None, series))
        values = {value for _, value in series}
        if len(values) <= 2:
            continue
        moving = 0
        for value in values:
            moving |= value ^ series[0][1]
        for bit in range(8):
            if moving >> bit & 1:
                found.append(Field(place, bit, [(time, value >> bit & 1) for time, value in series]))
    return found


def state_of(name, series):
    found = events.changes(series)
    return State(name, series[0][0], series[-1][0], found, [row[0] for row in found], [row[1] for row in found])


def meeting(befores, afters, low, high, slack):
    """Indexes of the sorted intervals (befores[i], afters[i]) that meet [low, high], `slack` apart at most."""
    index = bisect.bisect_left(afters, low - slack)
    found = []
    while index < len(befores) and befores[index] <= high + slack:
        found.append(index)
        index += 1
    return found


def compare(field_changes, first, last, states, slack):
    """Counts of the changes of a field against each state: {name: (a, b, c, d)}, and what each change meets."""
    befores = [row[0] for row in field_changes]
    afters = [row[1] for row in field_changes]
    counts = {}
    met = [[] for _ in field_changes]
    for state in states:
        a = b = c = d = 0
        for before, after, _, _ in state.changes:
            if first <= before and after <= last:
                b += 1
                a += bool(meeting(befores, afters, before, after, slack))
        for index, (before, after, _, _) in enumerate(field_changes):
            found = meeting(state.befores, state.afters, before, after, slack)
            met[index].extend((state.changes[i][0], state.name, state.changes[i][2], state.changes[i][3]) for i in found)
            if state.first <= before and after <= state.last:
                d += 1
                c += bool(found)
        if c:
            counts[state.name] = (a, b, c, d)
    return counts, [sorted(rows) for rows in met]


def judge(field_changes, counts, met, wanted):
    """(unexplained changes, partners text, verdict) of one field."""
    if not field_changes:
        return 0, "", "constant"
    total = len(field_changes)
    unexplained = sum(1 for rows in met if not rows)
    names = sorted(counts, key=lambda name: (-counts[name][2], -counts[name][0], name))
    partners = ", ".join("{} {}/{} {}/{}".format(name, *counts[name]) for name in names)
    if unexplained:
        return unexplained, partners, "varies"
    whole = [name for name in names if counts[name][2] == total and counts[name][3] == total]
    full = [name for name in whole if counts[name][0] == counts[name][1]]
    strong = [name for name in full if counts[name][1] >= wanted]
    if strong:
        return 0, partners, "follows " + "+".join(strong)
    if full:
        return 0, partners, "follows? " + "+".join(full)
    if whole:
        return 0, partners, "with " + "+".join(whole)
    return 0, partners, "with states"


def locate(times, start, end):
    """Indexes [low, high) of the readings whose time lies in [start, end]."""
    return bisect.bisect_left(times, start), bisect.bisect_right(times, end)


def study(field, segments):
    """Steps of one field across the zones. Returns (steps, covered).

    steps: [(segment index after the zone, old, new, steady before, steady after, readings before, after,
             time of the last reading before the zone, time of the first reading after it)]
    covered: indexes of the segments whose preceding zone has readings of the field on both sides
    """
    times = [time for time, _ in field.series]
    values = [value for _, value in field.series]
    spans = [locate(times, segment.start, segment.end) for segment in segments]
    steps, covered = [], []
    for index in range(1, len(spans)):
        (before_low, before_high), (low, high) = spans[index - 1], spans[index]
        if before_high > before_low and high > low:
            covered.append(index)
            old, new = values[before_high - 1], values[low]
            if old != new:
                steps.append((index, old, new, len(set(values[before_low:before_high])) == 1,
                              len(set(values[low:high])) == 1, before_high - before_low, high - low,
                              times[before_high - 1], times[low]))
    return steps, covered


def read_announcements(path, clocks_path):
    """{recording name: [(time on the recording's clock, label)]}, one entry per announcement."""
    leads = {row["recording"].strip(): float(row["lead"]) for row in events.read_table(clocks_path)
             if (row.get("lead") or "").strip()}
    found = collections.defaultdict(set)
    for row in events.read_table(path):
        name = row["recording"].strip()
        if name in leads and (row.get("time") or "").strip():
            label = " ".join(part for part in (row["time"].strip(), (row.get("step") or "").strip(),
                                               (row.get("text") or "").strip()) if part)
            found[name].add((events.seconds_of(row["time"]) + leads[name], label))
    return {name: sorted(rows) for name, rows in found.items()}


def near(announced, before, after, margin_before, margin_after):
    """The announcements made from margin_after before the change to margin_before after it: [(time, label)]."""
    return [(time, label) for time, label in announced if before - margin_after <= time <= after + margin_before]


def said_near(announced, before, after, margin_before, margin_after):
    """Labels of the announcements near a change, in one cell."""
    return " | ".join(label for _, label in near(announced, before, after, margin_before, margin_after))


def kind_of(verdict):
    if verdict == "constant":
        return "constant"
    if verdict.startswith("follows"):
        return "following"
    return "varying" if verdict == "varies" else "with_states"


def analyse(recording, watches, merge=0.0, ignore=(), wanted=3, quiet=12, slack=1.0, announced=(),
            margins=(15.0, 60.0)):
    """(follow rows, step rows, matrix rows, quiet rows, said rows) of one decoded recording."""
    segments, _ = segment_states.segments_of(recording, watches, merge, ignore)
    states = []
    for watch in watches:
        series = events.state_series(recording, watch) if watch.name not in ignore else []
        if series:
            states.append(state_of(watch.name, series))
    follow_rows, step_rows, matrix_rows, quiet_rows, said_rows = [], [], [], [], []
    for key in sorted(recording.requests):
        request = recording.requests[key]
        target, service, identifier = key
        base = {"recording": recording.name, "target": target, "service": service, "id": identifier}
        kinds = collections.Counter()
        following = []
        for field in fields_of(request):
            found = events.changes(field.series)
            counts, met = compare(found, field.series[0][0], field.series[-1][0], states, slack)
            unexplained, partners, verdict = judge(found, counts, met, wanted)
            steps, covered = study(field, segments)
            bit = "" if field.bit is None else field.bit
            place = f"{field.byte}" if field.bit is None else f"{field.byte}.{field.bit}"
            if field.bit is None:
                kinds[kind_of(verdict)] += 1
            if verdict.startswith("follows"):
                following.append(f"{place}: {verdict.partition(' ')[2]}{'?' if verdict.startswith('follows?') else ''}")
            follow_rows.append(dict(base, byte=field.byte, bit=bit, readings=len(field.series),
                                    distinct=len({value for _, value in field.series}), changes=len(found),
                                    unexplained=unexplained, zones_covered=len(covered), zones_stepped=len(steps),
                                    partners=partners, verdict=verdict))
            for index, old, new, steady_before, steady_after, count_before, count_after, before, after in steps:
                zone = segments[index].zone
                step_rows.append(dict(base, zone=index + 1, zone_start=f"{zone.start:.3f}", zone_end=f"{zone.end:.3f}",
                                      zone_clock=events.clock(zone.end),
                                      entered_by=", ".join(f"{name} {a}>{b}" for name, a, b in zone.changes),
                                      byte=field.byte, bit=bit, old=old, new=new, steady_before=int(steady_before),
                                      steady_after=int(steady_after), readings_before=count_before,
                                      readings_after=count_after, before=f"{before:.3f}", after=f"{after:.3f}",
                                      said=said_near(announced, before, after, *margins)))
            if 0 < len(found) <= quiet:
                heard = [near(announced, before, after, *margins) for before, after, _, _ in found]
                close = sum(1 for labels in heard if labels)
                for (before, after, old, new), rows, labels in zip(found, met, heard):
                    change = dict(base, byte=field.byte, bit=bit, before=f"{before:.3f}", after=f"{after:.3f}",
                                  old=old, new=new, meets=", ".join(f"{name} {a}>{b}" for _, name, a, b in rows))
                    quiet_rows.append(dict(change, after_clock=events.clock(after),
                                           said=" | ".join(label for _, label in labels)))
                    for time, label in labels:
                        said_rows.append((time, dict(change, said_clock=events.clock(time), said=label,
                                                     changes=len(found), near=close, elsewhere=len(found) - close)))
        answers = list(zip(request.times, request.answers()))
        found = events.changes(answers)
        counts, met = compare(found, answers[0][0], answers[-1][0], states, slack) if answers else ({}, [])
        unexplained, partners, verdict = judge(found, counts, met, wanted)
        matrix_rows.append(dict(base, readings=len(request.times), distinct=len({answer for _, answer in answers}),
                                changes=len(found), unexplained=unexplained, partners=partners, verdict=verdict,
                                bytes_known=sum(kinds.values()),
                                bytes_constant=kinds["constant"], bytes_following=kinds["following"],
                                bytes_with_states=kinds["with_states"], bytes_varying=kinds["varying"],
                                follows="; ".join(following)))
    told = {(time, row["said"]) for time, row in said_rows}
    said_rows.extend((time, {"recording": recording.name, "said_clock": events.clock(time), "said": label})
                     for time, label in announced if (time, label) not in told)
    said_rows.sort(key=lambda pair: (pair[0], pair[1]["said"], pair[1].get("target", ""), pair[1].get("id", ""),
                                     str(pair[1].get("byte", "")), str(pair[1].get("bit", ""))))
    return follow_rows, step_rows, matrix_rows, quiet_rows, [row for _, row in said_rows]


def run(recordings_dir, list_dirs, watch_path, out_dir, only=(), merge=0.0, ignore=(), wanted=3, quiet=12, slack=1.0,
        announcements_path=None, clocks_path=None, margins=(15.0, 60.0)):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    decode_recording.refuse_git_tree(out)
    lists = inventory_recordings.load_lists([pathlib.Path(folder) for folder in list_dirs])
    watches = events.read_watch(watch_path)
    announced = read_announcements(announcements_path, clocks_path) if announcements_path and clocks_path else {}
    formulas = {}
    tables = [[], [], [], [], []]
    for path in sorted(pathlib.Path(recordings_dir).glob("*.csv")):
        if only and not any(part in path.name for part in only):
            continue
        recording = decode_recording.load(path, lists, formulas)
        found = analyse(recording, watches, merge, ignore, wanted, quiet, slack, announced.get(path.name, ()), margins)
        for table, rows in zip(tables, found):
            table.extend(rows)
    for name, rows, fields in (("state_follow.csv", tables[0], FOLLOW_FIELDS), ("state_steps.csv", tables[1], STEP_FIELDS),
                               ("state_matrix.csv", tables[2], MATRIX_FIELDS), ("quiet_changes.csv", tables[3], QUIET_FIELDS),
                               ("said_changes.csv", tables[4], SAID_FIELDS)):
        if name != "said_changes.csv" or announced:
            decode_recording.write_table(out / name, rows, fields)
    return tables


def self_test():
    """Run on a made-up list and a made-up recording; every value is fictitious."""
    assert locate([1.0, 2.0, 3.0, 4.0], 2.0, 3.0) == (1, 3) and locate([1.0, 2.0], 5.0, 6.0) == (2, 2)
    assert meeting([10.0, 30.0], [12.0, 32.0], 12.5, 14.0, 1.0) == [0]      # half a second after the first one
    assert meeting([10.0, 30.0], [12.0, 32.0], 13.5, 14.0, 1.0) == []
    assert meeting([10.0, 30.0], [12.0, 32.0], 11.0, 31.0, 0.0) == [0, 1]
    assert said_near([(100.0, "a"), (200.0, "b")], 150.0, 152.0, 15.0, 60.0) == "a"
    assert said_near([(100.0, "a"), (200.0, "b")], 190.0, 192.0, 15.0, 60.0) == "b"
    assert said_near([(100.0, "a"), (200.0, "b")], 30.0, 32.0, 15.0, 60.0) == ""

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "T pedal [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A", "SkipCycles": 0},
            {"NM": "T lever [2222]", "HDR": "DADAF1", "CMD": "222222", "FR": "A", "SkipCycles": 0},
            {"NM": "T mirror [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "T noise [4444]", "HDR": "DADAF1", "CMD": "224444", "FR": "A", "SkipCycles": 0},
            {"NM": "T fixed [5555]", "HDR": "DADAF1", "CMD": "225555", "FR": "A", "SkipCycles": 0},
            {"NM": "T setting [6666]", "HDR": "DADAF1", "CMD": "226666", "FR": "A", "SkipCycles": 0},
            {"NM": "T reverse [7777]", "HDR": "DADAF1", "CMD": "227777", "FR": "A", "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8")
        # The pedal is pressed five times, the last press being seen by one reading only; the lever goes
        # from 3 to 4, to 2 and back to 3. In the mirror, bit 2 of the second byte copies the pedal, its
        # bit 0 changes once on its own, and the first byte copies the lever. "Reverse" is 1 when the
        # lever is on 2. The noise changes at every reading, the setting changes once while no watched
        # state moves.
        lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
        for index in range(110):
            now = 100 + 2 * index
            pedal = 1 if now % 40 >= 20 and now < 260 or now == 290 else 0
            lever = 3 if now < 270 else 4 if now < 300 else 2 if now < 310 else 3
            mirror = lever * 256 + 64 + 4 * pedal + (1 if now >= 280 else 0)
            setting = 9 if now >= 285 else 8
            lines.append(f'"{now}.0";"T pedal [1111]";"{pedal}";"";"1.5";"2.5";')
            lines.append(f'"{now}.1";"T lever [2222]";"{lever}";"";"1.5";"2.5";')
            lines.append(f'"{now}.2";"T mirror [3333]";"{mirror}";"";"1.5";"2.5";')
            lines.append(f'"{now}.3";"T noise [4444]";"{index % 7}";"";"1.5";"2.5";')
            lines.append(f'"{now}.4";"T fixed [5555]";"77";"";"1.5";"2.5";')
            lines.append(f'"{now}.5";"T setting [6666]";"{setting}";"";"1.5";"2.5";')
            lines.append(f'"{now}.6";"T reverse [7777]";"{int(lever == 2)}";"";"1.5";"2.5";')
        (tmp / "rec" / "2031-02-03_00-01-30_test.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
        (tmp / "watch.csv").write_text(
            "name;target;service;id;first_byte;width;mask;threshold;comment\n"
            "pedal;DA;22;1111;0;1;;;\n"
            "lever;DA;22;2222;0;1;;;\n", encoding="utf-8")
        follow, steps, matrix, quiet, said = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out")
        assert said == [] and not (tmp / "out" / "said_changes.csv").exists()
        verdict = {(row["id"], row["byte"], row["bit"]): row["verdict"] for row in follow}
        partners = {(row["id"], row["byte"], row["bit"]): row["partners"] for row in follow}
        assert verdict[("1111", 0, "")] == "follows pedal" and verdict[("2222", 0, "")] == "follows lever", verdict
        assert verdict[("3333", 0, "")] == "follows lever" and verdict[("3333", 0, 1)] == "with lever", verdict
        assert verdict[("3333", 0, 0)] == "with lever" and partners[("3333", 0, 0)] == "lever 2/3 2/2", partners
        assert verdict[("3333", 1, 2)] == "follows pedal" and partners[("3333", 1, 2)] == "pedal 9/9 9/9", partners
        assert verdict[("3333", 1, "")] == "varies" and verdict[("3333", 1, 0)] == "varies", verdict
        assert verdict[("4444", 0, "")] == "varies" and verdict[("5555", 0, "")] == "constant", verdict
        assert verdict[("6666", 0, "")] == "varies" and ("6666", 0, 0) not in verdict, verdict
        assert verdict[("7777", 0, "")] == "with lever" and partners[("7777", 0, "")] == "lever 2/3 2/2", partners
        # Steady readings: the press of the pedal seen by one reading leaves no step.
        mirror_steps = [(row["entered_by"], row["old"], row["new"]) for row in steps
                        if row["id"] == "3333" and row["byte"] == 1 and row["bit"] == 2]
        assert mirror_steps[:2] == [("pedal 1>0", 1, 0), ("pedal 0>1", 0, 1)] and len(mirror_steps) == 7, mirror_steps
        lever_steps = [(row["entered_by"], row["old"], row["new"]) for row in steps if row["id"] == "2222" and row["bit"] == ""]
        assert lever_steps == [("lever 3>4", 3, 4), ("lever 4>2", 4, 2), ("lever 2>3", 2, 3)], lever_steps
        by_id = {row["id"]: row for row in matrix}
        assert by_id["3333"]["bytes_following"] == 1 and by_id["3333"]["bytes_varying"] == 1, by_id["3333"]
        assert (by_id["3333"]["distinct"], by_id["3333"]["changes"], by_id["3333"]["unexplained"]) == (7, 13, 1)
        assert by_id["3333"]["verdict"] == "varies" and by_id["2222"]["verdict"] == "follows lever", by_id["3333"]
        assert by_id["5555"]["verdict"] == "constant" and by_id["5555"]["distinct"] == 1, by_id["5555"]
        assert by_id["3333"]["follows"] == "0: lever; 1.2: pedal", by_id["3333"]
        assert by_id["4444"]["bytes_varying"] == 1 and by_id["5555"]["bytes_constant"] == 1
        assert by_id["7777"]["bytes_with_states"] == 1
        setting = [(row["old"], row["new"], row["before"], row["meets"]) for row in quiet if row["id"] == "6666"]
        assert setting == [(8, 9, "284.500", "")], setting
        reverse = [(row["old"], row["new"], row["meets"]) for row in quiet if row["id"] == "7777"]
        assert reverse == [(0, 1, "lever 4>2"), (1, 0, "lever 2>3")], reverse
        nothing = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out", only=("no such file",))
        assert nothing == [[], [], [], [], []]
        # Announcements: the recording's clock is 20 s ahead; the setting was said to change 10 s before it did.
        (tmp / "said.csv").write_text(
            "recording;time;step;kind;signal;change;order;text;note\n"
            "2031-02-03_00-01-30_test.csv;00:04:15;T9;action;;;;setting changed;\n"
            "2031-02-03_00-01-30_test.csv;00:04:15;T9;action;lever;3>4;;setting changed;\n"
            "2031-02-03_00-01-30_test.csv;00:01:00;T1;action;;;;said before the first release;\n"
            "2031-02-03_00-01-30_test.csv;00:00:10;T0;action;;;;far from everything;\n", encoding="utf-8")
        (tmp / "clocks.csv").write_text("recording;lead\n2031-02-03_00-01-30_test.csv;20\n", encoding="utf-8")
        _, _, _, quiet, said = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out",
                                   announcements_path=tmp / "said.csv", clocks_path=tmp / "clocks.csv")
        assert [row["said"] for row in quiet if row["id"] == "6666"] == ["00:04:15 T9 setting changed"], quiet
        # Seen from the announcements: the setting changes once, near T9; of the nine changes of the pedal,
        # two are near T1 and two near T9; nothing quiet moves near T0.
        setting = [(row["said_clock"], row["old"], row["new"], row["changes"], row["near"], row["elsewhere"])
                   for row in said if row.get("id") == "6666"]
        assert setting == [("00:04:35", 8, 9, 1, 1, 0)], setting
        pedal = [(row["said"][9:11], row["changes"], row["near"], row["elsewhere"]) for row in said
                 if row.get("id") == "1111"]
        assert pedal == [("T1", 9, 4, 5)] * 2 + [("T9", 9, 4, 5)] * 2, pedal
        assert [row.get("id", "") for row in said if "T0" in row["said"]] == [""], said[:2]
        assert said[0]["said"].startswith("00:00:10 T0") and (tmp / "out" / "said_changes.csv").exists()
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--watch", help="table of the watched states, as for events.py")
    parser.add_argument("--only", nargs="*", default=[], help="keep the recordings whose name holds one of these")
    parser.add_argument("--merge", type=float, default=0.0, help="zones closer than this, in seconds, are merged")
    parser.add_argument("--ignore", nargs="*", default=[], help="watched states to leave out")
    parser.add_argument("--events", type=int, default=3, help="changes needed before a field is said to follow a state")
    parser.add_argument("--quiet", type=int, default=12, help="most changes a field may have to be listed as quiet")
    parser.add_argument("--slack", type=float, default=1.0, help="two changes meet when this close, in seconds")
    parser.add_argument("--announcements", help="table of the announcements, as for events.py")
    parser.add_argument("--clocks", help="table recording;lead (recording clock minus true time, in seconds)")
    parser.add_argument("--before", type=float, default=15.0, help="an announcement may follow the change by this much")
    parser.add_argument("--after", type=float, default=60.0, help="an announcement may precede the change by this much")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.watch and args.out):
        parser.error("--recordings, --lists, --watch and --out are required")
    if bool(args.announcements) != bool(args.clocks):
        parser.error("--announcements and --clocks go together")
    follow, steps, matrix, quiet, said = run(args.recordings, args.lists, args.watch, args.out, tuple(args.only),
                                             args.merge, tuple(args.ignore), args.events, args.quiet, args.slack,
                                             args.announcements, args.clocks, (args.before, args.after))
    print(f"{len({row['recording'] for row in matrix})} recordings, {len(matrix)} requests, {len(follow)} fields, "
          f"{len(steps)} steps across zones, {len(quiet)} changes of quiet fields, "
          f"{len({(row['recording'], row['said']) for row in said})} announcements")


if __name__ == "__main__":
    main()
