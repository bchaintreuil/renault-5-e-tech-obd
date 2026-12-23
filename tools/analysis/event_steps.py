#!/usr/bin/env python3
"""Check that a field changes at the events of one kind, and nowhere else.

A counter of starts or of reverse gears, and a latch that is set at one moment and cleared at another,
share a signature: the field keeps its value for minutes, and each of its changes falls on a change of
some state of the car. This script judges that signature for the fields named by hand in a table. It
reads the recordings for the field, and the table of events written by `events.py` for the states:

    --recordings, --lists   as for the other scripts of this folder
    --events                `events.csv` of `events.py`: the changes of the watched states, each one bounded
                            by the reading before it and the reading that shows it
    --checks                table written by hand, separated by `;`, one line per explanation:

    check        name of one word; the lines that share a name are the explanations of one field
    kind         behaviour (default) or note; a note is described and never judged
    field        <ECU>:<service>:<identifier>:<first byte>:<width>[:s], bytes counted from 0, `:s` when signed
    step         the changes of the field this line explains: `+1` (default: the field counts, one unit per
                 event), `+` (any increase, one unit), `*` (any change), or `<old>><new>` with `*` for any value
    signal       name of a watched state, as in the events table
    change       the changes of that state that are the events, `<old>><new>` with `*` for any value
    each         yes when every such event must come with such a step (a counter); empty when an event may
                 leave the field as it is (a latch that is already set)
    slack        seconds allowed between the bracket of a step and the bracket of an event (default 5)
    recordings   parts of file names, separated by spaces; empty for all the recordings
    comment      free text, without `;`

Rule. The readings of the field cut a recording into intervals. An interval over which the field changes
is a step: of as many units as the field moved for a line `+1`, of one unit otherwise. An event is known
within the bracket of two readings of its state. A unit and an event can go together when the line
describes that change of the field and the two brackets, the first widened by the slack, overlap. Units
and events are then matched one to one, as many as possible, the events of the lines marked `each` first.
An event whose bracket sticks out of the readings of the field (the field was last read before the state
was) can explain a step, but it is neither counted among the events nor missed.

    explained     units matched with an event
    unexplained   units left without an event: the field moved elsewhere, or in a way no line describes
    missed        events of a line marked `each` left without a unit, although the field was read before
                  and after them

Verdict, for each recording and for all of them together (`pooled`):

    fail          at least one unexplained unit or one missed event
    pass          none, and at least `--events` explained units (three by default)
    inconclusive  none, and fewer explained units
    noted         the kind is note

Between two recordings nothing is judged: what the car did there was not recorded. The difference of the
field from the end of a recording to the start of the next is only reported, for the reader.

Tables written:

    event-steps.csv                 one line per check and data set: readings, units, explained,
                                    unexplained, events seen, missed, verdict
    event-steps-<ecu>-by-did.csv    columns `did, passed, failed, inconclusive, noted`, as `grade_dids.py`
                                    reads them; every entry carries the tag `[behaviour]` or `[note]`
    steps/<check>.csv               with `--dump`: every step with the event matched to it

The tables hold values and times read on a car: the script refuses to write inside a git work tree.
Standard library only.

Usage:

    python3 tools/analysis/event_steps.py --recordings <dir> --lists <dir> [<dir> ...] \
        --events <events.csv> --checks <checks.csv> --out <dir outside the repository> [--dump]
    python3 tools/analysis/event_steps.py --self-test

Limits. A state that changes twice between two of its readings leaves no event: a step that falls there
is counted as unexplained, and has to be read by hand before it is called a contradiction. A field read
rarely gives wide brackets, which match more easily: the number of readings is in the table. Counting
the same events proves that two things happen together, not which one the field counts: two states that
always change together cannot be told apart. Three events are few.
"""
import argparse
import collections
import csv
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings, refusal to write inside a git work tree)
import inventory_recordings  # noqa: E402  (sibling script: sensor lists)
import pair_readings  # noqa: E402  (sibling script: how a series is named)

CHECK_FIELDS = ["check", "kind", "field", "step", "signal", "change", "each", "slack", "recordings", "comment"]
RESULT_FIELDS = ["check", "kind", "data", "field", "dids", "readings", "units", "explained", "unexplained",
                 "events", "missed", "since_previous", "verdict", "detail"]
BY_DID_FIELDS = ["did", "passed", "failed", "inconclusive", "noted"]
STEP_FIELDS = ["recording", "before", "after", "old", "new", "units", "explained", "signal", "event_before",
               "event_after", "event_old", "event_new"]
POOLED = "pooled"


def pattern(text, default):
    """('+1' | '+' | (old, new)) from the text of a step or of a change."""
    text = (text or default).strip()
    if text in ("+1", "+"):
        return text
    if text == "*":
        return ("*", "*")
    old, mark, new = text.partition(">")
    if not mark or not old.strip() or not new.strip():
        raise ValueError(f"a change is written <old>><new>, `+1`, `+` or `*`, got `{text}`")
    return (old.strip(), new.strip())


def units_of(step, old, new):
    """How many units the change old -> new of the field is worth for a line; 0 when the line does not describe it."""
    if step == "+1":
        return new - old if new > old else 0
    if step == "+":
        return 1 if new > old else 0
    return 1 if step[0] in ("*", str(old)) and step[1] in ("*", str(new)) else 0


class Line:
    def __init__(self, row):
        text = {field: (row.get(field) or "").strip() for field in CHECK_FIELDS}
        self.name, self.kind = text["check"], text["kind"] or "behaviour"
        if not self.name or " " in self.name:
            raise ValueError(f"a check needs a name of one word, got `{self.name}`")
        if self.kind not in ("behaviour", "note"):
            raise ValueError(f"{self.name}: kind is behaviour or note")
        self.field = pair_readings.Spec(text["field"])
        if self.field.sensor or self.field.transform or self.field.parts:
            raise ValueError(f"{self.name}: the field is the bytes of one request, without transform")
        self.step = pattern(text["step"], "+1")
        self.signal = text["signal"]
        self.change = pattern(text["change"], "*")
        if not self.signal or isinstance(self.change, str):
            raise ValueError(f"{self.name}: a line needs a signal and a change written <old>><new>")
        if text["each"] not in ("", "yes"):
            raise ValueError(f"{self.name}: each is yes or empty")
        self.each = text["each"] == "yes"
        self.slack = float(text["slack"]) if text["slack"] else 5.0
        self.recordings = text["recordings"].split()

    def wants(self, name):
        return not self.recordings or any(part in name for part in self.recordings)

    def takes(self, event):
        return (event["signal"] == self.signal and self.change[0] in ("*", event["old"])
                and self.change[1] in ("*", event["new"]))


def read_checks(path):
    """{check name: [Line]} in the order of the table."""
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    for index, row in enumerate(rows):
        if None in row:
            raise ValueError(f"{path}, line {index + 2}: more fields than the header (a semicolon in the comment?)")
    unknown = set(rows[0]) - set(CHECK_FIELDS) if rows else set()
    if unknown:
        raise ValueError(f"unknown columns in {path}: {', '.join(sorted(unknown))}")
    checks = collections.OrderedDict()
    for row in rows:
        if (row.get("check") or "").strip() and not row["check"].startswith("#"):
            line = Line(row)
            checks.setdefault(line.name, []).append(line)
    for name, lines in checks.items():
        if len({line.field.text for line in lines}) > 1 or len({line.kind for line in lines}) > 1:
            raise ValueError(f"{name}: the lines of one check share their field and their kind")
    return checks


def read_events(path):
    """{recording name: [event]}; an event keeps its signal, its bracket and its two values as text."""
    found = collections.defaultdict(list)
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            found[row["recording"]].append({"signal": row["signal"], "before": float(row["before"]),
                                            "after": float(row["after"]), "old": row["old"].strip(), "new": row["new"].strip()})
    return found


def match(units, events, can):
    """Largest one-to-one matching; `can(unit index, event index)` says which pairs may go together.

    Returns {unit index: event index}. Augmenting paths, started from the events in the order given: among
    the largest matchings, this one keeps the events that come first, so the caller lists first the events
    that must not be left out. The sizes are small."""
    taken = {}              # unit index: event index

    def place(event, seen):
        for unit in range(len(units)):
            if unit not in seen and can(unit, event):
                seen.add(unit)
                if unit not in taken or place(taken[unit], seen):
                    taken[unit] = event
                    return True
        return False
    for event in range(len(events)):
        place(event, set())
    return taken


def judge_recording(lines, series, events):
    """What one recording shows for one check: counts and the steps, for the dump."""
    steps = []              # (before, after, old, new)
    for (time0, value0), (time1, value1) in zip(series, series[1:]):
        if value1 != value0:
            steps.append((time0, time1, value0, value1))
    units = []              # (step index, lines that describe it)
    for index, (_, _, old, new) in enumerate(steps):
        worth = {place: units_of(line.step, old, new) for place, line in enumerate(lines)}
        most = max(worth.values(), default=0)
        described = [place for place, count in worth.items() if count]
        units += [(index, described)] * max(most, 1)
    first, last = (series[0][0], series[-1][0]) if series else (0.0, 0.0)
    seen = [(event, [place for place, line in enumerate(lines) if line.takes(event)]) for event in events]
    seen = [(event, places, first <= event["before"] and event["after"] <= last) for event, places in seen
            if places and event["after"] > first and event["before"] < last]
    seen.sort(key=lambda item: (not item[2], not any(lines[place].each for place in item[1]), item[0]["before"]))   # those that must show first

    def can(unit, event):
        index, described = units[unit]
        before, after = steps[index][0], steps[index][1]
        happening, places, _ = seen[event]
        return any(place in described and before - lines[place].slack < happening["after"]
                   and happening["before"] < after + lines[place].slack for place in places)
    pairs = match(units, seen, can)
    matched = set(pairs.values())
    missed = sum(1 for index, (_, places, whole) in enumerate(seen)
                 if whole and index not in matched and any(lines[place].each for place in places))
    dumped = []
    for unit, (index, _) in enumerate(units):
        before, after, old, new = steps[index]
        event = seen[pairs[unit]][0] if unit in pairs else None
        dumped.append({"before": before, "after": after, "old": old, "new": new, "units": 1,
                       "explained": "yes" if event else "no", "signal": event["signal"] if event else "",
                       "event_before": event["before"] if event else "", "event_after": event["after"] if event else "",
                       "event_old": event["old"] if event else "", "event_new": event["new"] if event else ""})
    return {"readings": len(series), "units": len(units), "explained": len(pairs), "unexplained": len(units) - len(pairs),
            "events": sum(1 for _, _, whole in seen if whole), "missed": missed}, dumped


def verdict_of(kind, counts, wanted):
    if counts["unexplained"] or counts["missed"]:
        found = "fail"
        detail = f"{counts['unexplained']} unit(s) without event, {counts['missed']} event(s) without step"
    elif counts["explained"] >= wanted:
        found, detail = "pass", f"{counts['explained']} unit(s), each at an event; nothing elsewhere"
    else:
        found, detail = "inconclusive", f"{counts['explained']} unit(s) at an event, {wanted} needed"
    if kind == "note":
        return "noted", f"{found}: {detail}"
    return found, detail


def run(recordings, checks, events, out_dir, wanted=3, dump=False):
    """`recordings` is [(name, decode_recording.Recording)] in time order; returns the lines of event-steps.csv."""
    out_dir = pathlib.Path(out_dir)
    results = []
    for name, lines in checks.items():
        field, kind = lines[0].field, lines[0].kind
        dids = f"{field.target}:{field.did}"
        total = collections.Counter()
        dumped, used, previous = [], 0, None
        for file_name, recording in recordings:
            kept = [line for line in lines if line.wants(file_name)]
            series = field.series(recording, 0.0)
            if not kept or not series:
                continue
            counts, steps = judge_recording(kept, series, events.get(file_name, []))
            found, detail = verdict_of(kind, counts, wanted)
            since = "" if previous is None else series[0][1] - previous
            previous = series[-1][1]
            results.append({"check": name, "kind": kind, "data": file_name, "field": field.text, "dids": dids,
                            "since_previous": since, "verdict": found, "detail": detail, **counts})
            total.update(counts)
            used += 1
            dumped += [{"recording": file_name, **step} for step in steps]
        if used:
            found, detail = verdict_of(kind, total, wanted)
            results.append({"check": name, "kind": kind, "data": POOLED, "field": field.text, "dids": dids,
                            "since_previous": "", "verdict": found, "detail": f"{detail} ({used} recordings)",
                            **{key: total[key] for key in ("readings", "units", "explained", "unexplained", "events", "missed")}})
        if dump and dumped:
            pair_readings.write_table(out_dir / "steps" / f"{name}.csv", dumped, STEP_FIELDS)
    pair_readings.write_table(out_dir / "event-steps.csv", results, RESULT_FIELDS)
    for target, rows in pair_readings.by_did(results).items():
        pair_readings.write_table(out_dir / f"event-steps-{target.lower()}-by-did.csv",
                                  [{field: row[field] for field in BY_DID_FIELDS} for row in rows], BY_DID_FIELDS)
    return results


def self_test():
    """Run on made-up series; every value is fictitious."""
    assert pattern("", "+1") == "+1" and pattern(" 0>2 ", "*") == ("0", "2") and pattern("*", "*") == ("*", "*")
    assert units_of("+1", 7, 9) == 2 and units_of("+1", 9, 7) == 0 and units_of("+", 7, 9) == 1
    assert units_of(("0", "*"), 0, 6) == 1 and units_of(("0", "*"), 6, 0) == 0
    for bad in ("3", ">2", "2>"):
        try:
            pattern(bad, "*")
        except ValueError:
            continue
        raise AssertionError(f"accepted: {bad}")
    assert match([0, 1], [0, 1], lambda unit, event: (unit, event) in {(0, 0), (0, 1), (1, 0)}) == {0: 1, 1: 0}

    def recording(name, readings):
        made = decode_recording.Recording(name)
        for did, values in readings.items():
            request = decode_recording.Request(("E1", "22", did))
            for time, value in values:
                request.times.append(time)
                request.known.append(dict(enumerate(int(value).to_bytes(2, "big"))))
            made.requests[request.key] = request
        return made

    def event(signal, before, old, new):
        return {"signal": signal, "before": before, "after": before + 2.0, "old": old, "new": new}
    ticks = [10.0 * index for index in range(60)]                 # one reading every 10 s for 10 min
    starts = [95.0, 215.0, 333.0, 451.0]                            # made-up starts, state 0 -> 4
    stops = [150.0, 270.0, 390.0, 520.0]                            # made-up stops, state 4 -> 0
    first = {
        "1001": [(time, 500 + sum(time > start for start in starts)) for time in ticks],                 # counts the starts
        "1002": [(time, 800 + sum(time > start for start in starts) + (time > 300.0)) for time in ticks],    # one step too many
        "1003": [(time, 900 + sum(time > start for start in starts[:3])) for time in ticks],             # misses one start
        "1004": [(time, 6 if any(start < time <= stop + 40 for start, stop in zip(starts, stops)) else 0) for time in ticks],
        "1005": [(time, 700 + sum(time > start for start in starts)) for time in ticks[::24]],          # read rarely
        # last read inside the bracket of the fourth start: the step shows in 1006, not yet in 1007
        "1006": [(time, 600 + sum(time > start for start in starts)) for time in ticks[:46] + [452.0]],
        "1007": [(time, 600 + sum(time > start for start in starts[:3])) for time in ticks[:46] + [452.0]],
    }
    second = {"1001": [(time, 520 + (time > 95.0)) for time in ticks[:20]]}
    events = {"one.csv": [event("twin", start + 1.0, "2", "3") for start in starts]              # the same starts, seen by another state
              + [event("ready", start, "0", "4") for start in starts] + [event("ready", stop, "4", "0") for stop in stops]
              + [event("sleep", stop + 38.0, "1", "0") for stop in stops],
              "two.csv": [event("ready", 95.0, "0", "4")]}
    table = ("check;kind;field;step;signal;change;each;slack;recordings;comment\n"
             "starts;;E1:22:1001:0:2;;ready;*>4;yes;;;\n"
             "extra;;E1:22:1002:0:2;;ready;*>4;yes;;;\n"
             "short;;E1:22:1003:0:2;;ready;*>4;yes;;;\n"
             "stops;;E1:22:1001:0:2;;ready;4>*;yes;;;\n"
             "latch;;E1:22:1004:0:2;0>6;ready;0>4;;;;\n"
             "latch;;E1:22:1004:0:2;6>0;sleep;1>0;;;;\n"
             "half-latch;;E1:22:1004:0:2;0>6;ready;0>4;;;;\n"
             "sparse;;E1:22:1005:0:2;;ready;*>4;yes;;;\n"
             "edge;;E1:22:1006:0:2;;ready;*>4;yes;;;\n"
             "edge-still;;E1:22:1007:0:2;;ready;*>4;yes;;;\n"
             "both;;E1:22:1001:0:2;;twin;*>3;;;;\n"
             "both;;E1:22:1001:0:2;;ready;*>4;yes;;;\n"
             "described;note;E1:22:1002:0:2;;ready;*>4;yes;;;\n")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "checks.csv").write_text(table.replace("latch;;E1:22:1004:0:2;6>0", "latch;;E1:22:1009:0:2;6>0", 1), encoding="utf-8")
        try:
            read_checks(tmp / "checks.csv")
            raise AssertionError("two fields under one check name were accepted")
        except ValueError as error:
            assert "share their field" in str(error), error
        (tmp / "checks.csv").write_text(table, encoding="utf-8")
        checks = read_checks(tmp / "checks.csv")
        recordings = [("one.csv", recording("one.csv", first)), ("two.csv", recording("two.csv", second))]
        lines = run(recordings, checks, events, tmp / "out", dump=True)
        found = {(line["check"], line["data"]): line for line in lines}
        starts_one = found[("starts", "one.csv")]
        assert starts_one["verdict"] == "pass" and starts_one["explained"] == 4 and starts_one["events"] == 4, starts_one
        assert found[("starts", "two.csv")]["verdict"] == "inconclusive" and found[("starts", "two.csv")]["since_previous"] == 16
        assert found[("starts", POOLED)]["verdict"] == "pass" and found[("starts", POOLED)]["explained"] == 5
        assert found[("extra", "one.csv")]["verdict"] == "fail" and found[("extra", "one.csv")]["unexplained"] == 1
        assert found[("short", "one.csv")]["verdict"] == "fail" and found[("short", "one.csv")]["missed"] == 1
        assert found[("stops", "one.csv")]["verdict"] == "fail" and found[("stops", "one.csv")]["unexplained"] == 4
        latch = found[("latch", "one.csv")]
        assert latch["verdict"] == "pass" and latch["units"] == 8 and latch["explained"] == 8 and latch["missed"] == 0, latch
        assert found[("half-latch", "one.csv")]["verdict"] == "fail" and found[("half-latch", "one.csv")]["unexplained"] == 4
        sparse = found[("sparse", "one.csv")]                          # two steps of two units, four starts in their brackets
        assert sparse["verdict"] == "pass" and sparse["units"] == 4 and sparse["readings"] == 3, sparse
        edge = found[("edge", "one.csv")]                              # the event that sticks out explains the step, uncounted
        assert edge["verdict"] == "pass" and edge["explained"] == 4 and edge["events"] == 3 and edge["missed"] == 0, edge
        edge = found[("edge-still", "one.csv")]                        # and it is not missed when the field did not move
        assert edge["verdict"] == "pass" and edge["explained"] == 3 and edge["events"] == 3 and edge["missed"] == 0, edge
        both = found[("both", "one.csv")]                              # the events that must show are matched first
        assert both["verdict"] == "pass" and both["explained"] == 4 and both["events"] == 8 and both["missed"] == 0, both
        assert found[("described", "one.csv")]["verdict"] == "noted" and found[("described", "one.csv")]["detail"].startswith("fail")
        table_by_did = {row["did"]: row for row in csv.DictReader(open(tmp / "out" / "event-steps-e1-by-did.csv", encoding="utf-8"))}
        assert table_by_did["1001"]["passed"].split() == ["starts[behaviour]@one", "starts[behaviour]@pooled", "both[behaviour]@one",
                                                           "both[behaviour]@pooled"], table_by_did["1001"]
        assert "stops[behaviour]@one" in table_by_did["1001"]["failed"] and "starts[behaviour]@two" in table_by_did["1001"]["inconclusive"]
        assert table_by_did["1004"]["passed"].split()[0] == "latch[behaviour]@one" and "described[note]@one" in table_by_did["1002"]["noted"]
        dumped = list(csv.DictReader(open(tmp / "out" / "steps" / "extra.csv", encoding="utf-8")))
        assert len(dumped) == 5 and [row["explained"] for row in dumped].count("no") == 1, dumped
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", default=[], help="directories holding the .csp sensor lists")
    parser.add_argument("--events", help="events.csv written by events.py")
    parser.add_argument("--checks", help="table of the fields and of the events that explain them, written by hand")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--dump", action="store_true", help="also write every step, one table per check")
    parser.add_argument("--wanted", type=int, default=3, help="explained units needed for a pass")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.events and args.checks and args.out):
        parser.error("--recordings, --lists, --events, --checks and --out are required")
    decode_recording.refuse_git_tree(args.out)
    checks = read_checks(args.checks)
    events = read_events(args.events)
    lists = inventory_recordings.load_lists(args.lists)
    formulas = {}
    recordings = [(path.name, decode_recording.load(path, lists, formulas))
                  for path in sorted(pathlib.Path(args.recordings).glob("*.csv"))
                  if any(line.wants(path.name) for lines in checks.values() for line in lines)]
    lines = run(recordings, checks, events, args.out, args.wanted, args.dump)
    counts = collections.Counter(line["verdict"] for line in lines)
    print(f"{len(checks)} checks on {len(recordings)} recordings, {len(lines)} lines: "
          + ", ".join(f"{counts[verdict]} {verdict}" for verdict in ("pass", "fail", "inconclusive", "noted")))


if __name__ == "__main__":
    main()
