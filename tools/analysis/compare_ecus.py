#!/usr/bin/env python3
"""Compare the DIDs of two ECUs read in the same Pelican logs: same identifiers, same answers?

Two ECUs of a car often answer the same identifiers: one relays the other,
or both are processors of the same unit. For each DID of the left ECU the
script looks for the same identifier on the right ECU (or the one a pairs
table names) and writes what the readings allow, as a verdict:

    absent        the right ECU does not answer this identifier
    other-length  it answers with another length: same number, other content
    masked        a private payload hidden by the index: not compared
    equal         every left reading equals the right reading nearest in time
    counter       a counter of the pairs table that gained, between the two
                  readings, what the time elapsed predicts
    close         numbers (4 bytes or less, identification texts left out)
                  within --tolerance of each other
    different     anything else

and a class, from fixed rules:

    duplicate     `equal` with a payload that is not trivial; `equal` or `close`
                  when the pairs table says both are the same quantity; `counter`
    own           `absent`, `other-length`, a different identification text
                  (the left ECU has its own identity), or the pairs table says
                  the contents differ
    undetermined  everything else: equal but trivial (one byte, or one byte
                  value repeated: zeros, FF, spaces), close or different
                  without a statement, masked

The pairs table is written by hand, from what open sources say of both ECUs:

    did, right_did, same, left_offset, rate_per_minute, note

`right_did` names the counterpart when its number differs, `same` is yes or
no, `left_offset` is subtracted from the left number before comparing, and
`rate_per_minute` turns the comparison into a counter check. An identifier
of the identification ranges is compared as a text, unless the pairs table
makes a statement about it: some of them hold numbers (a mileage, a counter).

A sweep reads the two ECUs minutes apart: `minutes_apart` says how far, and
a quantity that moves in the meantime can only be `close`. One or two
readings never make a measurement: the class says whether two DIDs carry the
same information, not what that information is.

A second table, `<left>-vs-<right>-by-did.csv`, turns the statements of the
pairs table into checks that grade_dids.py reads with `--checks`: for a
pair said to be the same quantity, the check passed when the class is
`duplicate` on payloads that are not trivial, failed when the readings
differ, and is only noted or not conclusive otherwise. These checks rest on
static readings: grade_dids.py never grades above C on them alone.

The output holds lengths, gaps and classes; payloads are written only with
--show-payloads. It sits next to tables read on a car: the script refuses
to write inside a git work tree. Standard library only.

Usage:

    python3 tools/analysis/compare_ecus.py --readings <pelican_readings.csv> --left DC --right DB \
        [--pairs <pairs-dc-db.csv>] [--status <status table>] [--log P16-29b] --out <dir outside the repository>
    python3 tools/analysis/compare_ecus.py --self-test
"""
import argparse
import collections
import csv
import datetime
import pathlib
import statistics
import subprocess
import tempfile

MASKED = "(masked)"
FIELDS = ["left", "right", "did", "right_did", "left_length", "right_length", "left_readings", "right_readings",
          "minutes_apart", "verdict", "class", "reason", "numeric_gap", "relative_gap", "statement", "note",
          "left_meaning", "right_meaning"]


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def moment(text):
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()


def is_identification(did):
    value = int(did, 16)
    return 0xF010 <= value <= 0xF1FF or 0xF800 <= value <= 0xF8FF


def trivial(payload):
    """One byte, or one byte value repeated (zeros, FF, spaces): two ECUs can agree on it by chance."""
    return len({payload[i:i + 2].upper() for i in range(0, len(payload), 2)}) <= 1


def load(readings, left, right, logs=()):
    """{(ecu, did): [(time, payload), ...]} for complete answers to service 22 of the two ECUs."""
    found = collections.defaultdict(list)
    for row in read(readings):
        ecu = row["ecu"].upper()
        if ecu not in (left, right) or row["service"] != "22" or row["complete"] != "yes":
            continue
        if logs and row["log"] not in logs:
            continue
        found[(ecu, row["id"].upper())].append((moment(row["utc"]), row["payload"]))
    for series in found.values():
        series.sort()
    return found


def compare(did, mine, theirs, pair, tolerance):
    """Verdict, gaps and the pairs of payloads for one DID. `mine` and `theirs` are [(time, payload), ...]."""
    result = {"minutes_apart": "", "numeric_gap": "", "relative_gap": "", "pairs": []}
    if not theirs:
        return "absent", result
    matched = [(when, payload, *min(theirs, key=lambda other: abs(other[0] - when))) for when, payload in mine]
    result["pairs"] = [(payload, other) for _, payload, _, other in matched]
    minutes = statistics.median((when - then) / 60 for when, _, then, _ in matched)
    result["minutes_apart"] = round(minutes, 1)
    if any(MASKED in (payload, other) for payload, other in result["pairs"]):
        return "masked", result
    if any(len(payload) != len(other) for payload, other in result["pairs"]):
        return "other-length", result
    # An identification text is not a number, unless the pairs table says what the identifier holds.
    numeric = len(mine[0][1]) <= 8 and (bool((pair.get("same") or "").strip()) or not is_identification(did))
    if numeric:
        offset = int(pair.get("left_offset") or 0)
        gaps = [int(payload, 16) - offset - int(other, 16) for payload, other in result["pairs"]]
        result["numeric_gap"] = statistics.median(gaps)
        result["relative_gap"] = round(max(abs(gap) / max(abs(int(other, 16)), 1) for gap, (_, other) in zip(gaps, result["pairs"])), 5)
        if pair.get("rate_per_minute"):
            rate = float(pair["rate_per_minute"])
            off = [abs(gap - rate * (when - then) / 60) for gap, (when, _, then, _) in zip(gaps, matched)]
            # One step of slack for the rounding of each reading, and the tolerance on long spans.
            if max(off) <= 1 + tolerance * abs(rate * minutes):
                return "counter", result
    if all(payload == other for payload, other in result["pairs"]) and not pair.get("left_offset"):
        return "equal", result
    if numeric and result["relative_gap"] <= tolerance:
        return "close", result
    return "different", result


def classify(did, verdict, pairs, statement):
    """(class, reason) from the verdict, the payloads compared and the hand-written statement."""
    if verdict == "absent":
        return "own", "the right ECU does not answer this identifier"
    if verdict == "other-length":
        return "own", "same number, another length: other content"
    if statement == "no":
        return "own", "the pairs table says the contents differ"
    if verdict == "masked":
        return "undetermined", "private payload hidden by the index: compare with an unmasked index"
    if verdict == "counter":
        return "duplicate", "counter that gained what the time between the two readings predicts"
    if verdict == "equal":
        if statement == "yes":
            return "duplicate", "equal, and the pairs table says both are the same quantity"
        if all(trivial(payload) for payload, _ in pairs):
            return "undetermined", "equal, but the value is trivial (one byte, or one byte value repeated)"
        return "duplicate", "equal payloads that are not trivial"
    if verdict == "close":
        if statement == "yes":
            return "duplicate", "same quantity for the pairs table, values within the tolerance"
        return "undetermined", "close values, nothing says they are the same quantity"
    if statement == "yes":
        return "undetermined", "said to be the same quantity, the readings do not show it"
    if is_identification(did):
        return "own", "different identification text: the left ECU has its own"
    return "undetermined", "different values, nothing says what either holds"


def run(readings, left, right, out_dir, pairs=None, status=None, logs=(), tolerance=0.02, show_payloads=False):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    left, right = left.upper(), right.upper()
    found = load(readings, left, right, logs)
    by_hand = {row["did"].upper(): row for row in read(pairs)} if pairs else {}
    dids = sorted(did for ecu, did in found if ecu == left)
    unknown = sorted(set(by_hand) - set(dids))
    if unknown:
        raise SystemExit(f"pairs for DIDs that {left} does not answer: {' '.join(unknown)}")
    meanings = {}
    if status:
        meanings = {(row["ecu"].upper(), row["did"].upper()): row.get("repo_meaning", "") for row in read(status)}
    lines, checks = [], []
    for did in dids:
        pair = by_hand.get(did, {})
        statement = (pair.get("same") or "").strip().lower()
        if statement not in ("", "yes", "no"):
            raise SystemExit(f"{did}: `same` must be yes, no or empty")
        other = (pair.get("right_did") or did).upper()
        mine, theirs = found[(left, did)], found.get((right, other), [])
        verdict, result = compare(did, mine, theirs, pair, tolerance)
        group, reason = classify(did, verdict, result["pairs"], statement)
        line = {"left": left, "right": right, "did": did, "right_did": other,
                "left_length": "" if mine[0][1] == MASKED else len(mine[0][1]) // 2,
                "right_length": "" if not theirs or theirs[0][1] == MASKED else len(theirs[0][1]) // 2,
                "left_readings": len(mine), "right_readings": len(theirs), "minutes_apart": result["minutes_apart"],
                "verdict": verdict, "class": group, "reason": reason, "numeric_gap": result["numeric_gap"],
                "relative_gap": result["relative_gap"], "statement": statement, "note": pair.get("note", ""),
                "left_meaning": meanings.get((left, did), ""), "right_meaning": meanings.get((right, other), "")}
        if show_payloads:
            line["left_payloads"] = " ".join(sorted({payload for _, payload in mine}))
            line["right_payloads"] = " ".join(sorted({payload for _, payload in theirs}))
        lines.append(line)
        if statement == "yes":
            name = f"same-as-{right}-{other}"
            where = "+".join(logs) if logs else "all-logs"
            check = {"did": did, "passed": "", "failed": "", "inconclusive": "", "noted": ""}
            if group == "duplicate" and not all(trivial(payload) for payload, _ in result["pairs"]):
                check["passed"] = f"{name}[static]@{where}"
            elif group == "duplicate":
                check["noted"] = f"{name}-trivial@{where}"
            elif verdict == "different":
                check["failed"] = f"{name}[static]@{where}"
            else:
                check["inconclusive"] = f"{name}[static]@{where}"
            checks.append(check)
    fields = FIELDS + (["left_payloads", "right_payloads"] if show_payloads else [])
    with open(out_dir / f"{left.lower()}-vs-{right.lower()}.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(lines)
    with open(out_dir / f"{left.lower()}-vs-{right.lower()}-by-did.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["did", "passed", "failed", "inconclusive", "noted"])
        writer.writeheader()
        writer.writerows(checks)
    return lines


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on made-up readings; every value is fictitious."""
    assert trivial("00") and trivial("FFFF") and trivial("0000") and trivial("202020") and not trivial("0102") and not trivial("0110")
    assert is_identification("F187") and not is_identification("9282")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        rows = ["log,timestamp,utc,source,ecu,service,id,complete,payload"]

        def reading(ecu, did, payload, minute, complete="yes", log="sweep"):
            rows.append(f"{log},0,2000-01-01T10:{minute:02d}:00Z,3,{ecu},22,{did},{complete},{payload}")
        cases = {   # did: left payload, right payload (None = no answer)
            "1001": ("0102", "0102"),              # equal, not trivial: duplicate
            "1002": ("00", "00"),                  # equal but trivial: undetermined
            "1003": ("0F00", "0F10"),              # close: duplicate only with a statement
            "1004": ("0F00", "0F10"),              # close, no statement: undetermined
            "1005": ("0F00", "1F00"),              # different: undetermined
            "1006": ("0F00", None),                # absent: own
            "1007": ("0F00", "0F0000"),            # other length: own
            "1008": ("00012C", "000122"),          # counter: 10 more after 10 minutes
            "1009": ("800003E8", None),            # compared to another number, with an offset
            "100A": ("0000", "0000"),              # trivial, but said to be the same quantity: duplicate
            "100B": ("0000", "0000"),              # said to differ: own
            "F187": ("4142", "4143"),              # its own identification text: own
            "F0D3": ("00012C", "000122"),          # identification range, but said to be a counter: compared as a number
            "F0D0": ("900000", "001000"),          # identification range, said to be the same quantity, and it is not
            "F18C": (MASKED, MASKED),              # masked: undetermined
        }
        for did, (mine, theirs) in cases.items():
            reading("AA", did, mine, 30)
            if theirs is not None:
                reading("BB", did, theirs, 20)
        reading("BB", "2009", "000003E9", 20)
        reading("BB", "1001", "FFFF", 21, complete="no")      # an incomplete answer is ignored
        reading("BB", "1005", "0F00", 22, log="other")        # another log, left out by --log
        (tmp / "readings.csv").write_text("\n".join(rows) + "\n")
        with open(tmp / "pairs.csv", "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["did", "right_did", "same", "left_offset", "rate_per_minute", "note"])
            writer.writerows([["1003", "", "yes", "", "", "made-up voltage"], ["1008", "", "yes", "", "1", "made-up minutes"],
                              ["1009", "2009", "yes", str(0x80000000), "", "made-up distance"], ["100A", "", "yes", "", "", ""],
                              ["100B", "", "no", "", "", ""], ["F0D3", "", "yes", "", "1", "made-up minutes"],
                              ["F0D0", "", "yes", "", "", "made-up distance"]])
        with open(tmp / "status.csv", "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["ecu", "did", "repo_meaning"])
            writer.writerows([["AA", "1001", "Made-up left"], ["BB", "1001", "Made-up right"]])
        lines = run(tmp / "readings.csv", "aa", "bb", tmp / "out", tmp / "pairs.csv", tmp / "status.csv", logs=["sweep"])
        got = {line["did"]: (line["verdict"], line["class"]) for line in lines}
        assert got == {"1001": ("equal", "duplicate"), "1002": ("equal", "undetermined"), "1003": ("close", "duplicate"),
                       "1004": ("close", "undetermined"), "1005": ("different", "undetermined"), "1006": ("absent", "own"),
                       "1007": ("other-length", "own"), "1008": ("counter", "duplicate"), "1009": ("close", "duplicate"),
                       "100A": ("equal", "duplicate"), "100B": ("equal", "own"), "F187": ("different", "own"),
                       "F0D3": ("counter", "duplicate"), "F0D0": ("different", "undetermined"), "F18C": ("masked", "undetermined")}, got
        by = {line["did"]: line for line in lines}
        assert by["1008"]["numeric_gap"] == 10 and by["1008"]["minutes_apart"] == 10.0 and by["1009"]["right_did"] == "2009"
        assert by["1009"]["numeric_gap"] == -1 and by["1001"]["left_meaning"] == "Made-up left" and by["1001"]["right_meaning"] == "Made-up right"
        assert by["1007"]["left_length"] == 2 and by["1007"]["right_length"] == 3 and by["F18C"]["left_length"] == ""
        assert by["F0D0"]["reason"].startswith("said to be the same quantity") and by["F187"]["reason"].startswith("different identification")
        text = (tmp / "out" / "aa-vs-bb.csv").read_text()
        assert "0F10" not in text and "left_payloads" not in text
        checks = {row["did"]: row for row in read(tmp / "out" / "aa-vs-bb-by-did.csv")}
        assert sorted(checks) == ["1003", "1008", "1009", "100A", "F0D0", "F0D3"], sorted(checks)
        assert checks["1008"]["passed"] == "same-as-BB-1008[static]@sweep" and checks["1009"]["passed"] == "same-as-BB-2009[static]@sweep"
        assert checks["100A"]["noted"] == "same-as-BB-100A-trivial@sweep" and checks["100A"]["passed"] == ""
        assert checks["F0D0"]["failed"] == "same-as-BB-F0D0[static]@sweep" and checks["F0D3"]["passed"].startswith("same-as-BB-F0D3")
        lines = run(tmp / "readings.csv", "AA", "BB", tmp / "out", tmp / "pairs.csv", show_payloads=True)
        # Without --log the nearest reading of 1005 is the one of the other log, which is equal.
        assert {line["did"]: line["verdict"] for line in lines}["1005"] == "equal" and "0F10" in (tmp / "out" / "aa-vs-bb.csv").read_text()
        try:
            run(tmp / "readings.csv", "BB", "AA", tmp / "out", tmp / "pairs.csv")
        except SystemExit as refusal:
            assert "1009" in str(refusal), refusal      # BB does not answer 1009: its pair cannot apply
        else:
            raise AssertionError("a pair for a DID the left ECU does not answer must be refused")
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--readings", help="pelican_readings.csv written by pelican_dids.py")
    parser.add_argument("--left", help="ECU to classify, for example DC")
    parser.add_argument("--right", help="ECU it is compared to, for example DB")
    parser.add_argument("--pairs", help="statements written by hand: did, right_did, same, left_offset, rate_per_minute, note")
    parser.add_argument("--status", help="status table, to copy the meanings next to each DID")
    parser.add_argument("--log", nargs="*", default=[], help="keep only these logs of the index")
    parser.add_argument("--tolerance", type=float, default=0.02, help="largest relative gap for `close` (default 0.02)")
    parser.add_argument("--show-payloads", action="store_true", help="write the payloads compared in the output")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up readings")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.readings and args.left and args.right and args.out):
        parser.error("--readings, --left, --right and --out are required")
    lines = run(args.readings, args.left, args.right, args.out, args.pairs, args.status, args.log, args.tolerance, args.show_payloads)
    classes = collections.Counter(line["class"] for line in lines)
    verdicts = collections.Counter(line["verdict"] for line in lines)
    print(f"{len(lines)} identifiers of {args.left.upper()} against {args.right.upper()}: "
          + ", ".join(f"{name} {count}" for name, count in sorted(classes.items())) + "; verdicts "
          + ", ".join(f"{name} {count}" for name, count in sorted(verdicts.items())))


if __name__ == "__main__":
    main()
