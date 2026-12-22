#!/usr/bin/env python3
"""Check the DIDs that look like support masks against what the ECU really answered.

Many ECUs describe themselves: a DID whose number ends a block of 32
(`xx00`, `xx20`, `xx40` ...) returns 4 bytes, one bit per following DID, the
way OBD-II PID `00` lists PIDs `01` to `20`; other ECUs return 32 bytes, one
bit for each of the 256 DIDs of a block. Such a DID is only "a support mask"
if its bits match the DIDs the ECU answers. A full sweep gives the list of
answered DIDs, so the claim can be checked:

    masks-<ecu>.csv          one line per candidate: the DIDs its bits announce,
                             the DIDs answered in the same span, how many are in
                             both, and a verdict
    masks-<ecu>-by-did.csv   the same result as a check per DID (`passed`,
                             `inconclusive`, `noted`), in the form grade_dids.py
                             takes with `--checks`

Candidates:

    range mask     a DID that is a multiple of 0x20 with a complete answer
                   of 4 bytes: bit 31 (first bit) announces DID + 1, bit 0
                   announces DID + 0x20
    block bitmap   a complete answer of 32 bytes: bit n (first bit = 0)
                   announces DID (block x 0x100 + n), where `block` is the low
                   byte of the DID that carries the bitmap. Both bit orders
                   are tried and the one that fits best is kept (`bit_order`).
                   The identification ranges (`F100` to `F1FF`, `F800` to
                   `F8FF`) are left out: their 32-byte answers are text.

Verdicts:

    exact          the bits announce exactly the DIDs that answered
    announces more every answered DID is announced, and some announced DIDs
                   did not answer (not served in this state, or a mask
                   inherited from a larger software family)
    announces less every announced DID answered, some answered DIDs are not
                   announced
    differs        neither set contains the other: probably not a mask of
                   this span, or another attribute than "readable"
    nothing        no bit set and nothing answered in the span

A range mask whose last bit is set announces the next mask DID; the column
`next_mask` says whether that DID answered. The share of matching bits is
in `agreement` (out of 32 or 256).

In the per-DID table, `exact` is a passed check (`mask[static]@sweep`: the
content of one answer against the list of DIDs that answered, two readings
that do not depend on each other), `nothing` is inconclusive (an answer of
zeros proves little), and the three other verdicts are only noted: whether
they contradict a claim depends on the claim ("readable DIDs" or another
attribute), which this script does not know.

`--log` keeps one log of the table (a sweep); without it every positive
answer of the ECU counts as "answered". Truncated answers count as answered
(the DID exists) but cannot be read as masks.

Usage:

    python3 tools/analysis/support_masks.py --sweep <pelican_readings.csv> --ecu DF [--log <label>] \
        --out <dir outside the repository>
    python3 tools/analysis/support_masks.py --self-test

`--sweep` is written by pelican_dids.py with `--readings`. The output only
holds DID numbers and counts, but it sits next to tables that hold values
read on a car: the script refuses to write inside a git work tree.
Standard library only.
"""
import argparse
import collections
import csv
import pathlib
import subprocess
import tempfile

FIELDS = ["ecu", "did", "kind", "bit_order", "first", "last", "announced", "answered", "both", "announced_only",
          "answered_only", "agreement", "verdict", "next_mask", "announced_only_dids", "answered_only_dids"]


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def load(path, ecu, log=None):
    """(answered DIDs, {did: most frequent complete payload}) for service 22 of one ECU."""
    answered, payloads = set(), collections.defaultdict(collections.Counter)
    for row in read(path):
        if row["ecu"].upper() != ecu or row["service"] != "22" or (log and row["log"] != log):
            continue
        did = int(row["id"], 16)
        answered.add(did)
        text = row["payload"].strip()
        if row["complete"] == "yes" and text and len(text) % 2 == 0 and all(c in "0123456789ABCDEFabcdef" for c in text):
            payloads[did][bytes.fromhex(text)] += 1
    return answered, {did: seen.most_common(1)[0][0] for did, seen in payloads.items()}


def verdict_of(announced, answered):
    if not announced and not answered:
        return "nothing"
    if announced == answered:
        return "exact"
    if answered <= announced:
        return "announces more"
    if announced <= answered:
        return "announces less"
    return "differs"


def listed(dids):
    return " ".join(f"{did:04X}" for did in sorted(dids)[:16]) + (" ..." if len(dids) > 16 else "")


def check(ecu, answered, payloads):
    rows = []
    for did, payload in sorted(payloads.items()):
        if len(payload) == 4 and did % 0x20 == 0:
            value = int.from_bytes(payload, "big")
            span = range(did + 1, did + 0x21)
            options = [("", {did + 1 + index for index in range(32) if value >> (31 - index) & 1})]
            kind = "range mask"
        elif len(payload) == 32 and did >> 8 not in (0xF1, 0xF8):
            block = (did & 0xFF) << 8
            span = range(block, block + 0x100)
            options = [("first bit first", {block + n for n in range(256) if payload[n // 8] >> (7 - n % 8) & 1}),
                       ("last bit first", {block + n for n in range(256) if payload[n // 8] >> (n % 8) & 1})]
            kind = "block bitmap"
        else:
            continue
        there = {other for other in answered if other in span}
        order, announced = max(options, key=lambda option: len(span) - len(option[1] ^ there))
        row = {"ecu": ecu, "did": f"{did:04X}", "kind": kind, "bit_order": order, "first": f"{span[0]:04X}",
               "last": f"{span[-1]:04X}", "announced": len(announced), "answered": len(there),
               "both": len(announced & there), "announced_only": len(announced - there),
               "answered_only": len(there - announced), "agreement": f"{1 - len(announced ^ there) / len(span):.3f}",
               "verdict": verdict_of(announced, there), "next_mask": "",
               "announced_only_dids": listed(announced - there), "answered_only_dids": listed(there - announced)}
        if kind == "range mask":
            row["next_mask"] = ("announced, answered" if span[-1] in there else "announced, no answer") \
                if span[-1] in announced else ("not announced, answered" if span[-1] in there else "not announced")
        rows.append(row)
    return rows


def run(sweep, ecu, out_dir, log=None):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecu = ecu.upper()
    answered, payloads = load(sweep, ecu, log)
    rows = check(ecu, answered, payloads)
    with open(out_dir / f"masks-{ecu.lower()}.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    columns = {"exact": "passed", "nothing": "inconclusive"}
    labels = {"exact": "mask[static]@sweep", "nothing": "mask-empty[static]@sweep"}
    with open(out_dir / f"masks-{ecu.lower()}-by-did.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["ecu", "did", "passed", "failed", "inconclusive", "noted"])
        writer.writeheader()
        for row in rows:
            label = labels.get(row["verdict"], "mask-" + row["verdict"].replace(" ", "-") + "@sweep")
            writer.writerow({"ecu": ecu, "did": row["did"], columns.get(row["verdict"], "noted"): label})
    return answered, rows


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on a made-up sweep; every identifier and payload is fictitious."""
    assert verdict_of(set(), set()) == "nothing" and verdict_of({1}, {1}) == "exact" and verdict_of({1, 2}, {1}) == "announces more"
    assert verdict_of({1}, {1, 2}) == "announces less" and verdict_of({1}, {2}) == "differs" and listed({1, 0x2F}) == "0001 002F"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        bitmap = bytearray(32)
        for number in (0x00, 0x01, 0x20, 0x40):   # block 0x10: DIDs 1000, 1001, 1020, 1040
            bitmap[number // 8] |= 0x80 >> number % 8
        lines = ["log,timestamp,utc,source,ecu,service,id,complete,payload",
                 "made,1,,3,DA,22,1000,yes,C0000001",    # announces 1001, 1002 and 1020
                 "made,2,,3,DA,22,1001,yes,12", "made,3,,3,DA,22,1002,,34", "made,4,,3,DA,22,1020,yes,00000000",
                 "made,5,,3,DA,22,1040,yes,A0000000",    # announces 1041 and 1043, which never answered
                 "made,6,,3,DA,22,1080,yes,1234",        # two bytes: not a candidate
                 "made,7,,3,DA,22,2000,yes,40000000",    # announces 2002, the ECU answers 2001
                 "made,8,,3,DA,22,2001,yes,00",
                 "made,8,,3,DA,22,3000,yes,00000000",    # announces nothing, and nothing answers after it
                 "made,9,,3,DA,22,DF10,yes," + bitmap.hex().upper(),
                 "made,9,,3,DA,22,F195,yes," + (b"MADE-UP TEXT".ljust(32)).hex().upper(),   # 32 bytes of text
                 "made,10,,3,DB,22,1000,yes,FFFFFFFF", "made,11,,3,DA,01,00,yes,FFFFFFFF",
                 "other,12,,3,DA,22,1003,yes,00"]
        (tmp / "sweep.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
        answered, rows = run(tmp / "sweep.csv", "da", tmp / "out", log="made")
        assert len(answered) == 11 and 0x1003 not in answered and 0x1002 in answered
        by = {row["did"]: row for row in rows}
        assert sorted(by) == ["1000", "1020", "1040", "2000", "3000", "DF10"], sorted(by)
        assert by["3000"]["verdict"] == "nothing" and by["3000"]["next_mask"] == "not announced"
        first = by["1000"]
        assert (first["kind"], first["announced"], first["answered"], first["both"], first["verdict"]) == ("range mask", 3, 3, 3, "exact")
        assert first["next_mask"] == "announced, answered" and first["agreement"] == "1.000" and first["first"] == "1001"
        assert by["1020"]["verdict"] == "announces less" and by["1020"]["answered_only_dids"] == "1040"
        assert by["1020"]["next_mask"] == "not announced, answered"
        assert by["1040"]["verdict"] == "announces more" and by["1040"]["announced_only_dids"] == "1041 1043"
        assert by["1040"]["next_mask"] == "not announced" and "1080" not in by
        assert by["2000"]["verdict"] == "differs" and by["2000"]["agreement"] == "0.938"
        block = by["DF10"]
        assert (block["kind"], block["bit_order"], block["first"], block["last"]) == ("block bitmap", "first bit first", "1000", "10FF")
        assert (block["announced"], block["answered"], block["both"], block["verdict"]) == (4, 6, 4, "announces less"), block
        assert block["answered_only_dids"] == "1002 1080"
        with open(tmp / "out" / "masks-da-by-did.csv", newline="", encoding="utf-8") as handle:
            checks = {row["did"]: row for row in csv.DictReader(handle)}
        assert checks["1000"]["passed"] == "mask[static]@sweep" and checks["1000"]["noted"] == "" and len(checks) == 6
        assert checks["3000"]["inconclusive"] == "mask-empty[static]@sweep" and checks["3000"]["passed"] == ""
        assert checks["1040"]["noted"] == "mask-announces-more@sweep" and checks["2000"]["noted"] == "mask-differs@sweep"
        assert checks["1040"]["passed"] == "" and checks["2000"]["failed"] == ""
        answered, rows = run(tmp / "sweep.csv", "DA", tmp / "out2")
        assert 0x1003 in answered and {row["did"]: row["verdict"] for row in rows}["1000"] == "announces less"
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--sweep", help="pelican_readings.csv written by pelican_dids.py --readings")
    parser.add_argument("--ecu", help="ECU to check, for example DF")
    parser.add_argument("--log", help="keep only this log of the table")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.sweep and args.ecu and args.out):
        parser.error("--sweep, --ecu and --out are required")
    answered, rows = run(args.sweep, args.ecu, args.out, args.log)
    verdicts = collections.Counter((row["kind"], row["verdict"]) for row in rows)
    print(f"{args.ecu.upper()}: {len(answered)} DIDs answered, {len(rows)} candidates: "
          + ", ".join(f"{count} {kind} {verdict}" for (kind, verdict), count in sorted(verdicts.items())))


if __name__ == "__main__":
    main()
