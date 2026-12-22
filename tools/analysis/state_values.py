#!/usr/bin/env python3
"""Tell what each byte and bit holds in each steady state of the car, and which states explain it.

`state_diffs.py` looks at the moments of change. This script looks at the plateaus. A watched state is a
line of the table given to `events.py` (ignition, selector, brake pedal...). At each reading of a field,
a watched state is "steady" when its last reading before and its first reading after agree; a reading
made while one of the states at stake is changing is left out (`in_transition`).

For every field that changes in a recording (a byte, or a bit of a byte that takes more than two values)
the script looks for the smallest sets of watched states, three states at most, of which the field is a
function: each combination of their values goes with one value of the field, in every reading.

    state_functions.csv  one line per field and recording, and one line "*" per field for all the
                         recordings together: readings, readings left out, distinct values, whether some
                         set of states explains the field (`yes`, `no`, or `beyond 3` when only more than
                         three states together do), the sets found (`contact+ready | contact+wake`),
                         the number of combinations seen, the number of separate episodes (a combination
                         seen, left and seen again counts twice: a function is only tested when episodes
                         exceed combinations), and the table itself: for each combination, the values
                         of the field, the readings and the episodes (`contact=0 ready=0: 2 [66 r, 9 e]`).
                         When nothing explains the field, `exceptions` counts the readings that differ
                         from the most frequent value of their combination of all the states.
    state_constants.csv  one line per request and recording whose answer never changes: its known bytes
                         in hexadecimal (`..` where a byte is not read) and the steady values of each
                         watched state during its readings (`contact 0,1; selector 2,3,4`): the states in
                         which the constant has been seen, and no other.
    constants_across.csv one line per request for all the recordings together: the recordings that read
                         it, those where its answer never changes, and a verdict: `same value` (the same
                         constant in every recording), `one recording`, `differs between recordings`
                         (constant in each, not the same: a candidate for a state that no recording
                         changes, a setting, or a slow drift) or `changes in N of M`. `values` lists each
                         constant with its recordings and readings, `seen_in` the watched states seen
                         with each. With `--static`, the answer of a sweep made with the car at rest
                         (the index written by `pelican_dids.py`) is compared at the bytes that are
                         read: `same`, `one of them`, `differs`, `changes in the sweep`, `cut` (the
                         answer of the sweep stops before those bytes), `masked` or `not swept`.

Usage:

    python3 tools/analysis/state_values.py --recordings <dir> --lists <dir> [<dir> ...] --watch <watch.csv> \
        --out <dir outside the repository> [--only <part of a file name> ...] [--ignore <state> ...] \
        [--static <pelican_dids.csv> [--static-log <log name>]]

    python3 tools/analysis/state_values.py --self-test

Limits: a function seen on one episode per combination proves nothing (read the `episodes` column); a
state that never changes in a recording explains nothing there; two states that always change together
cannot be told apart, both sets are listed; a field that lags the state it copies by more than a reading
gives a few exceptions; "constant" is only known for the states listed, the value may differ elsewhere;
a sweep is one reading on one day, in one state: a constant that differs from it has changed since, or
depends on that state, and the table cannot tell which.

Privacy: the inputs and the tables hold values read on a car, so the script refuses to write inside a
git work tree. Standard library only.
"""
import argparse
import bisect
import collections
import csv
import itertools
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings as bytes)
import events  # noqa: E402  (sibling script: watched states)
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)
import state_diffs  # noqa: E402  (sibling script: fields of a request)

FUNCTION_FIELDS = ["recording", "target", "service", "id", "byte", "bit", "readings", "in_transition", "values",
                   "explained", "states", "combinations", "episodes", "exceptions", "table"]
CONSTANT_FIELDS = ["recording", "target", "service", "id", "readings", "bytes", "seen_in"]
ACROSS_FIELDS = ["target", "service", "id", "recordings", "constant_in", "readings", "verdict", "values", "seen_in",
                 "static", "static_verdict"]
MOVING = object()       # a state that is changing around a reading
LARGEST = 3             # states in a set, at most


def steady_at(series, times, moment):
    """Value of a state around `moment`: None before its first or after its last reading, MOVING when it changes."""
    index = bisect.bisect_right(times, moment)
    if index == 0 or index == len(series):
        return None
    before, after = series[index - 1][1], series[index][1]
    return before if before == after else MOVING


def vectors_of(series, states):
    """[(value of the field, {state name: steady value, MOVING or None})] for each reading of a field."""
    return [(value, {name: steady_at(rows, times, moment) for name, (rows, times) in states.items()})
            for moment, value in series]


class Table(collections.defaultdict):
    """{combination: Counter of field values}, with the number of episodes of each combination."""

    def __init__(self):
        super().__init__(collections.Counter)
        self.episodes = collections.Counter()


def mapping(readings, names):
    """(Table, readings used, episodes) for one set of states."""
    table = Table()
    used = 0
    last = None
    for value, vector in readings:
        key = tuple(vector[name] for name in names)
        if any(part is None or part is MOVING for part in key):
            last = None
            continue
        table[key][value] += 1
        used += 1
        if key != last:
            table.episodes[key] += 1
            last = key
    return table, used, sum(table.episodes.values())


def is_function(table):
    return all(len(values) == 1 for values in table.values()) and len({next(iter(v)) for v in table.values()}) > 1


def explain(readings, names, largest=LARGEST):
    """Smallest sets of states of which the field is a function: (verdict, sets, table, used, episodes, exceptions)."""
    names = [name for name in names
             if len({vector[name] for _, vector in readings if vector[name] not in (None, MOVING)}) > 1]
    whole, used, episodes = mapping(readings, names)
    exceptions = sum(sum(values.values()) - max(values.values()) for values in whole.values())
    if not names or exceptions or len({value for values in whole.values() for value in values}) < 2:
        return "no", [], whole, used, episodes, exceptions
    for size in range(1, min(largest, len(names)) + 1):
        found = [(subset,) + mapping(readings, subset) for subset in itertools.combinations(names, size)]
        found = [row for row in found if is_function(row[1])]
        if found:
            best = max(found, key=lambda row: row[2])           # the set tested on the most readings
            return "yes", [row[0] for row in found], best[1], best[2], best[3], 0
    return "beyond {}".format(largest), [tuple(names)], whole, used, episodes, 0


def table_text(names, table, limit=24):
    parts = []
    for key in sorted(table, key=str)[:limit]:
        values = ", ".join(str(value) for value, _ in table[key].most_common(4))
        parts.append("{}: {} [{} r, {} e]".format(" ".join(f"{name}={part}" for name, part in zip(names, key)), values,
                                                  sum(table[key].values()), table.episodes[key]))
    return " | ".join(parts) + (" | ..." if len(table) > limit else "")


def function_row(base, field_key, readings, names):
    verdict, sets, table, used, episodes, exceptions = explain(readings, names)
    shown = sets[0] if sets else [name for name in names
                                  if len({vector[name] for _, vector in readings
                                          if vector[name] not in (None, MOVING)}) > 1]
    if verdict == "yes":                # show the table of the set that was tested on the most readings
        shown = max(sets, key=lambda subset: mapping(readings, subset)[1])
        table, used, episodes = mapping(readings, shown)
    byte, bit = field_key
    return dict(base, byte=byte, bit="" if bit is None else bit, readings=len(readings),
                in_transition=len(readings) - used, values=len({value for value, _ in readings}),
                explained=verdict, states=" | ".join("+".join(subset) for subset in sets),
                combinations=len(table), episodes=episodes, exceptions=exceptions,
                table=table_text(shown, table))


def hex_of(request):
    """Known bytes of a constant answer, `..` for the bytes between them that are not read."""
    places = request.places()
    answer = dict(zip(places, request.answers()[0])) if request.known else {}
    return "".join(f"{answer[place]:02X}" if answer.get(place) is not None else ".."
                   for place in range(places[-1] + 1)) if places else ""


def seen_states(moments, states):
    """{state name: its steady values} during the readings made at `moments`."""
    seen = collections.defaultdict(set)
    for moment in moments:
        for name, (rows, times) in states.items():
            value = steady_at(rows, times, moment)
            if value is not None and value is not MOVING:
                seen[name].add(value)
    return seen


def seen_text(seen, names):
    return "; ".join("{} {}".format(name, ",".join(str(value) for value in sorted(seen[name])))
                     for name in names if seen.get(name))


def analyse(recording, watches, ignore=()):
    """(function rows, constant rows, {field key: readings}, summary) of one decoded recording.

    The summary is {request: (readings, constant bytes or None when the answer changes, states seen)}.
    """
    states = {}
    for watch in watches:
        series = events.state_series(recording, watch) if watch.name not in ignore else []
        if series:
            states[watch.name] = (series, [moment for moment, _ in series])
    names = list(states)
    function_rows, constant_rows, kept, summary = [], [], {}, {}
    for key in sorted(recording.requests):
        request = recording.requests[key]
        target, service, identifier = key
        base = {"recording": recording.name, "target": target, "service": service, "id": identifier}
        answers = request.answers()
        if len(set(answers)) <= 1:
            seen = seen_states(request.times, states)
            constant_rows.append(dict(base, readings=len(request.times), bytes=hex_of(request),
                                      seen_in=seen_text(seen, names)))
            summary[key] = (len(request.times), hex_of(request), seen)
            continue
        summary[key] = (len(request.times), None, {})
        for field in state_diffs.fields_of(request):
            if len({value for _, value in field.series}) < 2:
                continue
            readings = vectors_of(field.series, states)
            kept[key + (field.byte, field.bit)] = readings
            function_rows.append(function_row(base, (field.byte, field.bit), readings, names))
    return function_rows, constant_rows, kept, summary


def read_static(path, log=None):
    """{(ecu, service, id): (payload, distinct payloads, cut)} from the index written by `pelican_dids.py`."""
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    logs = sorted({row["log"] for row in rows})
    if log is None and len(logs) > 1:
        raise SystemExit("{} holds {} logs ({}): name one with --static-log".format(path, len(logs), ", ".join(logs)))
    if log is not None and log not in logs:
        raise SystemExit("{}: no log named {} (it holds {})".format(path, log, ", ".join(logs)))
    return {(row["ecu"], row["service"], row["id"]): (row["payload"], int(row["distinct_payloads"] or 1),
                                                      bool(row["truncated"]))
            for row in rows if log is None or row["log"] == log}


def same_bytes(value, payload):
    """Does the sweep hold `value` at the bytes that are read? None when its answer stops before them."""
    if len(payload) < len(value):
        return None
    return all(value[at:at + 2] in ("..", payload[at:at + 2].upper()) for at in range(0, len(value), 2))


def agree(one, other):
    """Two constants agree when no byte known in both differs: two lists may read more or fewer bytes."""
    return all(".." in (one[at:at + 2], other[at:at + 2]) or one[at:at + 2] == other[at:at + 2]
               for at in range(0, min(len(one), len(other)), 2))


def merged(one, other):
    """The bytes known in either of two constants that agree."""
    longer, shorter = (one, other) if len(one) >= len(other) else (other, one)
    return "".join(shorter[at:at + 2] if at < len(shorter) and longer[at:at + 2] == ".." else longer[at:at + 2]
                   for at in range(0, len(longer), 2))


def group_constants(entries):
    """{constant: its entries}, the constants that agree byte for byte put together."""
    groups = []                                 # [constant, entries]
    for entry in sorted(entries, key=lambda entry: (-(len(entry[2]) - 2 * entry[2].count("..")), entry[2], entry[0])):
        fitting = [group for group in groups if agree(group[0], entry[2])]
        if len(fitting) == 1:                   # with two candidates the entry tells nothing more: kept apart
            fitting[0][0] = merged(fitting[0][0], entry[2])
            fitting[0][1].append(entry)
        else:
            groups.append([entry[2], [entry]])
    return {constant: members for constant, members in groups}


def against_static(values, entry):
    """(bytes of the sweep at the places read, verdict) for the constants of one request."""
    if entry is None:
        return "", "not swept"
    payload, distinct, _ = entry
    if not payload or any(letter not in "0123456789ABCDEFabcdef" for letter in payload):
        return "", "masked"                 # a private answer, or none
    if distinct > 1:
        return "", "changes in the sweep"
    if not values:
        return "", ""                       # nothing constant to compare
    longest = max(values, key=len)
    shown = "".join(".." if longest[at:at + 2] == ".." else payload[at:at + 2].upper()
                    for at in range(0, min(len(longest), len(payload)), 2))
    found = [same_bytes(value, payload) for value in values]
    if any(found):
        return shown, "same" if len(values) == 1 else "one of them"
    return shown, "cut" if all(answer is None for answer in found) else "differs"


def across_rows(summaries, names, static=None):
    """One line per request for all the recordings together: is its constant the same in each of them?

    `summaries` is [(recording name, summary of `analyse`)]; `static` is the table of `read_static`.
    """
    together = collections.defaultdict(list)
    for recording, summary in summaries:
        for key, (readings, constant, seen) in summary.items():
            together[key].append((recording, readings, constant, seen))
    rows = []
    for key in sorted(together):
        entries = together[key]
        values = group_constants([entry for entry in entries if entry[2] is not None])
        changing = [entry for entry in entries if entry[2] is None]
        if changing:
            verdict = "changes in {} of {}".format(len(changing), len(entries))
        elif len(values) > 1:
            verdict = "differs between recordings"
        else:
            verdict = "same value" if len(entries) > 1 else "one recording"
        shown = sorted(values, key=lambda value: (-sum(entry[1] for entry in values[value]), value))
        parts, seen_parts = [], []
        for value in shown:
            parts.append("{} [{} rec, {} r]".format(value, len(values[value]), sum(entry[1] for entry in values[value])))
            union = collections.defaultdict(set)
            for entry in values[value]:
                for name, seen in entry[3].items():
                    union[name] |= seen
            seen_parts.append((value, seen_text(union, names)))
        if changing:
            parts.append("changes [{} rec, {} r]".format(len(changing), sum(entry[1] for entry in changing)))
        row = {"target": key[0], "service": key[1], "id": key[2], "recordings": len(entries),
               "constant_in": len(entries) - len(changing), "readings": sum(entry[1] for entry in entries),
               "verdict": verdict, "values": " | ".join(parts),
               "seen_in": (seen_parts[0][1] if len(seen_parts) == 1
                           else " || ".join(f"{value}: {text}" for value, text in seen_parts)),
               "static": "", "static_verdict": ""}
        if static is not None:
            row["static"], row["static_verdict"] = against_static(shown, static.get(key))
        rows.append(row)
    return rows


def pooled_rows(kept_by_recording, names):
    """One line per field for all the recordings together.

    Only the states read in every recording where the field changes can explain it there: with any other
    state, the readings of a whole recording would be left out and a disagreement would go unseen.
    """
    together = collections.defaultdict(list)
    usable = {}
    for kept in kept_by_recording:
        for key, readings in kept.items():
            read_here = {name for name in names if any(vector.get(name) is not None for _, vector in readings)}
            usable[key] = usable.get(key, set(names)) & read_here
            together[key].extend([(value, {name: vector.get(name) for name in names}) for value, vector in readings]
                                 + [(None, {name: None for name in names})])     # never join two recordings
    rows = []
    for key in sorted(together, key=lambda k: (k[0], k[1], k[2], k[3], -1 if k[4] is None else k[4])):
        readings = together[key]
        real = [row for row in readings if row[0] is not None]
        target, service, identifier, byte, bit = key
        base = {"recording": "*", "target": target, "service": service, "id": identifier}
        row = function_row(base, (byte, bit), readings, [name for name in names if name in usable[key]])
        row["readings"] = len(real)
        row["in_transition"] = max(0, row["in_transition"] - (len(readings) - len(real)))
        row["values"] = len({value for value, _ in real})
        rows.append(row)
    return rows


def run(recordings_dir, list_dirs, watch_path, out_dir, only=(), ignore=(), static=None):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    decode_recording.refuse_git_tree(out)
    lists = inventory_recordings.load_lists([pathlib.Path(folder) for folder in list_dirs])
    watches = events.read_watch(watch_path)
    names = [watch.name for watch in watches if watch.name not in ignore]
    formulas = {}
    functions, constants, kept_by_recording, summaries = [], [], [], []
    for path in sorted(pathlib.Path(recordings_dir).glob("*.csv")):
        if only and not any(part in path.name for part in only):
            continue
        recording = decode_recording.load(path, lists, formulas)
        function_rows, constant_rows, kept, summary = analyse(recording, watches, ignore)
        functions.extend(function_rows)
        constants.extend(constant_rows)
        kept_by_recording.append(kept)
        summaries.append((recording.name, summary))
    if len(kept_by_recording) > 1:
        functions.extend(pooled_rows(kept_by_recording, names))
    decode_recording.write_table(out / "state_functions.csv", functions, FUNCTION_FIELDS)
    decode_recording.write_table(out / "state_constants.csv", constants, CONSTANT_FIELDS)
    across = across_rows(summaries, names, static)
    decode_recording.write_table(out / "constants_across.csv", across, ACROSS_FIELDS)
    return functions, constants, across


def self_test():
    """Run on a made-up list and two made-up recordings; every value is fictitious."""
    series = [(10.0, 0), (20.0, 0), (30.0, 1)]
    times = [moment for moment, _ in series]
    assert steady_at(series, times, 15.0) == 0 and steady_at(series, times, 25.0) is MOVING
    assert steady_at(series, times, 5.0) is None and steady_at(series, times, 30.0) is None

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "T power [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A", "SkipCycles": 0},
            {"NM": "T drive [2222]", "HDR": "DADAF1", "CMD": "222222", "FR": "A", "SkipCycles": 0},
            {"NM": "T both [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "A", "SkipCycles": 0},
            {"NM": "T noise [4444]", "HDR": "DADAF1", "CMD": "224444", "FR": "A", "SkipCycles": 0},
            {"NM": "T fixed [5555]", "HDR": "DADAF1", "CMD": "225555", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "T copy [6666]", "HDR": "DADAF1", "CMD": "226666", "FR": "A", "SkipCycles": 0},
            {"NM": "T level [7777]", "HDR": "DADAF1", "CMD": "227777", "FR": "A", "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8")
        # Power is on from 140 to 259 and from 300 on; drive is on from 180 to 219 and from 340 on. "Both"
        # is 5 with power off, 6 with power alone, 9 with power and drive: a function of the two. "Copy"
        # is 7 when power is on. The second recording holds power only, with another value for "copy".
        # "Level" never changes in a recording, but it is not the same in the two.
        for name, last, shift in (("2031-02-03_00-01-30_test.csv", 380, 0), ("2031-02-04_00-01-30_test.csv", 200, 1)):
            lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
            for now in range(100, last, 2):
                power = int(140 <= now < 260 or now >= 300)
                drive = int(180 <= now < 220 or now >= 340)
                lines.append(f'"{now}.0";"T power [1111]";"{power}";"";"1.5";"2.5";')
                if not shift:
                    lines.append(f'"{now}.1";"T drive [2222]";"{drive}";"";"1.5";"2.5";')
                    lines.append(f'"{now}.2";"T both [3333]";"{9 if drive else 6 if power else 5}";"";"1.5";"2.5";')
                    lines.append(f'"{now}.3";"T noise [4444]";"{now % 14}";"";"1.5";"2.5";')
                lines.append(f'"{now}.4";"T fixed [5555]";"513";"";"1.5";"2.5";')
                lines.append(f'"{now}.5";"T copy [6666]";"{7 + shift if power else 3}";"";"1.5";"2.5";')
                lines.append(f'"{now}.6";"T level [7777]";"{40 + shift}";"";"1.5";"2.5";')
            (tmp / "rec" / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        (tmp / "watch.csv").write_text(
            "name;target;service;id;first_byte;width;mask;threshold;comment\n"
            "power;DA;22;1111;0;1;;;\n"
            "drive;DA;22;2222;0;1;;;\n", encoding="utf-8")
        (tmp / "sweep.csv").write_text(
            "log,ecu,service,id,distinct_payloads,payload,truncated\n"
            "sweep,DA,22,5555,1,0201AA,\n"
            "sweep,DA,22,7777,1,29,\n"
            "sweep,DA,22,1111,1,(masked),\n"
            "other,DA,22,5555,1,0000,\n", encoding="utf-8")
        functions, constants, across = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out",
                                           static=read_static(tmp / "sweep.csv", "sweep"))
        first = {(row["id"], row["bit"]): row for row in functions if row["recording"].startswith("2031-02-03")}
        assert first[("6666", "")]["explained"] == "yes" and first[("6666", "")]["states"] == "power", first[("6666", "")]
        assert first[("6666", "")]["table"] == "power=0: 3 [38 r, 2 e] | power=1: 7 [98 r, 2 e]", first[("6666", "")]
        assert (first[("6666", "")]["combinations"], first[("6666", "")]["episodes"]) == (2, 4), first[("6666", "")]
        assert first[("3333", "")]["states"] == "power+drive", first[("3333", "")]
        assert first[("3333", "")]["table"].startswith("power=0 drive=0: 5 [38 r, 2 e] | power=1 drive=0: 6 ["), first
        assert first[("3333", 0)]["states"] == "power+drive" and first[("3333", 3)]["states"] == "drive", first
        assert first[("4444", "")]["explained"] == "no" and first[("4444", "")]["exceptions"] > 50, first[("4444", "")]
        assert first[("1111", "")]["states"] == "power" and first[("6666", "")]["in_transition"] == 4
        fixed = [row for row in constants if row["id"] == "5555"]
        assert [(row["bytes"], row["seen_in"]) for row in fixed] == [("0201", "power 0,1; drive 0,1"), ("0201", "power 0,1")]
        # Together, "copy" is not a function of power any more: 7 in one recording, 8 in the other.
        pooled = {(row["id"], row["bit"]): row for row in functions if row["recording"] == "*"}
        assert pooled[("6666", "")]["explained"] == "no" and pooled[("6666", "")]["exceptions"] == 29, pooled[("6666", "")]
        assert pooled[("6666", "")]["table"].startswith("power=0: 3 [") and "power=1: 7, 8 [" in pooled[("6666", "")]["table"]
        assert pooled[("3333", "")]["states"] == "power+drive" and pooled[("3333", "")]["readings"] == 140
        # Across the recordings: "fixed" is the same constant and the sweep agrees on the two bytes read;
        # "level" is a constant in each recording, not the same, and the sweep holds one of the two.
        across = {row["id"]: row for row in across}
        assert (across["5555"]["verdict"], across["5555"]["values"]) == ("same value", "0201 [2 rec, 190 r]"), across["5555"]
        assert across["5555"]["seen_in"] == "power 0,1; drive 0,1", across["5555"]
        assert (across["5555"]["static"], across["5555"]["static_verdict"]) == ("0201", "same"), across["5555"]
        assert across["7777"]["verdict"] == "differs between recordings", across["7777"]
        assert across["7777"]["values"] == "28 [1 rec, 140 r] | 29 [1 rec, 50 r]", across["7777"]
        assert across["7777"]["seen_in"] == "28: power 0,1; drive 0,1 || 29: power 0,1", across["7777"]
        assert (across["7777"]["static"], across["7777"]["static_verdict"]) == ("29", "one of them"), across["7777"]
        assert (across["6666"]["verdict"], across["6666"]["constant_in"]) == ("changes in 2 of 2", 0), across["6666"]
        assert across["4444"]["verdict"] == "changes in 1 of 1" and across["4444"]["static_verdict"] == "not swept"
        assert across["1111"]["static_verdict"] == "masked", across["1111"]
        assert same_bytes("02..05", "02FF05") and same_bytes("0201", "02") is None and not same_bytes("0201", "0202")
        # A list that reads fewer bytes of the same answer does not make another constant.
        assert agree("0201", "02") and agree("02..05", "0201") and not agree("0201", "0301")
        assert merged("02..05", "0201") == "020105" and merged("02", "0201") == "0201"
        grouped = group_constants([("a", 5, "0201", {}), ("b", 2, "02", {}), ("c", 1, "03", {})])
        assert {value: [entry[0] for entry in members] for value, members in grouped.items()} == {"0201": ["a", "b"], "03": ["c"]}
        apart = group_constants([("a", 5, "0201", {}), ("b", 5, "0202", {}), ("c", 1, "02", {})])
        assert sorted(apart) == ["02", "0201", "0202"], apart
        assert against_static(["0201"], ("02", 1, True)) == ("02", "cut")
        assert against_static(["0201"], ("0000", 2, False)) == ("", "changes in the sweep")
        try:
            read_static(tmp / "sweep.csv")
        except SystemExit as refusal:
            assert "name one with --static-log" in str(refusal)
        else:
            raise AssertionError("a table of two logs must be refused without a log name")
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--watch", help="table of the watched states, as for events.py")
    parser.add_argument("--only", nargs="*", default=[], help="keep the recordings whose name holds one of these")
    parser.add_argument("--ignore", nargs="*", default=[], help="watched states to leave out")
    parser.add_argument("--static", help="index of a sweep made at rest (pelican_dids.csv), to compare the constants with")
    parser.add_argument("--static-log", help="name of the log to take in that index, when it holds several")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.watch and args.out):
        parser.error("--recordings, --lists, --watch and --out are required")
    static = read_static(args.static, args.static_log) if args.static else None
    functions, constants, across = run(args.recordings, args.lists, args.watch, args.out, tuple(args.only),
                                       tuple(args.ignore), static)
    explained = collections.Counter(row["explained"] for row in functions if row["recording"] != "*")
    print(f"{len(constants)} constant answers, {sum(explained.values())} changing fields: "
          + ", ".join(f"{count} {verdict}" for verdict, count in sorted(explained.items())))
    verdicts = collections.Counter("changes" if row["verdict"].startswith("changes") else row["verdict"] for row in across)
    print(f"{len(across)} requests across the recordings: "
          + ", ".join(f"{count} {verdict}" for verdict, count in sorted(verdicts.items())))
    if static is not None:
        against = collections.Counter(row["static_verdict"] for row in across if row["static_verdict"])
        print("against the sweep: " + ", ".join(f"{count} {verdict}" for verdict, count in sorted(against.items())))


if __name__ == "__main__":
    main()
