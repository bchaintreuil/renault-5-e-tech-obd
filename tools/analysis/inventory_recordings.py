#!/usr/bin/env python3
"""Index Car Scanner recordings against the sensor lists that produced them.

Car Scanner logs one line per reading: time of day in seconds, sensor name,
decoded value, unit, and sometimes the phone's position. The sensor name is
the only link to the request, so each recording must be matched with the
`.csp` sensor list that was loaded when it was made. This script does that
and writes four tables:

    recordings.csv   one line per recording (time span, rows, list used)
    sensors.csv      one line per recording and sensor (request, formula,
                     number of readings, period, number of distinct values)
    coverage.csv     one line per request (ECU and DID, or Mode 01 PID) and
                     one column per recording: the number of readings
    unmatched.csv    sensor names found in no list (the app's own sensors)

Usage:

    python3 tools/analysis/inventory_recordings.py \
        --recordings <dir with .csv> --lists <dir with .csp> [<dir> ...] \
        --out <dir outside the repository> [--pids data/pids-29bit.csv]

    python3 tools/analysis/inventory_recordings.py --self-test

Privacy: recordings are private (values read on a car, positions). The
output tables hold values too, so the script refuses to write inside a git
work tree. Positions are never copied: only their presence is counted.
Standard library only.
"""
import argparse
import collections
import csv
import json
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile

GPS_MARK = "(GPS)"
GPS_SPEED = "Speed (GPS)"     # of what the application derives from its GPS, the one sensor that is no position
RAW_FORMULAS = {
    "A": 1,
    "A*256+B": 2,
    "A*65536+B*256+C": 3,
    "A*16777216+B*65536+C*256+D": 4,
}
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
BYTE_NAMES = list(LETTERS) + [a + b for a in LETTERS for b in LETTERS]  # the bytes of a response: A to Z, then AA, AB...
FUNCTIONS = r"\{[^}]*\}|SIGNED|FLOAT"  # sensor calls and functions, whose letters are no bytes


def formula_bytes(formula):
    """Return the 1-based index of the last data byte a formula uses."""
    used = set(re.findall(r"\b([A-Z]{1,2})\b", re.sub(FUNCTIONS, "", formula)))
    if not used:
        return 0
    return max(BYTE_NAMES.index(c) for c in used) + 1


def describe_request(hdr, cmd):
    """Split a header and a command into (bus, target, service, identifier)."""
    hdr = hdr.upper()
    cmd = cmd.upper()
    service, ident = cmd[:2], cmd[2:]
    if len(hdr) == 6 and hdr.startswith("DA") and hdr.endswith("F1"):
        return "29-bit", hdr[2:4], service, ident
    if len(hdr) == 6 and hdr.startswith("DB") and hdr.endswith("F1"):
        return "29-bit", "functional", service, ident
    if len(hdr) == 3:
        return "11-bit", hdr, service, ident
    return "?", hdr, service, ident


def load_lists(dirs):
    """Read every .csp file: {list name: {sensor name: definition}}."""
    lists = {}
    for d in dirs:
        for path in sorted(pathlib.Path(d).glob("*.csp")):
            sensors = {}
            for item in json.loads(path.read_text(encoding="utf-8-sig")):  # the application writes a byte order mark
                bus, target, service, ident = describe_request(
                    item.get("HDR", ""), item.get("CMD", "")
                )
                formula = item.get("FR", "")
                sensors[item["NM"]] = {
                    "bus": bus,
                    "target": target,
                    "service": service,
                    "id": ident,
                    "formula": formula,
                    "raw_bytes": RAW_FORMULAS.get(formula.replace(" ", ""), 0),
                    "last_byte": formula_bytes(formula),
                    "priority": int(item.get("SkipCycles", 0)) + 1,
                }
            lists[path.name] = sensors
    return lists


def read_recording(path):
    """Yield (time, sensor, value, has_position) for each line of a recording."""
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.reader(f, delimiter=";", quotechar='"')
        header = next(reader, [])
        lat = header.index("LATITUDE") if "LATITUDE" in header else -1
        for row in reader:
            if len(row) < 3:
                continue
            try:
                t = float(row[0])
            except ValueError:
                continue
            pos = lat >= 0 and len(row) > lat and row[lat] not in ("", "0")
            yield t, row[1], row[2], pos


def hms(seconds):
    s = int(seconds)
    return "%02d:%02d:%02d" % (s // 3600 % 24, s // 60 % 60, s % 60)


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def analyse(path, lists):
    """Return (summary dict, per-sensor rows, unmatched names) for a recording."""
    series = collections.defaultdict(list)
    rows = 0
    with_position = 0
    for t, name, value, pos in read_recording(path):
        rows += 1
        with_position += pos
        series[name].append((t, value))

    names = set(series)
    overlap = {k: len(names & set(v)) for k, v in lists.items()}
    best = max(overlap, key=lambda k: (overlap[k], -len(lists[k])), default="")
    if best and overlap[best] == 0:
        best = ""

    sensor_rows = []
    unmatched = collections.Counter()
    custom_times = []
    obd_times = []
    for name, points in series.items():
        times = [t for t, _ in points]
        definition, source = None, ""
        if best and name in lists[best]:
            definition, source = lists[best][name], best
        else:
            for other, sensors in lists.items():
                if name in sensors:
                    definition, source = sensors[name], other
                    break
        if GPS_MARK not in name:
            obd_times.extend(times)
        if definition is None:
            unmatched[name] = len(points)
            continue
        custom_times.extend(times)
        values = [v for _, v in points]
        numeric = [x for x in map(number, values) if x is not None]
        counts = collections.Counter(values)
        gaps = [b - a for a, b in zip(times, times[1:]) if b > a]
        sensor_rows.append(
            {
                "recording": path.name,
                "sensor": name,
                "list": source,
                "bus": definition["bus"],
                "target": definition["target"],
                "service": definition["service"],
                "id": definition["id"],
                "formula": definition["formula"],
                "raw_bytes": definition["raw_bytes"],
                "last_byte": definition["last_byte"],
                "priority": "1/%d" % definition["priority"],
                "readings": len(points),
                "first": hms(times[0]),
                "last": hms(times[-1]),
                "median_period_s": "%.2f" % statistics.median(gaps) if gaps else "",
                "distinct_values": len(counts),
                "most_frequent": counts.most_common(1)[0][0],
                "min": "%g" % min(numeric) if numeric else "",
                "max": "%g" % max(numeric) if numeric else "",
            }
        )

    span = custom_times or obd_times or [0.0]
    start, end = min(span), max(span)
    after = sum(
        1 for name, pts in series.items() for t, _ in pts if t > end + 60
    )
    per_target = collections.Counter(
        (r["target"], r["service"]) for r in sensor_rows
    )
    summary = {
        "recording": path.name,
        "start": hms(start),
        "end": hms(end),
        "duration_s": int(end - start),
        "rows": rows,
        "rows_matched": sum(r["readings"] for r in sensor_rows),
        "rows_after_end": after,
        "rows_with_position": with_position,
        "sensors": len(series),
        "sensors_matched": len(sensor_rows),
        "sensors_unmatched": len(unmatched),
        "list": best,
        "list_size": len(lists[best]) if best else 0,
        "list_sensors_never_read": len(set(lists[best]) - names) if best else 0,
        "sensors_from_other_lists": sum(1 for r in sensor_rows if r["list"] != best),
        "requests_by_target": " ".join(
            "%s/%s:%d" % (t, s, n) for (t, s), n in sorted(per_target.items())
        ),
    }
    return summary, sensor_rows, unmatched


def write_table(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def inside_git(path):
    try:
        probe = subprocess.run(
            ["git", "-C", str(path), "rev-parse", "--is-inside-work-tree"],
            capture_output=True,
            text=True,
        )
    except OSError:
        return False
    return probe.returncode == 0 and probe.stdout.strip() == "true"


def run(recordings_dir, list_dirs, out_dir, pids_csv=None, allow_git=False):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    if inside_git(out) and not allow_git:
        sys.exit("Refusing to write private tables inside a git work tree: %s" % out)

    lists = load_lists(list_dirs)
    summaries, sensors = [], []
    unmatched = collections.defaultdict(dict)
    files = sorted(pathlib.Path(recordings_dir).glob("*.csv"))
    for path in files:
        summary, rows, missing = analyse(path, lists)
        summaries.append(summary)
        sensors.extend(rows)
        for name, n in missing.items():
            unmatched[name][path.name] = n

    cover = collections.defaultdict(lambda: collections.Counter())
    widest = collections.Counter()
    for r in sensors:
        key = (r["bus"], r["target"], r["service"], r["id"])
        cover[key][r["recording"]] += r["readings"]
        widest[key] = max(widest[key], r["last_byte"])

    known_length = {}
    if pids_csv:
        with open(pids_csv, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                key = ("29-bit", row["ecu"].upper(), "22", row["did"].upper())
                known_length[key] = row["length_bytes"]
                cover.setdefault(key, collections.Counter())

    names = [p.name for p in files]
    cover_rows = []
    for key in sorted(cover):
        row = dict(zip(("bus", "target", "service", "id"), key))
        row["length_bytes"] = known_length.get(key, "")
        row["last_byte_read"] = widest.get(key, 0) or ""
        row["recordings"] = sum(1 for n in names if cover[key][n])
        row["readings"] = sum(cover[key].values())
        for n in names:
            row[n] = cover[key][n] or ""
        cover_rows.append(row)

    write_table(out / "recordings.csv", summaries, list(summaries[0]) if summaries else [])
    write_table(out / "sensors.csv", sensors, list(sensors[0]) if sensors else [])
    write_table(
        out / "coverage.csv",
        cover_rows,
        ["bus", "target", "service", "id", "length_bytes", "last_byte_read",
         "recordings", "readings"] + names,
    )
    write_table(
        out / "unmatched.csv",
        [
            dict({"sensor": k, "recordings": len(v), "readings": sum(v.values())},
                 **{n: v.get(n, "") for n in names})
            for k, v in sorted(unmatched.items())
        ],
        ["sensor", "recordings", "readings"] + names,
    )
    return summaries, sensors, cover_rows


def self_test():
    """Run on a made-up list and recording; values are fictitious."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "T1 one [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "T1 two [2222]", "HDR": "DADBF1", "CMD": "222222", "FR": "(A)/2", "SkipCycles": 3},
            {"NM": "T1 never [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "E*256+F", "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8-sig")
        lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
        for i in range(10):
            lines.append('"%d.5";"T1 one [1111]";"%d";"";"0";"0";' % (1000 + 2 * i, 40 + i % 2))
            lines.append('"%d.6";"Vehicle speed";"0";"km/h";"1.5";"2.5";' % (1000 + 2 * i))
        lines.append('"1004.0";"T1 two [2222]";"12.5";"";"0";"0";')
        lines.append('"9000.0";"Altitude (GPS)";"1";"m";"0";"0";')
        (tmp / "rec" / "sample.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
        summaries, rows, cover = run(tmp / "rec", [tmp / "lists"], tmp / "out")
        s = summaries[0]
        assert s["list"] == "test.csp" and s["sensors_matched"] == 2, s
        assert s["start"] == "00:16:40" and s["duration_s"] == 18, s
        assert s["rows_after_end"] == 1 and s["rows_with_position"] == 10, s
        assert s["list_sensors_never_read"] == 1 and s["sensors_unmatched"] == 2, s
        one = next(r for r in rows if r["id"] == "1111")
        assert one["raw_bytes"] == 2 and one["distinct_values"] == 2, one
        assert one["median_period_s"] == "2.00" and one["target"] == "DA", one
        assert formula_bytes("0-(SIGNED(A)*16777216+B*65536+C*256+D)/1000") == 4
        assert formula_bytes("I*256+J") == 10
        assert formula_bytes("AK*16777216+AL*65536+AM*256+AN") == 40
        assert formula_bytes("FLOAT(A*16777216+B*65536+C*256+D)-{CEL A [DB 9007]}") == 4
        assert len(cover) == 2, cover
        text = (tmp / "out" / "sensors.csv").read_text(encoding="utf-8")
        assert "2.5" not in text.replace("12.5", ""), "position leaked"
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--pids", help="data/pids-29bit.csv, to list the DIDs never recorded")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.out):
        parser.error("--recordings, --lists and --out are required")
    summaries, sensors, cover = run(args.recordings, args.lists, args.out, args.pids)
    print("%d recordings, %d sensor series, %d distinct requests" % (
        len(summaries), len(sensors), len(cover)))


if __name__ == "__main__":
    main()
