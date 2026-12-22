#!/usr/bin/env python3
"""Say what the answers of an ECU look like, DID by DID, from their bytes alone.

A sweep reads every DID of an ECU once or twice with the car standing. With
no open source and no live recording, the bytes themselves still tell what
kind of thing a DID holds: a text, an empty slot, a 32-bit float, a small
signed number that hovers around zero. This script sorts the answers of one
ECU into such forms:

    forms-<ecu>.csv   one line per DID: length, readings, distinct answers,
                      the form, and the values read that way

Forms, first match wins:

    masked         a private answer hidden by the index
    truncated      no complete answer (the DID exists, its content is unknown)
    zeros, ones    every byte 00, or every byte FF (an empty or unset slot)
    filler         one byte repeated (not 00 or FF), two bytes or more
    text           printable ASCII, three bytes or more (padding allowed)
    float32        four bytes that read as a big-endian IEEE 754 number of
                   ordinary size in every answer (zero, or between 0.0001 and
                   1 000 000 in absolute value), and not zero in all of them.
                   An integer almost never passes: 1 reads as 1.4e-45. A
                   support mask can pass (four bytes with the right top
                   bits): run support_masks.py first and trust its verdict.
    float32 array  eight bytes or more, a multiple of four, every group of
                   four passing the same test and half of them non-zero
    signed         one, two or four bytes that are small on both sides of
                   zero across the answers (some start with FF, the others
                   are small): a signed quantity near zero
    integer        one to four bytes, anything else: the unsigned value
    bytes          longer answers of no recognised form

The `values` column gives the reading that goes with the form (the text,
the floats, the signed or unsigned integers), one per distinct answer, most
frequent first. `moves` is `yes` when the complete answers differ: the only
sign of life a sweep can give.

A form is a description, not a meaning: a float of 400 is not yet a voltage.
But a block of DIDs that are all floats, or a DID that changes sign between
two readings, narrows what the DID can be, and a text or an empty slot
closes the question.

Usage:

    python3 tools/analysis/payload_forms.py --sweep <pelican_readings.csv> --ecu DF [--log <label>] \
        --out <dir outside the repository>
    python3 tools/analysis/payload_forms.py --self-test

`--sweep` is written by pelican_dids.py with `--readings`. The table holds
values read on a car: the script refuses to write inside a git work tree.
Standard library only.
"""
import argparse
import collections
import csv
import math
import pathlib
import struct
import subprocess
import tempfile

FIELDS = ["ecu", "did", "length_bytes", "readings", "complete", "distinct", "moves", "form", "values", "payloads"]
MASKED = "(masked)"


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def shown(number):
    return f"{number:.6g}"


def ordinary(number):
    """True for a float of a size a physical quantity could have."""
    return number == 0 or (not math.isnan(number) and 1e-4 <= abs(number) <= 1e6)


def floats(payload):
    return [struct.unpack(">f", payload[index:index + 4])[0] for index in range(0, len(payload), 4)]


def signed(payload):
    value = int.from_bytes(payload, "big")
    return value - (1 << 8 * len(payload)) if payload[0] & 0x80 else value


def form_of(payloads):
    """(form, values) for the distinct complete answers of one DID, most frequent first."""
    length = len(payloads[0])
    if any(len(payload) != length for payload in payloads):
        return "bytes", ""
    if all(not any(payload) for payload in payloads):
        return "zeros", ""
    if all(all(byte == 0xFF for byte in payload) for payload in payloads):
        return "ones", ""
    if length >= 2 and all(len(set(payload)) == 1 for payload in payloads):
        return "filler", " | ".join(f"{payload[0]:02X}" for payload in payloads)
    if length >= 3 and all(all(32 <= byte < 127 or byte in (0, 0xFF) for byte in payload) for payload in payloads) \
            and all(sum(32 < byte < 127 for byte in payload) >= max(3, length // 4) for payload in payloads):
        return "text", " | ".join(bytes(byte for byte in payload if 32 <= byte < 127).decode("ascii").strip()
                                  for payload in payloads)
    if length == 4:
        numbers = [floats(payload)[0] for payload in payloads]
        if all(ordinary(number) for number in numbers) and any(number != 0 for number in numbers):
            return "float32", " | ".join(shown(number) for number in numbers)
    if length >= 8 and length % 4 == 0:
        groups = [floats(payload) for payload in payloads]
        if all(ordinary(number) for group in groups for number in group) \
                and all(2 * sum(number != 0 for number in group) >= len(group) for group in groups):
            return "float32 array", " | ".join(" ".join(shown(number) for number in group) for group in groups)
    if length in (1, 2, 4):
        values = [signed(payload) for payload in payloads]
        limit = 1 << (8 * length - 2)       # a quarter of the range on each side of zero
        if any(value < 0 for value in values) and all(abs(value) < limit for value in values) \
                and (length > 1 or any(value >= 0 for value in values)):
            return "signed", " | ".join(str(value) for value in values)
    if length <= 4:
        return "integer", " | ".join(str(int.from_bytes(payload, "big")) for payload in payloads)
    return "bytes", ""


def run(sweep, ecu, out_dir, log=None):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecu = ecu.upper()
    seen = collections.defaultdict(lambda: {"readings": 0, "complete": collections.Counter(), "masked": False, "cut": set()})
    for row in read(sweep):
        if row["ecu"].upper() != ecu or row["service"] != "22" or (log and row["log"] != log):
            continue
        entry = seen[row["id"].upper()]
        entry["readings"] += 1
        text = row["payload"].strip()
        if text == MASKED:
            entry["masked"] = True
        elif row["complete"] == "yes" and text:
            entry["complete"][bytes.fromhex(text)] += 1
        elif text:
            entry["cut"].add(text)
    rows = []
    for did, entry in sorted(seen.items()):
        payloads = [payload for payload, _ in entry["complete"].most_common()]
        if entry["masked"]:
            form, values = "masked", ""
        elif not payloads:
            form, values = "truncated", ""
        else:
            form, values = form_of(payloads)
        rows.append({"ecu": ecu, "did": did, "length_bytes": len(payloads[0]) if payloads else "",
                     "readings": entry["readings"], "complete": sum(entry["complete"].values()), "distinct": len(payloads),
                     "moves": "yes" if len(payloads) > 1 else "" if not payloads else "no", "form": form, "values": values[:300],
                     "payloads": "" if entry["masked"] else " ".join(payload.hex().upper()[:48] for payload in payloads[:3])})
    with open(out_dir / f"forms-{ecu.lower()}.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return rows


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on a made-up sweep; every identifier and payload is fictitious."""
    def one(*texts):
        return form_of([bytes.fromhex(text) for text in texts])
    assert one("0000") == ("zeros", "") and one("FFFFFF") == ("ones", "") and one("5A5A5A") == ("filler", "5A")
    assert one("4D4144452D555020") == ("text", "MADE-UP") and one("41420000", "41430000")[0] == "float32"
    assert one("41200000", "C1200000") == ("float32", "10 | -10") and one("00000001") == ("integer", "1")
    assert one("00000000", "41200000") == ("float32", "0 | 10") and one("4120000041200000") == ("float32 array", "10 10")
    assert one("4120000000000000")[0] == "float32 array" and one("4120000000000000" + "00000000" * 2) == ("bytes", "")
    assert one("00000011", "FFFFFFE3") == ("signed", "17 | -29") and one("FFF0") == ("signed", "-16") and one("FE")[0] == "integer"
    assert one("FE", "03") == ("signed", "-2 | 3") and one("8000") == ("integer", "32768") and one("1234", "12") == ("bytes", "")
    assert one("0102030405") == ("bytes", "") and one("2D2D") == ("filler", "2D") and one("7F800000")[0] == "integer"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "sweep.csv").write_text(
            "log,timestamp,utc,source,ecu,service,id,complete,payload\n"
            "made,1,,3,DA,22,1001,yes,41200000\nmade,2,,3,DA,22,1001,yes,41200000\nmade,3,,3,DA,22,1001,yes,41300000\n"
            "made,4,,3,DA,22,1002,,4142\nmade,5,,3,DA,22,1003,yes,(masked)\nmade,6,,3,DA,22,1004,yes,0000\n"
            "made,7,,3,DB,22,1001,yes,FFFF\nmade,8,,3,DA,01,0D,yes,00\nother,9,,3,DA,22,1005,yes,01\n", encoding="utf-8")
        rows = {row["did"]: row for row in run(tmp / "sweep.csv", "da", tmp / "out", log="made")}
        assert sorted(rows) == ["1001", "1002", "1003", "1004"], sorted(rows)
        first = rows["1001"]
        assert (first["form"], first["values"], first["readings"], first["distinct"], first["moves"]) == ("float32", "10 | 11", 3, 2, "yes")
        assert first["payloads"] == "41200000 41300000" and first["length_bytes"] == 4
        assert (rows["1002"]["form"], rows["1002"]["moves"], rows["1002"]["complete"]) == ("truncated", "", 0)
        assert rows["1003"]["form"] == "masked" and rows["1003"]["payloads"] == "" and rows["1004"]["form"] == "zeros"
        assert "1005" in {row["did"] for row in run(tmp / "sweep.csv", "DA", tmp / "out2")}
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--sweep", help="pelican_readings.csv written by pelican_dids.py --readings")
    parser.add_argument("--ecu", help="ECU to describe, for example DF")
    parser.add_argument("--log", help="keep only this log of the table")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.sweep and args.ecu and args.out):
        parser.error("--sweep, --ecu and --out are required")
    rows = run(args.sweep, args.ecu, args.out, args.log)
    counts = collections.Counter(row["form"] for row in rows)
    print(f"{args.ecu.upper()}: {len(rows)} DIDs: " + ", ".join(f"{count} {form}" for form, count in counts.most_common())
          + f"; {sum(1 for row in rows if row['moves'] == 'yes')} move")


if __name__ == "__main__":
    main()
