#!/usr/bin/env python3
"""Apply a file of updates to the per-DID status table of a cross analysis.

The status table is written once by `init_status.py`; after that, each step
of the analysis changes a few columns of a few lines. This script does it
the same way every time, so that a step can be redone and checked:

    updates.csv   columns `ecu`, `did`, then any column of the table.
                  An empty cell leaves the table as it is. The text `(clear)`
                  empties the cell.

Rules it enforces:

- every line of the updates names a DID of the table, once;
- every column of the updates exists in the table; `ecu`, `did` and the
  columns copied from the repository or from the indexes cannot be changed
  (`--allow` lifts the lock for the columns you name);
- columns given to `--append` receive the new text after the old one,
  separated by ` | `, unless the old text already holds it;
- `--set column=text` gives the same text to every line of the updates;
- the table is written to a temporary file and renamed, after a copy of the
  previous state was saved next to it (`<table>.before-<label>`); a step that
  is run again keeps the copy made by its first run.

Usage:

    python3 tools/analysis/update_status.py --table <status table> \
        --updates <updates.csv> --label <step, e.g. 4a> [--append comment] \
        [--set lot=4a updated=2026-01-31] [--dry-run]
    python3 tools/analysis/update_status.py --self-test

The table holds values read on a car: the script refuses to work inside a
git work tree. Standard library only.
"""
import argparse
import csv
import os
import pathlib
import shutil
import subprocess
import tempfile

LOCKED = ["ecu", "did", "length_bytes", "declared_bytes", "repo_status", "repo_confidence", "repo_meaning",
          "repo_decoding", "live_recordings", "live_readings", "live_partial", "static_readings", "static_distinct",
          "static_truncated"]
CLEAR = "(clear)"


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def apply(table, columns, updates, update_columns, append=(), allow=()):
    """Change `table` in place; return (lines changed, cells changed). Raise ValueError on any refusal."""
    if "ecu" not in update_columns or "did" not in update_columns:
        raise ValueError("the updates need the columns ecu and did")
    changed_columns = [name for name in update_columns if name not in ("ecu", "did")]
    unknown = [name for name in changed_columns if name not in columns]
    if unknown:
        raise ValueError(f"columns missing from the table: {', '.join(unknown)}")
    locked = [name for name in changed_columns if name in LOCKED and name not in allow]
    if locked:
        raise ValueError(f"columns that an update may not change: {', '.join(locked)}")
    index = {(row["ecu"].upper(), row["did"].upper()): row for row in table}
    if len(index) != len(table):
        raise ValueError("the table names a DID twice")
    seen, lines, cells = set(), 0, 0
    for update in updates:
        key = (update["ecu"].upper(), update["did"].upper())
        if key not in index:
            raise ValueError(f"not in the table: {key[0]} {key[1]}")
        if key in seen:
            raise ValueError(f"named twice in the updates: {key[0]} {key[1]}")
        seen.add(key)
    for update in updates:
        row, touched = index[(update["ecu"].upper(), update["did"].upper())], False
        for name in changed_columns:
            new, old = (update.get(name) or "").strip(), row.get(name) or ""
            if not new:
                continue
            if new == CLEAR:
                new = ""
            elif name in append and old:
                new = old if new in old.split(" | ") else f"{old} | {new}"
            if new != old:
                row[name], touched, cells = new, True, cells + 1
        lines += touched
    return lines, cells


def inside_git(path):
    folder = pathlib.Path(path).resolve().parent
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    return done.returncode == 0 and done.stdout.strip() == b"true"


def write(path, columns, table, label):
    path = pathlib.Path(path)
    before = path.with_name(f"{path.name}.before-{label}")
    if not before.exists():   # a step that is run again keeps the state from before its first run
        shutil.copyfile(path, before)
    handle, temporary = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    with os.fdopen(handle, "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=columns)
        writer.writeheader()
        writer.writerows(table)
    os.replace(temporary, path)


def self_test():
    """Run on a made-up table; every value is fictitious."""
    columns = ["ecu", "did", "length_bytes", "grade", "nature", "comment"]
    table = [{"ecu": "DB", "did": "1111", "length_bytes": "2", "grade": "", "nature": "never-live", "comment": "first"},
             {"ecu": "DB", "did": "2222", "length_bytes": "4", "grade": "", "nature": "", "comment": ""}]
    updates = [{"ecu": "db", "did": "1111", "grade": "C", "nature": CLEAR, "comment": "second"},
               {"ecu": "DB", "did": "2222", "grade": "", "nature": "", "comment": "note"}]
    assert apply(table, columns, updates, ["ecu", "did", "grade", "nature", "comment"], append=["comment"]) == (2, 4)
    assert table[0] == {"ecu": "DB", "did": "1111", "length_bytes": "2", "grade": "C", "nature": "",
                        "comment": "first | second"} and table[1]["comment"] == "note"
    assert apply(table, columns, updates, ["ecu", "did", "grade", "nature", "comment"], append=["comment"]) == (0, 0)
    for bad_updates, bad_columns in (([{"ecu": "DB", "did": "3333"}], ["ecu", "did", "grade"]),
                                     ([{"ecu": "DB", "did": "1111"}] * 2, ["ecu", "did", "grade"]),
                                     (updates, ["ecu", "did", "length_bytes"]), (updates, ["ecu", "did", "missing"]),
                                     (updates, ["did", "grade"])):
        try:
            apply(table, columns, bad_updates, bad_columns)
        except ValueError:
            continue
        raise AssertionError((bad_updates, bad_columns))
    assert apply(table, columns, [{"ecu": "DB", "did": "2222", "length_bytes": "5"}], ["ecu", "did", "length_bytes"],
                 allow=["length_bytes"]) == (1, 1)
    with tempfile.TemporaryDirectory() as tmp:
        path = pathlib.Path(tmp) / "status.csv"
        with open(path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns)
            writer.writeheader()
            writer.writerows(table)
        write(path, columns, table[:1], "test")
        assert len(read(path)[1]) == 1 and len(read(path.with_name("status.csv.before-test"))[1]) == 2
        write(path, columns, [], "test")
        assert len(read(path)[1]) == 0 and len(read(path.with_name("status.csv.before-test"))[1]) == 2
        assert sorted(p.name for p in pathlib.Path(tmp).iterdir()) == ["status.csv", "status.csv.before-test"]
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--table", help="status table to change, outside the repository")
    parser.add_argument("--updates", help="CSV of updates: ecu, did, then columns of the table")
    parser.add_argument("--label", help="name of the step, used for the copy of the previous state")
    parser.add_argument("--append", nargs="*", default=[], metavar="COLUMN", help="columns that keep their old text")
    parser.add_argument("--allow", nargs="*", default=[], metavar="COLUMN", help="locked columns this run may change")
    parser.add_argument("--set", nargs="*", default=[], metavar="COLUMN=TEXT", help="same text for every updated line")
    parser.add_argument("--dry-run", action="store_true", help="count the changes, write nothing")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.table and args.updates and args.label):
        parser.error("--table, --updates and --label are required")
    if inside_git(args.table):
        raise SystemExit(f"{args.table} is inside a git work tree: keep the status table outside the repository")
    columns, table = read(args.table)
    update_columns, updates = read(args.updates)
    for item in args.set:
        name, _, text = item.partition("=")
        if not text or name in update_columns:
            parser.error(f"--set {item}: give column=text for a column the updates do not already hold")
        update_columns.append(name)
        for update in updates:
            update[name] = text
    try:
        lines, cells = apply(table, columns, updates, update_columns, append=args.append, allow=args.allow)
    except ValueError as error:
        raise SystemExit(f"refused: {error}")
    if not args.dry_run and cells:
        write(args.table, columns, table, args.label)
    print(f"{len(updates)} updates, {lines} lines changed, {cells} cells changed" + (" (dry run)" if args.dry_run else ""))


if __name__ == "__main__":
    main()
