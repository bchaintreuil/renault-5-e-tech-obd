#!/usr/bin/env python3
"""Start the per-DID status table of a cross analysis.

The table has one line per DID of `data/pids-29bit.csv`. It copies the
published status, adds what the private indexes say about how each DID was
observed, and leaves empty the columns that the analysis fills in:

    from the repository   length_bytes, repo_status, repo_confidence,
                          repo_meaning, repo_decoding
    from coverage.csv     live_recordings, live_readings, live_partial
                          (the sensor formula reads fewer bytes than the
                          response holds)
    from pelican_dids.csv declared_bytes, static_readings, static_distinct,
                          static_truncated (one static sweep, named by
                          --static-log)
    from --keys           abrp_key (optional: ecu, did, abrp_key)
    left empty            grade, nature, claim, measure_evidence,
                          source_evidence, cross_check, states_seen, lot,
                          updated, comment

`nature` is pre-filled only with what the indexes establish: `truncated`
for a response cut in the static sweep, `never-live` for a DID that no
recording read.

Usage:

    python3 tools/analysis/init_status.py \
        --pids data/pids-29bit.csv \
        --coverage <index>/coverage.csv --pelican <index>/pelican_dids.csv \
        --static-log <label of the sweep> --out <file outside the repository> \
        [--lang fr]

    python3 tools/analysis/init_status.py --self-test

The output is the working record of an analysis: the script refuses to
replace an existing file, and refuses to write inside a git work tree
because the table is meant to receive values read on a car.
Standard library only.
"""
import argparse
import csv
import pathlib
import subprocess
import sys
import tempfile

FIELDS = [
    "ecu", "did", "length_bytes", "declared_bytes",
    "repo_status", "repo_confidence", "repo_meaning", "repo_decoding",
    "live_recordings", "live_readings", "live_partial",
    "static_readings", "static_distinct", "static_truncated",
    "abrp_key", "grade", "nature", "claim",
    "measure_evidence", "source_evidence", "cross_check", "states_seen",
    "lot", "updated", "comment",
]


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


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


def build(pids, coverage, pelican, static_log, keys, lang):
    live = {}
    for row in coverage:
        if row.get("bus") != "29-bit" or row.get("service") != "22":
            continue
        live[(row["target"], row["id"])] = row
    static = {}
    for row in pelican:
        if row.get("log") != static_log or row.get("service") != "22":
            continue
        static[(row["ecu"], row["id"])] = row
    key_of = {(row["ecu"], row["did"]): row["abrp_key"] for row in keys}
    out = []
    for pid in pids:
        ident = (pid["ecu"], pid["did"])
        cover = live.get(ident, {})
        sweep = static.get(ident, {})
        recordings = int(cover.get("recordings") or 0)
        length = pid.get("length_bytes", "")
        last = cover.get("last_byte_read", "")
        partial = bool(recordings and length and last and int(last) < int(length))
        truncated = bool(sweep.get("truncated"))
        if truncated:
            nature = "truncated"
        elif not recordings:
            nature = "never-live"
        else:
            nature = ""
        out.append({
            "ecu": pid["ecu"],
            "did": pid["did"],
            "length_bytes": length,
            "declared_bytes": sweep.get("declared_bytes", ""),
            "repo_status": pid.get("status", ""),
            "repo_confidence": pid.get("confidence", ""),
            "repo_meaning": pid.get("meaning_" + lang, ""),
            "repo_decoding": pid.get("decoding_" + lang, ""),
            "live_recordings": recordings,
            "live_readings": int(cover.get("readings") or 0),
            "live_partial": "yes" if partial else "",
            "static_readings": sweep.get("readings", ""),
            "static_distinct": sweep.get("distinct_payloads", ""),
            "static_truncated": "yes" if truncated else "",
            "abrp_key": key_of.get(ident, ""),
            "nature": nature,
        })
    return out


def write(path, rows, allow_git=False):
    path = pathlib.Path(path)
    if path.exists():
        sys.exit("Refusing to replace an existing status table: %s" % path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if inside_git(path.parent) and not allow_git:
        sys.exit("Refusing to write a private table inside a git work tree: %s" % path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, restval="", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def self_test():
    """Run on made-up tables; every value is fictitious."""
    pids = [
        {"ecu": "DA", "did": "1111", "length_bytes": "2", "status": "identified",
         "confidence": "5", "meaning_en": "one", "meaning_fr": "un",
         "decoding_en": "raw", "decoding_fr": "brut"},
        {"ecu": "DA", "did": "2222", "length_bytes": "6", "status": "unknown",
         "confidence": "", "meaning_en": "", "meaning_fr": "",
         "decoding_en": "", "decoding_fr": ""},
        {"ecu": "DB", "did": "3333", "length_bytes": "3", "status": "unknown",
         "confidence": "", "meaning_en": "", "meaning_fr": "",
         "decoding_en": "", "decoding_fr": ""},
    ]
    coverage = [
        {"bus": "29-bit", "target": "DA", "service": "22", "id": "1111",
         "length_bytes": "2", "last_byte_read": "2", "recordings": "3", "readings": "40"},
        {"bus": "29-bit", "target": "DA", "service": "22", "id": "2222",
         "length_bytes": "6", "last_byte_read": "4", "recordings": "1", "readings": "7"},
        {"bus": "29-bit", "target": "DA", "service": "01", "id": "0D",
         "length_bytes": "", "last_byte_read": "1", "recordings": "1", "readings": "9"},
    ]
    pelican = [
        {"log": "S", "ecu": "DA", "service": "22", "id": "1111", "readings": "2",
         "declared_bytes": "2", "distinct_payloads": "1", "truncated": ""},
        {"log": "S", "ecu": "DB", "service": "22", "id": "3333", "readings": "1",
         "declared_bytes": "300", "distinct_payloads": "1", "truncated": "yes"},
        {"log": "other", "ecu": "DA", "service": "22", "id": "2222", "readings": "5",
         "declared_bytes": "6", "distinct_payloads": "2", "truncated": ""},
    ]
    keys = [{"ecu": "DA", "did": "1111", "abrp_key": "speed"}]
    rows = build(pids, coverage, pelican, "S", keys, "fr")
    one, two, three = rows
    assert one["repo_meaning"] == "un" and one["abrp_key"] == "speed", one
    assert one["live_recordings"] == 3 and one["live_partial"] == "" and one["nature"] == "", one
    assert two["live_partial"] == "yes" and two["static_readings"] == "", two
    assert three["nature"] == "truncated" and three["declared_bytes"] == "300", three
    assert three["live_recordings"] == 0 and three["static_truncated"] == "yes", three
    with tempfile.TemporaryDirectory() as tmp:
        target = pathlib.Path(tmp) / "status.csv"
        write(target, rows)
        back = read_csv(target)
        assert [r["did"] for r in back] == ["1111", "2222", "3333"], back
        assert list(back[0].keys()) == FIELDS and back[0]["grade"] == "", back[0]
        try:
            write(target, rows)
        except SystemExit as stop:
            assert "Refusing to replace" in str(stop), stop
        else:
            raise AssertionError("an existing table was replaced")
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--pids", help="data/pids-29bit.csv")
    parser.add_argument("--coverage", help="coverage.csv written by inventory_recordings.py")
    parser.add_argument("--pelican", help="pelican_dids.csv written by pelican_dids.py")
    parser.add_argument("--static-log", help="label of the static sweep in pelican_dids.csv")
    parser.add_argument("--keys", help="optional CSV: ecu, did, abrp_key")
    parser.add_argument("--lang", choices=("en", "fr"), default="en",
                        help="language of the copied meaning and decoding")
    parser.add_argument("--out", help="status table to create, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.pids and args.coverage and args.pelican and args.static_log and args.out):
        parser.error("--pids, --coverage, --pelican, --static-log and --out are required")
    keys = read_csv(args.keys) if args.keys else []
    rows = build(read_csv(args.pids), read_csv(args.coverage), read_csv(args.pelican),
                 args.static_log, keys, args.lang)
    write(args.out, rows)
    print("%d DIDs: %d read live, %d of them partly, %d truncated in the static sweep" % (
        len(rows),
        sum(1 for r in rows if r["live_recordings"]),
        sum(1 for r in rows if r["live_partial"]),
        sum(1 for r in rows if r["static_truncated"]),
    ))


if __name__ == "__main__":
    main()
