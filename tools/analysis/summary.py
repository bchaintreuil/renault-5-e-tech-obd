#!/usr/bin/env python3
"""Count what a cross analysis established, measured and known by a source apart.

The status table (`init_status.py`, then `update_status.py` at each step) has
one line per DID with a grade A to D, or no grade and a nature. A published
status such as "identified" covers both a DID that was measured and a DID
that an open source names and nobody saw move. This script counts them apart,
from the table alone, so that no figure of a report is typed by hand:

    measured      grade A or B: a reading that follows what the test did
    source only   grade C: named by an open source or a standard, or by a
                  convention of the ECU itself; never confirmed by a reading
    hypothesis    grade D: plausible, or seen once
    nature only   no grade: nothing is claimed, the nature says what was seen
                  (constant, varies without an explanation, never read live,
                  cut answer, identification)

Two tables are written:

    --counts      one line per ECU and a total: the four groups above, the
                  grades, how many of the measured DIDs come from a live
                  recording and how many from a timed poll only, what the
                  "source only" DIDs are (quantities and states, tables and
                  support masks, identification), the natures, the coverage
    --crosstab    one line per ECU and published status: the same groups, to
                  see what each published status rests on

`--match LABEL=REGEX` adds to the counts one line per ECU for the DIDs whose
claim matches the expression: a family such as the cells of a pack weighs as
many DIDs as cells and should be told apart from the rest.

The script stops on a grade it does not know, on a DID named twice and on a
DID with neither grade nor nature: such a line would vanish from the counts.

Usage:

    python3 tools/analysis/summary.py --table <status table> \
        --counts <counts.csv> --crosstab <crosstab.csv> [--match LABEL=REGEX ...]
    python3 tools/analysis/summary.py --self-test

The table holds values read on a car: the script refuses to write inside a
git work tree. Its output holds counts only. Standard library only.
"""
import argparse
import csv
import pathlib
import re
import subprocess
import tempfile

GRADES = ("A", "B", "C", "D")
GROUPS = {"A": "measured", "B": "measured", "C": "source_only", "D": "hypothesis", "": "nature_only"}
NATURES = ("constant", "varies-unexplained", "never-live", "truncated", "identification", "table")
STATUSES = ("identified", "probable", "unknown")
COUNT_COLUMNS = (["ecu", "dids", "measured", "source_only", "hypothesis", "nature_only"] + list(GRADES)
                 + ["measured_live", "measured_poll_only", "source_only_quantities", "source_only_tables",
                    "source_only_identification", "source_only_read_live"]
                 + ["none_" + name.replace("-", "_") for name in NATURES]
                 + ["read_live", "read_live_in_part", "never_read_live"])
CROSS_COLUMNS = ["ecu", "published_status", "dids", "measured", "source_only", "hypothesis", "nature_only"]


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def check(table):
    """Raise ValueError when a line could be counted wrongly or not at all."""
    seen = set()
    for row in table:
        key = (row["ecu"], row["did"].upper())
        if key in seen:
            raise ValueError(f"named twice: {key[0]} {key[1]}")
        seen.add(key)
        if row["grade"] not in GROUPS:
            raise ValueError(f"unknown grade {row['grade']!r}: {key[0]} {key[1]}")
        if not row["grade"] and row["nature"] not in NATURES:
            raise ValueError(f"neither grade nor known nature: {key[0]} {key[1]}")
        if row["repo_status"] not in STATUSES:
            raise ValueError(f"unknown published status {row['repo_status']!r}: {key[0]} {key[1]}")


def is_live(row):
    return int(row["live_recordings"] or 0) > 0


def count(rows, label):
    line = dict.fromkeys(COUNT_COLUMNS, 0)
    line["ecu"], line["dids"] = label, len(rows)
    for row in rows:
        grade, nature, live = row["grade"], row["nature"], is_live(row)
        group = GROUPS[grade]
        line[group] += 1
        if grade:
            line[grade] += 1
        else:
            line["none_" + nature.replace("-", "_")] += 1
        if group == "measured":
            line["measured_live" if live else "measured_poll_only"] += 1
        if group == "source_only":
            kind = {"table": "tables", "identification": "identification"}.get(nature, "quantities")
            line["source_only_" + kind] += 1
            line["source_only_read_live"] += live
        line["read_live"] += live
        line["never_read_live"] += not live
        line["read_live_in_part"] += row["live_partial"] == "yes"
    return line


def ecus_of(table):
    return list(dict.fromkeys(row["ecu"] for row in table))


def counts(table, matches=()):
    lines = [count([row for row in table if row["ecu"] == ecu], ecu) for ecu in ecus_of(table)]
    lines.append(count(table, "total"))
    for label, pattern in matches:
        found = [row for row in table if re.search(pattern, row["claim"])]
        for ecu in ecus_of(found):
            lines.append(count([row for row in found if row["ecu"] == ecu], f"{ecu}: {label}"))
    return lines


def crosstab(table):
    lines = []
    for ecu in ecus_of(table) + ["total"]:
        for status in STATUSES:
            rows = [row for row in table if row["repo_status"] == status and ecu in (row["ecu"], "total")]
            line = dict.fromkeys(CROSS_COLUMNS, 0)
            line.update(ecu=ecu, published_status=status, dids=len(rows))
            for row in rows:
                line[GROUPS[row["grade"]]] += 1
            lines.append(line)
    return lines


def inside_git(path):
    folder = pathlib.Path(path).resolve().parent
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    return done.returncode == 0 and done.stdout.strip() == b"true"


def write(path, columns, lines):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(lines)


def self_test():
    """Run on a made-up table; every value is fictitious."""
    names = ["ecu", "did", "repo_status", "live_recordings", "live_partial", "grade", "nature", "claim"]
    table = [dict(zip(names, values)) for values in (
        ("X1", "1111", "identified", "3", "", "A", "", "Cell voltage no. 1"),
        ("X1", "1112", "identified", "0", "", "A", "", "Cell voltage no. 2"),
        ("X1", "1113", "probable", "2", "yes", "B", "", "State"),
        ("X1", "1114", "identified", "0", "", "C", "never-live", "Speed"),
        ("X1", "1115", "identified", "1", "", "C", "identification", "Part number"),
        ("X2", "1111", "probable", "0", "", "C", "table", "Support mask"),
        ("X2", "1112", "probable", "0", "", "D", "never-live", "Temperature?"),
        ("X2", "1113", "unknown", "0", "", "", "truncated", ""),
        ("X2", "1114", "unknown", "4", "", "", "varies-unexplained", ""))]
    check(table)
    lines = {line["ecu"]: line for line in counts(table, [("cells", "^Cell voltage")])}
    assert list(lines) == ["X1", "X2", "total", "X1: cells"]
    first, second, total = lines["X1"], lines["X2"], lines["total"]
    assert (first["measured"], first["source_only"], first["hypothesis"], first["nature_only"]) == (3, 2, 0, 0)
    assert (first["measured_live"], first["measured_poll_only"], first["read_live_in_part"]) == (2, 1, 1)
    assert (first["source_only_quantities"], first["source_only_identification"]) == (1, 1)
    assert (second["source_only_tables"], second["none_truncated"], second["none_varies_unexplained"]) == (1, 1, 1)
    assert total["dids"] == 9 == sum(total[name] for name in ("measured", "source_only", "hypothesis", "nature_only"))
    assert total["read_live"] + total["never_read_live"] == 9 and lines["X1: cells"]["A"] == 2
    cross = {(line["ecu"], line["published_status"]): line for line in crosstab(table)}
    assert (cross["total", "identified"]["measured"], cross["total", "identified"]["source_only"]) == (2, 2)
    assert sum(cross["total", status]["dids"] for status in STATUSES) == 9
    for column, value in (("grade", "E"), ("nature", ""), ("did", "1113"), ("repo_status", "sure")):
        wrong = [dict(row) for row in table]
        wrong[8][column] = value
        try:
            check(wrong)
        except ValueError:
            continue
        raise AssertionError(f"accepted: {column} = {value!r}")
    with tempfile.TemporaryDirectory() as tmp:
        path = pathlib.Path(tmp) / "new" / "counts.csv"
        write(path, COUNT_COLUMNS, counts(table))
        assert read(path)[2]["dids"] == "9"
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--table", help="status table, one line per DID")
    parser.add_argument("--counts", help="output: counts per ECU")
    parser.add_argument("--crosstab", help="output: published status against evidence")
    parser.add_argument("--match", nargs="+", default=[], metavar="LABEL=REGEX", help="count a family of claims apart")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.table and args.counts and args.crosstab):
        parser.error("--table, --counts and --crosstab are required")
    matches = [tuple(item.split("=", 1)) for item in args.match]
    if any(len(item) != 2 for item in matches):
        parser.error("--match expects LABEL=REGEX")
    for path in (args.counts, args.crosstab):
        if inside_git(path):
            parser.error(f"refusing to write inside a git work tree: {path}")
    table = read(args.table)
    check(table)
    lines = counts(table, matches)
    write(args.counts, COUNT_COLUMNS, lines)
    write(args.crosstab, CROSS_COLUMNS, crosstab(table))
    for line in lines:
        print(f"{line['ecu']}: {line['dids']} DIDs, {line['measured']} measured, {line['source_only']} source only, "
              f"{line['hypothesis']} hypotheses, {line['nature_only']} with a nature only")


if __name__ == "__main__":
    main()
