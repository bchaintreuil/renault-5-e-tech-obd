#!/usr/bin/env python3
"""Profile every identifier of one ECU from the readings already indexed.

For each DID the script says how it was observed, before anyone gives it a
meaning: how many whole answers, in which logs, how many different answers,
which bytes change, whether it reads as text, and what the live recordings
hold. It writes two tables:

    profile-<ecu>.csv        one line per DID
    profile-<ecu>-bytes.csv  one line per DID and per byte that changes

Columns of the first table:

    length_bytes     length of the whole answers (the most frequent one)
    readings         whole answers, all logs together; `timed` counts those
                     of a timed poll (the same DID asked again and again),
                     `swept` those of a one-pass sweep
    distinct         different answers; `timed_distinct` among timed ones
    changes          how many times the answer differs from the previous one,
                     in time order (2 = one excursion and back, or two steps)
    varying_bytes    0-based positions of the bytes that change, as ranges
    kind             `masked` (private payload hidden by the index), `text`,
                     `constant` or `varies`
    logs             readings per log
    first_utc, last_utc
    constant_payload the answer, when there is only one (start only if long)
    text             the answer as text, when it is printable
    live_*           from the Car Scanner index: recordings that read the DID,
                     readings, the largest number of distinct values in one
                     recording, sensor names

Input: `pelican_readings.csv` written by `pelican_dids.py --readings`
(columns log, timestamp, utc, source, ecu, service, id, complete, payload;
source `1` is a timed poll, `3` a sweep) and, optionally, `sensors.csv`
written by `inventory_recordings.py`.

Usage:

    python3 tools/analysis/did_profile.py --readings <pelican_readings.csv> --ecu DB \
        [--sensors <sensors.csv>] [--skip-log <label> ...] --out <dir outside the repository>
    python3 tools/analysis/did_profile.py --self-test

A session log can contain an earlier log: name the contained one with
`--skip-log`, or its readings count twice. The tables hold values read on a
car: the script refuses to write inside a git work tree.
Standard library only.
"""
import argparse
import collections
import csv
import pathlib
import subprocess
import tempfile

MASKED = "(masked)"
TIMED, SWEPT = "1", "3"
FIELDS = ["ecu", "did", "length_bytes", "readings", "timed", "swept", "distinct", "timed_distinct", "changes",
          "varying_bytes", "kind", "logs", "first_utc", "last_utc", "constant_payload", "text", "live_recordings",
          "live_readings", "live_max_distinct", "live_sensors"]


def ranges(positions):
    """[0, 1, 2, 5] -> `0-2,5`."""
    parts, start, previous = [], None, None
    for position in sorted(positions):
        if start is None:
            start = previous = position
        elif position == previous + 1:
            previous = position
        else:
            parts.append(str(start) if start == previous else f"{start}-{previous}")
            start = previous = position
    if start is not None:
        parts.append(str(start) if start == previous else f"{start}-{previous}")
    return ",".join(parts)


def as_text(payload):
    """Return the payload as text when it is printable ASCII, padding aside; else an empty string."""
    try:
        data = bytes.fromhex(payload)
    except ValueError:
        return ""
    body = data.rstrip(b"\x00\x20\xff")
    if len(body) < 3 or any(byte < 0x20 or byte > 0x7E for byte in body):
        return ""
    return body.decode("ascii")


def profile(readings):
    """Summarise the whole answers of one DID: list of (timestamp, utc, log, source, payload)."""
    readings = sorted(readings)
    payloads = [reading[4] for reading in readings]
    timed = [reading[4] for reading in readings if reading[3] == TIMED]
    lengths = collections.Counter(len(p) // 2 for p in payloads if p != MASKED)
    length = lengths.most_common(1)[0][0] if lengths else ""
    same_length = [p for p in payloads if p != MASKED and len(p) // 2 == length]
    varying = [i for i in range(length or 0) if len({p[2 * i:2 * i + 2] for p in same_length}) > 1]
    distinct = len(set(payloads))
    if MASKED in payloads:
        kind = "masked"
    elif all(as_text(p) for p in payloads):
        kind = "text"
    else:
        kind = "constant" if distinct == 1 else "varies"
    logs = collections.Counter(reading[2] for reading in readings)
    line = {"length_bytes": length, "readings": len(readings), "timed": len(timed),
            "swept": sum(1 for reading in readings if reading[3] == SWEPT), "distinct": distinct,
            "timed_distinct": len(set(timed)),
            "changes": sum(1 for before, after in zip(payloads, payloads[1:]) if before != after),
            "varying_bytes": ranges(varying), "kind": kind,
            "logs": " ".join(f"{log}:{count}" for log, count in sorted(logs.items())),
            "first_utc": readings[0][1], "last_utc": readings[-1][1],
            "constant_payload": (payloads[0][:64] + ("..." if len(payloads[0]) > 64 else "")) if distinct == 1 else "",
            "text": as_text(payloads[0]) if kind == "text" and distinct == 1 else ""}
    per_byte = []
    for position in varying:
        values = [p[2 * position:2 * position + 2] for p in same_length]
        per_byte.append({"byte": position, "distinct": len(set(values)), "lowest": min(values), "highest": max(values),
                         "changes": sum(1 for before, after in zip(values, values[1:]) if before != after)})
    return line, per_byte


def run(readings_path, ecu, out_dir, sensors_path=None, skip_logs=()):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecu = ecu.upper()
    per_did = collections.defaultdict(list)
    with open(readings_path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["ecu"].upper() != ecu or row["service"] != "22" or row["complete"] != "yes" or row["log"] in skip_logs:
                continue
            per_did[row["id"].upper()].append((float(row["timestamp"]), row["utc"], row["log"], row["source"], row["payload"]))
    live = collections.defaultdict(lambda: {"recordings": set(), "readings": 0, "distinct": 0, "sensors": []})
    if sensors_path:
        with open(sensors_path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if row["target"].upper() != ecu or row["service"] != "22":
                    continue
                entry = live[row["id"].upper()]
                entry["recordings"].add(row["recording"])
                entry["readings"] += int(row["readings"] or 0)
                entry["distinct"] = max(entry["distinct"], int(row["distinct_values"] or 0))
                if row["sensor"] not in entry["sensors"]:
                    entry["sensors"].append(row["sensor"])
    lines, byte_lines = [], []
    for did in sorted(set(per_did) | set(live)):
        line = {"ecu": ecu, "did": did}
        if per_did.get(did):
            summary, per_byte = profile(per_did[did])
            line.update(summary)
            byte_lines.extend(dict(entry, ecu=ecu, did=did) for entry in per_byte)
        entry = live.get(did)
        line.update(live_recordings=len(entry["recordings"]) if entry else 0, live_readings=entry["readings"] if entry else 0,
                    live_max_distinct=entry["distinct"] if entry else 0,
                    live_sensors=" | ".join(entry["sensors"])[:300] if entry else "")
        lines.append(line)
    stem = f"profile-{ecu.lower()}"
    with open(out_dir / f"{stem}.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, restval="")
        writer.writeheader()
        writer.writerows(lines)
    with open(out_dir / f"{stem}-bytes.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["ecu", "did", "byte", "distinct", "lowest", "highest", "changes"])
        writer.writeheader()
        writer.writerows(byte_lines)
    return lines, byte_lines


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on made-up readings; every value is fictitious."""
    assert ranges([0, 1, 2, 5]) == "0-2,5" and ranges([]) == "" and ranges([3]) == "3"
    assert as_text("41424344200000") == "ABCD" and as_text("0102") == "" and as_text("4142") == ""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "readings.csv").write_text(
            "log,timestamp,utc,source,ecu,service,id,complete,payload\n"
            "sweep,10.0,2001-01-01T00:00:10Z,3,DB,22,1111,yes,0A0B\n"
            "sweep,11.0,2001-01-01T00:00:11Z,3,DB,22,1111,,0A\n"
            "poll,20.0,2001-01-01T00:00:20Z,1,DB,22,1111,yes,0A0C\n"
            "poll,30.0,2001-01-01T00:00:30Z,1,DB,22,1111,yes,0A0B\n"
            "old,30.0,2001-01-01T00:00:30Z,1,DB,22,1111,yes,0A0B\n"
            "poll,21.0,2001-01-01T00:00:21Z,1,DB,22,2222,yes,4142434400\n"
            "poll,22.0,2001-01-01T00:00:22Z,1,DB,22,3333,yes,(masked)\n"
            "poll,23.0,2001-01-01T00:00:23Z,1,DA,22,1111,yes,FFFF\n"
            "poll,24.0,2001-01-01T00:00:24Z,1,DB,21,1111,yes,FFFF\n")
        (tmp / "sensors.csv").write_text(
            "recording,sensor,target,service,id,readings,distinct_values\n"
            "one.csv,Level,DB,22,1111,40,7\ntwo.csv,Level,DB,22,1111,60,9\none.csv,Other,DB,22,4444,5,1\n")
        lines, byte_lines = run(tmp / "readings.csv", "db", tmp / "out", tmp / "sensors.csv", skip_logs=["old"])
        by = {line["did"]: line for line in lines}
        assert sorted(by) == ["1111", "2222", "3333", "4444"], sorted(by)
        first = by["1111"]
        assert (first["readings"], first["timed"], first["swept"], first["distinct"], first["timed_distinct"]) == (3, 2, 1, 2, 2)
        assert first["changes"] == 2 and first["varying_bytes"] == "1" and first["kind"] == "varies"
        assert first["logs"] == "poll:2 sweep:1" and first["length_bytes"] == 2 and first["constant_payload"] == ""
        assert (first["live_recordings"], first["live_readings"], first["live_max_distinct"]) == (2, 100, 9)
        assert by["2222"]["kind"] == "text" and by["2222"]["text"] == "ABCD" and by["3333"]["kind"] == "masked"
        assert "readings" not in by["4444"] and by["4444"]["live_readings"] == 5
        assert byte_lines == [{"byte": 1, "distinct": 2, "lowest": "0B", "highest": "0C", "changes": 2, "ecu": "DB",
                               "did": "1111"}]
        with open(tmp / "out" / "profile-db.csv", newline="", encoding="utf-8") as handle:
            assert len(list(csv.DictReader(handle))) == 4
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--readings", help="pelican_readings.csv written by pelican_dids.py --readings")
    parser.add_argument("--ecu", help="ECU to profile, for example DB")
    parser.add_argument("--sensors", help="optional sensors.csv written by inventory_recordings.py")
    parser.add_argument("--skip-log", nargs="*", default=[], metavar="LABEL", help="logs contained in another log")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.readings and args.ecu and args.out):
        parser.error("--readings, --ecu and --out are required")
    lines, byte_lines = run(args.readings, args.ecu, args.out, args.sensors, args.skip_log)
    kinds = collections.Counter(line.get("kind", "live only") for line in lines)
    print(f"{len(lines)} identifiers: " + ", ".join(f"{count} {kind}" for kind, count in sorted(kinds.items()))
          + f"; {len(byte_lines)} varying bytes")


if __name__ == "__main__":
    main()
