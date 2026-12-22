#!/usr/bin/env python3
"""Cut Car Scanner recordings into segments during which every watched state is steady.

A watched state is defined as in `events.py`, with the same table: a field of an answer (a few bytes of
one identifier, optionally masked or compared with a threshold) or a sensor that belongs to no list.
A change of a state is only known to lie between two readings: the last one with the old value and the
first one with the new value. The script merges these intervals into transition zones (two intervals
that touch, overlap or are closer than `--merge` seconds belong to the same zone) and lists the segments
between the zones. Inside a segment no watched state is seen to change, so the answers read there can
be compared with those of the next segment: what differs is a candidate for what the transition did.

Limits, to keep in mind when reading the table:

    - a state read every 30 s can change and come back between two readings without being seen;
    - a state is left empty in a segment that lies before its first reading or after its last one;
    - the meaning of a watched state is whatever the watch table assumes: the script checks nothing.

Table written:

    segments.csv   one line per segment: recording, index, start and end (first and last moment at which
                   every watched state is known to be steady), duration, the changes of the zone that
                   precedes the segment and the length of that zone, the number of answers and of
                   distinct requests read in the segment, then one column per watched state

Usage:

    python3 tools/analysis/segment_states.py --recordings <dir> --lists <dir> [<dir> ...] \
        --watch <watch.csv> --out <dir outside the repository> [--merge <seconds>] [--ignore <name> ...]

    python3 tools/analysis/segment_states.py --self-test

Privacy: the inputs and the table hold values read on a car, so the script refuses to write inside a
git work tree. Standard library only.
"""
import argparse
import collections
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings as bytes)
import events  # noqa: E402  (sibling script: watched states and their changes)
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)

FIXED_FIELDS = ["recording", "index", "start", "end", "duration", "start_clock", "end_clock", "entered_by",
                "zone_seconds", "answers", "requests"]

Zone = collections.namedtuple("Zone", "start end changes")              # changes: [(name, old, new)]
Segment = collections.namedtuple("Segment", "start end zone states")    # zone: the Zone before it, or None


def transition_zones(found, merge=0.0):
    """Merge the change intervals of every state. `found` maps a state name to its changes, or to None."""
    spans = sorted((before, after, name, old, new)
                   for name, rows in found.items() for before, after, old, new in rows or [])
    zones = []
    for before, after, name, old, new in spans:
        if zones and before <= zones[-1][1] + merge:
            zones[-1][1] = max(zones[-1][1], after)
            zones[-1][2].append((name, old, new))
        else:
            zones.append([before, after, [(name, old, new)]])
    return [Zone(start, end, changes) for start, end, changes in zones]


def steady_value(series, start, end):
    """Value of a state over [start, end], or None when the readings do not tell (see the limits above)."""
    inside = {value for time, value in series if start <= time <= end}
    if len(inside) == 1:
        return inside.pop()
    if inside:
        return None     # cannot happen between two zones; kept as a guard for other callers
    before = [value for time, value in series if time < start]
    after = [value for time, value in series if time > end]
    if before and after and before[-1] == after[0]:
        return before[-1]
    return None


def segments_of(recording, watches, merge=0.0, ignore=()):
    """[Segment] of one decoded recording, and the names of the states that are read in it."""
    series = {watch.name: events.state_series(recording, watch) for watch in watches if watch.name not in ignore}
    series = {name: rows for name, rows in series.items() if rows}
    zones = transition_zones({name: events.changes(rows) for name, rows in series.items()}, merge)
    moments = [time for rows in series.values() for time, _ in rows]
    first = min([recording.start] + moments) if moments else recording.start
    last = max([recording.end] + moments) if moments else recording.end
    edges = [(first, None)] + [(zone.end, zone) for zone in zones]
    stops = [zone.start for zone in zones] + [last]
    segments = []
    for (start, zone), stop in zip(edges, stops):
        if stop < start:
            continue
        states = {name: steady_value(rows, start, stop) for name, rows in series.items()}
        segments.append(Segment(start, stop, zone, states))
    return segments, list(series)


def answers_in(recording, start, end):
    """(number of answers, number of distinct requests) read between start and end."""
    counts = [sum(1 for time in request.times if start <= time <= end) for request in recording.requests.values()]
    return sum(counts), sum(1 for count in counts if count)


def run(recordings_dir, list_dirs, watch_path, out_dir, merge=0.0, ignore=()):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    decode_recording.refuse_git_tree(out)
    lists = inventory_recordings.load_lists([pathlib.Path(folder) for folder in list_dirs])
    watches = [watch for watch in events.read_watch(watch_path) if watch.name not in ignore]
    formulas = {}
    rows = []
    for path in sorted(pathlib.Path(recordings_dir).glob("*.csv")):
        recording = decode_recording.load(path, lists, formulas)
        segments, _ = segments_of(recording, watches, merge)
        for index, segment in enumerate(segments, 1):
            answers, requests = answers_in(recording, segment.start, segment.end)
            row = {"recording": path.name, "index": index, "start": f"{segment.start:.3f}",
                   "end": f"{segment.end:.3f}", "duration": f"{segment.end - segment.start:.1f}",
                   "start_clock": events.clock(segment.start), "end_clock": events.clock(segment.end),
                   "entered_by": ", ".join(f"{name} {old}>{new}" for name, old, new in segment.zone.changes)
                   if segment.zone else "",
                   "zone_seconds": f"{segment.zone.end - segment.zone.start:.1f}" if segment.zone else "",
                   "answers": answers, "requests": requests}
            for watch in watches:
                value = segment.states.get(watch.name)
                row[watch.name] = "" if value is None else value
            rows.append(row)
    decode_recording.write_table(out / "segments.csv", rows, FIXED_FIELDS + [watch.name for watch in watches])
    return rows


def self_test():
    """Run on a made-up list and a made-up recording; every value is fictitious."""
    found = {"a": [(10.0, 12.0, 0, 1), (30.0, 32.0, 1, 0)], "b": [(12.0, 14.0, 5, 6), (40.0, 41.0, 6, 5)], "c": None}
    assert transition_zones(found) == [Zone(10.0, 14.0, [("a", 0, 1), ("b", 5, 6)]), Zone(30.0, 32.0, [("a", 1, 0)]),
                                       Zone(40.0, 41.0, [("b", 6, 5)])]
    assert [(zone.start, zone.end) for zone in transition_zones(found, merge=8.0)] == [(10.0, 14.0), (30.0, 41.0)]
    assert steady_value([(1.0, 3), (2.0, 3), (9.0, 4)], 1.0, 2.0) == 3
    assert steady_value([(1.0, 3), (9.0, 3)], 4.0, 5.0) == 3 and steady_value([(1.0, 3), (9.0, 4)], 4.0, 5.0) is None
    assert steady_value([(6.0, 3)], 1.0, 2.0) is None and steady_value([], 1.0, 2.0) is None

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "T pedal [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A", "SkipCycles": 0},
            {"NM": "T lever [2222]", "HDR": "DADAF1", "CMD": "222222", "FR": "A", "SkipCycles": 0},
            {"NM": "T slow [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "A", "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8")
        # Pedal pressed from 240 s to 260 s, lever moved at 250 s; the slow state is read every 50 s only
        # and its first reading comes at 244 s.
        lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
        for index in range(50):
            now = 200 + 2 * index
            lines.append(f'"{now}.0";"T pedal [1111]";"{1 if 240 <= now < 260 else 0}";"";"1.5";"2.5";')
            lines.append(f'"{now}.1";"T lever [2222]";"{4 if now >= 250 else 3}";"";"1.5";"2.5";')
            if index % 25 == 22:
                lines.append(f'"{now}.2";"T slow [3333]";"7";"";"1.5";"2.5";')
        (tmp / "rec" / "2031-02-03_00-01-30_test.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
        (tmp / "watch.csv").write_text(
            "name;target;service;id;first_byte;width;mask;threshold;comment\n"
            "pedal;DA;22;1111;0;1;;;\n"
            "lever;DA;22;2222;0;1;;;\n"
            "slow;DA;22;3333;0;1;;;\n"
            "absent;DA;22;9999;0;1;;;\n", encoding="utf-8")
        rows = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out")
        seen = [(row["start"], row["end"], row["entered_by"], row["pedal"], row["lever"], row["slow"], row["absent"])
                for row in rows]
        assert seen == [("200.000", "238.000", "", 0, 3, "", ""),
                        ("240.000", "248.100", "pedal 0>1", 1, 3, 7, ""),
                        ("250.100", "258.000", "lever 3>4", 1, 4, 7, ""),
                        ("260.000", "298.100", "pedal 1>0", 0, 4, 7, "")], seen
        assert rows[1]["answers"] == 11 and rows[1]["requests"] == 3 and rows[0]["answers"] == 39, rows[:2]
        merged = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out", merge=9.0)
        assert [(row["start"], row["end"], row["entered_by"]) for row in merged] == [
            ("200.000", "238.000", ""), ("260.000", "298.100", "pedal 0>1, lever 3>4, pedal 1>0")], merged
        ignored = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out", ignore=("pedal",))
        assert [(row["start"], row["end"]) for row in ignored] == [("200.000", "248.100"), ("250.100", "298.100")]
        assert "pedal" not in ignored[0]
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--watch", help="table of the watched states, as for events.py")
    parser.add_argument("--merge", type=float, default=0.0, help="zones closer than this, in seconds, are merged")
    parser.add_argument("--ignore", nargs="*", default=[], help="watched states that must not cut the recordings")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.watch and args.out):
        parser.error("--recordings, --lists, --watch and --out are required")
    rows = run(args.recordings, args.lists, args.watch, args.out, args.merge, tuple(args.ignore))
    print(f"{len({row['recording'] for row in rows})} recordings, {len(rows)} segments")


if __name__ == "__main__":
    main()
