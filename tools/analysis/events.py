#!/usr/bin/env python3
"""List the changes of watched states in Car Scanner recordings and compare them with announcements.

A watched state is a field of an answer (a few bytes of one identifier, optionally masked or compared
with a threshold) that is expected to follow an action: a pedal, the selector, a door. The script reads
the recordings with `decode_recording.load()`, lists every change of every watched state with the last
reading before it and the first reading after it, and, when a table of announcements is given, pairs each
announced action with the measured change it should have caused.

The pairs measure the lead of the clock of a recording over the clock of the announcements. Car Scanner
does not write the true time of day: in the recordings studied so far its clock was ahead by a fixed
amount per recording, up to about a minute. With `lead = recording time - true time`:

    said after the change         lead > last reading before the change - announcement   (column `low`)
    said before the change        lead <= first reading after the change - announcement  (column `high`)
    a counter of seconds          `--counter` gives, per recording, recording time minus counter: the
                                  difference between two recordings is the difference of their leads,
                                  if the counter kept running at the same pace in between. Do not trust
                                  it across a night: over the one night studied, the counter lost about
                                  ten seconds while the car slept
    time in the file name         `lead_bound` = first line of the file - time in the file name, when the
                                  name starts with the date and time the application gives to an export
                                  (a burst of lines with one identical time at the top is left aside).
                                  In every recording where the lead was measured another way it stayed
                                  under this value, but nothing proves that it must: an observation

Mind the column `order`. People often announce an action while doing it or a few seconds before, and
notes taken afterwards tend to rewrite "I do this" as "done". Write `after` only for a statement that
can only follow the change (a value seen on a display), `before` only when the wording leaves no doubt,
and leave the column empty otherwise: an empty order gives no bound, only the middle used by `mid_median`.

Inputs, all private, `;` separated with a header line:

    --watch          name;target;service;id;first_byte;width;mask;threshold;comment
                     first_byte counts from 0; mask (hexadecimal) and threshold are optional; with a
                     threshold the state is 1 when the value is above it, else 0. A sensor that belongs
                     to no list (the base profile of the application) is watched with the target
                     `sensor` and its name as id; its state is the value written in the recording
    --announcements  recording;time;signal;change;order  (other columns are ignored)
                     recording: the file name or a part that identifies it; time: hh:mm:ss;
                     change: old>new, `*` for any value; order: after, before or empty

Tables written:

    events.csv   one line per change of a watched state
    pairs.csv    with --announcements: one line per announced change, the measured change and the
                 bounds `low` and `high` it gives
    clocks.csv   one line per recording: time in the file name, first lines, lead_bound, the counter,
                 and the summary of the pairs

Usage:

    python3 tools/analysis/events.py --recordings <dir> --lists <dir> [<dir> ...] --watch <watch.csv> \
        --out <dir outside the repository> [--announcements <table.csv>] [--counter DA:22:015B:2147483648]

    python3 tools/analysis/events.py --self-test

Privacy: the inputs and the tables hold values read on a car, so the script refuses to write inside a
git work tree. Standard library only.
"""
import argparse
import collections
import csv
import datetime
import json
import pathlib
import re
import statistics
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings as bytes)
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)

EVENT_FIELDS = ["recording", "signal", "target", "id", "before", "after", "after_clock", "old", "new"]
PAIR_FIELDS = ["recording", "announced", "signal", "change", "order", "status", "before", "after", "low", "high"]
CLOCK_FIELDS = ["recording", "date", "file_time", "first_line", "first_list_line", "last_list_line", "lead_bound",
                "counter_readings", "counter_origin_min", "counter_origin_median", "counter_origin_max", "pairs",
                "low_after_max", "low_after_max_under_bound", "high_before_min", "mid_median"]
FILE_TIME = re.compile(r"^(\d{4})-(\d\d)-(\d\d)[ _T](\d\d)-(\d\d)-(\d\d)")
WINDOW = 150.0      # an announcement and its change are never further apart than this, in seconds
SENSOR = "SENSOR"   # target of a watched sensor that belongs to no list
BURST = 20          # more lines than this with one identical time at the top of a file: not a first line

Watch = collections.namedtuple("Watch", "name target service id first width mask threshold")


def read_table(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle, delimiter=";"))


def read_watch(path):
    watches = []
    for row in read_table(path):
        if not (row.get("name") or "").strip():
            continue
        mask = int(row["mask"], 16) if (row.get("mask") or "").strip() else None
        threshold = float(row["threshold"]) if (row.get("threshold") or "").strip() else None
        target = row["target"].strip().upper()
        identifier = row["id"].strip() if target == SENSOR else row["id"].strip().upper()
        watches.append(Watch(row["name"].strip(), target, (row.get("service") or "22").strip(), identifier,
                             int(row.get("first_byte") or 0), int(row.get("width") or 1), mask, threshold))
    return watches


def state_series(recording, watch):
    """[(time, state)] of one watched state; empty when the request is not read or the bytes are not known."""
    if watch.target == SENSOR:
        wanted = watch.id.casefold()
        readings = next((rows for name, rows in recording.other.items() if name.casefold() == wanted), [])
        mask = None
    else:
        request = recording.requests.get((watch.target, watch.service, watch.id))
        readings = request.integer(watch.first, watch.width) if request is not None else []
        mask = watch.mask
    series = []
    for time, value in readings:
        if mask is not None:
            value &= mask
        if watch.threshold is not None:
            value = int(value > watch.threshold)
        elif value == int(value):
            value = int(value)
        series.append((time, value))
    return series


def changes(series):
    """[(time of the last reading before, time of the first reading after, old state, new state)]."""
    return [(a[0], b[0], a[1], b[1]) for a, b in zip(series, series[1:]) if a[1] != b[1]]


def seconds_of(text):
    parts = [float(part) for part in text.strip().split(":")]
    while len(parts) < 3:
        parts.append(0.0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def clock(seconds):
    whole = int(seconds)
    return f"{whole // 3600 % 24:02d}:{whole // 60 % 60:02d}:{whole % 60:02d}"


def file_time(name):
    """(date, seconds since midnight) when the file name starts with a date and a time, else (None, None)."""
    match = FILE_TIME.match(name)
    if not match:
        return None, None
    year, month, day, hour, minute, second = (int(part) for part in match.groups())
    try:
        return datetime.date(year, month, day), hour * 3600 + minute * 60 + second
    except ValueError:
        return None, None


def first_line(path):
    """Time of the first line of a recording, whatever the sensor, a burst at the top of the file left aside.

    Some files start with a run of position lines that all carry one identical time, earlier than the time
    at which they were written: more than BURST lines with the same time are not a first line.
    """
    run_time, run_length = None, 0
    for time, _, _, _ in inventory_recordings.read_recording(path):
        if time == run_time:
            run_length += 1
            continue
        if run_time is not None and run_length <= BURST:
            return run_time
        run_time, run_length = time, 1
    return run_time if run_length <= BURST else None


def matches(pattern, old, new):
    wanted_old, _, wanted_new = pattern.partition(">")
    return wanted_old.strip() in ("*", str(old)) and wanted_new.strip() in ("*", str(new))


def pair_one(announced, candidates, guess):
    """The candidate change whose middle is nearest to announced + guess, within WINDOW; None if there is none."""
    near = [c for c in candidates if c[1] >= announced - WINDOW and c[0] <= announced + WINDOW]
    if not near:
        return None
    return min(near, key=lambda c: abs((c[0] + c[1]) / 2 - announced - guess))


def pair(announcements, found, guess):
    """Pair the announcements of one recording. `found` maps a signal name to its changes, or to None if not read."""
    pairs = []
    for row in announcements:
        signal, pattern = row["signal"].strip(), row["change"].strip()
        announced = seconds_of(row["time"])
        entry = {"announced": row["time"].strip(), "signal": signal, "change": pattern,
                 "order": (row.get("order") or "").strip(), "before": "", "after": "", "low": "", "high": ""}
        if found.get(signal) is None:
            entry["status"] = "signal not read"
        else:
            best = pair_one(announced, [c for c in found[signal] if matches(pattern, c[2], c[3])], guess)
            if best is None:
                entry["status"] = "no such change"
            else:
                entry.update(status="paired", before=f"{best[0]:.3f}", after=f"{best[1]:.3f}",
                             low=round(best[0] - announced, 3), high=round(best[1] - announced, 3))
        pairs.append(entry)
    return pairs


def summary(pairs, bound):
    paired = [p for p in pairs if p["status"] == "paired"]
    after = [p["low"] for p in paired if p["order"] == "after"]
    before = [p["high"] for p in paired if p["order"] == "before"]
    under = [low for low in after if bound is None or low <= bound]
    mids = [(p["low"] + p["high"]) / 2 for p in paired]
    return {"pairs": len(paired),
            "low_after_max": f"{max(after):.1f}" if after else "",
            "low_after_max_under_bound": f"{max(under):.1f}" if under else "",
            "high_before_min": f"{min(before):.1f}" if before else "",
            "mid_median": f"{statistics.median(mids):.1f}" if mids else ""}


def counter_origin(recording, date, spec):
    """Recording time minus counter, for each reading of a counter of seconds given as target:service:id:offset."""
    target, service, identifier, offset = spec.split(":")
    request = recording.requests.get((target.upper(), service, identifier.upper()))
    if request is None:
        return []
    width = len(request.places())
    day = (date - datetime.date(2000, 1, 1)).days * 86400 if date else 0
    return [day + time - (value - int(offset)) for time, value in request.integer(0, width)]


def run(recordings_dir, list_dirs, watch_path, out_dir, announcements_path=None, counter=None):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    decode_recording.refuse_git_tree(out)
    lists = inventory_recordings.load_lists([pathlib.Path(folder) for folder in list_dirs])
    watches = read_watch(watch_path)
    announcements = [row for row in read_table(announcements_path)
                     if (row.get("signal") or "").strip()] if announcements_path else []
    formulas = {}
    event_rows, pair_rows, clock_rows = [], [], []
    for path in sorted(pathlib.Path(recordings_dir).glob("*.csv")):
        recording = decode_recording.load(path, lists, formulas)
        found = {}
        for watch in watches:
            series = state_series(recording, watch)
            found[watch.name] = changes(series) if series else None
            for before, after, old, new in found[watch.name] or []:
                event_rows.append({"recording": path.name, "signal": watch.name, "target": watch.target,
                                   "id": watch.id, "before": f"{before:.3f}", "after": f"{after:.3f}",
                                   "after_clock": clock(after), "old": old, "new": new})
        date, named = file_time(path.name)
        first = first_line(path)
        bound = first - named if named is not None and first is not None else None
        mine = [row for row in announcements if row["recording"].strip() and row["recording"].strip() in path.name]
        pairs = pair(mine, found, bound / 2 if bound is not None else 0.0)
        mids = [(p["low"] + p["high"]) / 2 for p in pairs if p["status"] == "paired"]
        if mids:        # second pass around the median of the first one
            pairs = pair(mine, found, statistics.median(mids))
        for entry in pairs:
            pair_rows.append(dict(entry, recording=path.name))
        origins = counter_origin(recording, date, counter) if counter else []
        row = {"recording": path.name, "date": date.isoformat() if date else "",
               "file_time": clock(named) if named is not None else "",
               "first_line": f"{first:.3f}" if first is not None else "",
               "first_list_line": f"{recording.start:.3f}", "last_list_line": f"{recording.end:.3f}",
               "lead_bound": f"{bound:.1f}" if bound is not None else "",
               "counter_readings": len(origins) if counter else "",
               "counter_origin_min": f"{min(origins):.2f}" if origins else "",
               "counter_origin_median": f"{statistics.median(origins):.2f}" if origins else "",
               "counter_origin_max": f"{max(origins):.2f}" if origins else ""}
        row.update(summary(pairs, bound))
        clock_rows.append(row)
    decode_recording.write_table(out / "events.csv", event_rows, EVENT_FIELDS)
    decode_recording.write_table(out / "clocks.csv", clock_rows, CLOCK_FIELDS)
    if announcements_path:
        decode_recording.write_table(out / "pairs.csv", pair_rows, PAIR_FIELDS)
    return event_rows, pair_rows, clock_rows


def self_test():
    """Run on a made-up list, a made-up recording and made-up announcements; every value is fictitious."""
    assert changes([(1.0, 0), (2.0, 0), (3.0, 1), (4.0, 1), (5.0, 0)]) == [(2.0, 3.0, 0, 1), (4.0, 5.0, 1, 0)]
    assert seconds_of("01:02:03") == 3723 and seconds_of("01:02") == 3720 and clock(3723.9) == "01:02:03"
    assert file_time("2031-02-03_04-05-06_name.csv") == (datetime.date(2031, 2, 3), 14706)
    assert file_time("name.csv") == (None, None) and file_time("2031-13-03_04-05-06.csv") == (None, None)
    assert matches("0>1", 0, 1) and matches("*>1", 7, 1) and matches("2>*", 2, 0) and not matches("0>1", 1, 0)
    assert pair_one(100.0, [(90.0, 92.0, 0, 1), (130.0, 132.0, 0, 1)], 30.0) == (130.0, 132.0, 0, 1)
    assert pair_one(100.0, [(400.0, 402.0, 0, 1)], 0.0) is None

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        head = '"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";\n'
        burst = "".join('"50.0";"Altitude (GPS)";"1";"";"1.5";"2.5";\n' for _ in range(BURST + 1))
        (tmp / "burst.csv").write_text(head + burst + '"70.5";"T pedal [1111]";"0";"";"1.5";"2.5";\n', encoding="utf-8")
        assert first_line(tmp / "burst.csv") == 70.5
        (tmp / "plain.csv").write_text(head + '"60.5";"T pedal [1111]";"0";"";"1.5";"2.5";\n', encoding="utf-8")
        assert first_line(tmp / "plain.csv") == 60.5
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "T pedal [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A", "SkipCycles": 0},
            {"NM": "T lever [2222]", "HDR": "DADAF1", "CMD": "222222", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "T level [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "A", "SkipCycles": 0},
            {"NM": "T counter [4444]", "HDR": "DADAF1", "CMD": "224444", "FR": "A*16777216+B*65536+C*256+D",
             "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8")
        # The recording clock is 20 s ahead: the file is named 01:00:00, its first line says 01:00:22,
        # the pedal is pressed at 01:01:00 true time (logged from 3680 s) and announced at 01:01:02.
        lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
        for index in range(60):
            now = 3622 + 2 * index
            pedal = 1 if 3680 <= now < 3700 else 0
            lever = 513 if now >= 3690 else 2
            level = 90 if now >= 3660 else 30
            lines.append(f'"{now}.0";"T pedal [1111]";"{pedal}";"";"1.5";"2.5";')
            lines.append(f'"{now}.1";"T lever [2222]";"{lever}";"";"1.5";"2.5";')
            lines.append(f'"{now}.2";"T level [3333]";"{level}";"";"1.5";"2.5";')
            lines.append(f'"{now}.3";"T counter [4444]";"{7000000 + now - 3622}";"";"1.5";"2.5";')
            lines.append(f'"{now}.4";"Wheel pace";"{12.5 if 3640 <= now < 3650 else 0}";"";"1.5";"2.5";')
        name = "2031-02-03_01-00-00_test.csv"
        (tmp / "rec" / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        (tmp / "watch.csv").write_text(
            "name;target;service;id;first_byte;width;mask;threshold;comment\n"
            "pedal;DA;22;1111;0;1;;;\n"
            "lever;DA;22;2222;0;2;00FF;;low byte only\n"
            "high;DA;22;3333;0;1;;50;above 50\n"
            "absent;DA;22;9999;0;1;;;\n"
            "rolling;sensor;;wheel pace;;;;0;a sensor of no list\n"
            "missing;sensor;;no such sensor;;;;0;\n", encoding="utf-8")
        (tmp / "said.csv").write_text(
            "recording;time;signal;change;order;text\n"
            "01-00-00_test;01:01:02;pedal;0>1;after;pressed\n"
            "01-00-00_test;01:01:15;pedal;1>0;before;about to release\n"
            "01-00-00_test;01:01:12;lever;2>1;;moved, said while doing it: no bound\n"
            "01-00-00_test;01:00:22;rolling;0>1;;a sensor of no list\n"
            "01-00-00_test;01:00:22;missing;0>1;;a sensor the recording does not hold\n"
            "01-00-00_test;01:01:12;absent;0>1;after;not in the list\n"
            "01-00-00_test;01:01:12;high;1>0;after;never happens\n"
            "another file;01:01:02;pedal;0>1;after;not this recording\n"
            "01-00-00_test;01:00:50;;;;said without any expected change\n", encoding="utf-8")
        events, pairs, clocks = run(tmp / "rec", [tmp / "lists"], tmp / "watch.csv", tmp / "out",
                                    tmp / "said.csv", "DA:22:4444:7000000")
        seen = [(e["signal"], e["before"], e["after"], e["old"], e["new"]) for e in events]
        assert seen == [("pedal", "3678.000", "3680.000", 0, 1), ("pedal", "3698.000", "3700.000", 1, 0),
                        ("lever", "3688.100", "3690.100", 2, 1), ("high", "3658.200", "3660.200", 0, 1),
                        ("rolling", "3638.400", "3640.400", 0, 1), ("rolling", "3648.400", "3650.400", 1, 0)], seen
        by_key = {(p["signal"], p["change"]): p for p in pairs}
        assert len(pairs) == 7 and by_key[("pedal", "0>1")]["low"] == 16.0 and by_key[("pedal", "0>1")]["high"] == 18.0
        assert by_key[("pedal", "1>0")]["high"] == 25.0 and by_key[("lever", "2>1")]["low"] == 16.1
        assert by_key[("rolling", "0>1")]["low"] == 16.4 and by_key[("missing", "0>1")]["status"] == "signal not read"
        assert by_key[("absent", "0>1")]["status"] == "signal not read"
        assert by_key[("high", "1>0")]["status"] == "no such change"
        (row,) = clocks
        assert row["file_time"] == "01:00:00" and row["lead_bound"] == "22.0" and row["pairs"] == 4, row
        assert row["low_after_max"] == "16.0" and row["high_before_min"] == "25.0", row
        assert row["counter_readings"] == 60 and row["counter_origin_min"] == row["counter_origin_max"], row
        day = (datetime.date(2031, 2, 3) - datetime.date(2000, 1, 1)).days * 86400
        assert float(row["counter_origin_median"]) == day + 3622.3, row
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--watch", help="table of the watched states")
    parser.add_argument("--announcements", help="table of the announced changes")
    parser.add_argument("--counter", help="a counter of seconds, as target:service:id:offset")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.watch and args.out):
        parser.error("--recordings, --lists, --watch and --out are required")
    events, pairs, clocks = run(args.recordings, args.lists, args.watch, args.out, args.announcements, args.counter)
    print(f"{len(clocks)} recordings, {len(events)} changes of watched states, "
          f"{sum(1 for p in pairs if p['status'] == 'paired')} of {len(pairs)} announced changes paired")


if __name__ == "__main__":
    main()
