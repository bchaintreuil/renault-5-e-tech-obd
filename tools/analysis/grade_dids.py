#!/usr/bin/env python3
"""Give each DID of one ECU a confidence grade or a nature, from what was collected about it.

Nothing is measured here. The script only applies one fixed set of rules to
the tables written by the other scripts of this folder, so that two DIDs
with the same evidence always get the same grade:

    --status    status table (init_status.py): the claim made by the repository
    --profile   profile-<ecu>.csv (did_profile.py): how the DID was read, whether it moved
    --sources   sources-<ecus>.csv (open_sources.py): one line per DID and open source
    --checks    one or more *-by-did.csv (bms_checks.py, support_masks.py, compare_ecus.py): the checks that
                involve each DID; `[balance]` and `[behaviour]` checks come from live series, `[static]`
                checks from the readings of a sweep
    --coverage  coverage.csv (inventory_recordings.py), optional: the recordings that read each DID
    --claims    optional table written by hand: did, claim, comment, grade, nature, reason
    --leads     optional: start of the names of the sources written for another ECU family
    --fit       optional fit-<ecu>-claims.csv (source_fit.py): what trying each source on the readings gave
    --shared    optional sources-<ecus>-shared.csv (open_sources.py --shared): names a DID carries on all ECUs

Grades, internal to the analysis (the published statuses are derived later):

    A   measured and backed: a check passed, and either an open source of the same
        ECU family says the same for a response of the same length, or the check
        is a balance between readings that do not depend on each other
    B   measured only: behaviour checks passed, without open source
    C   open source only: never read live, read live without ever moving, or seen
        moving without a check that settles what it is; also a static check that
        passed (a support mask that announces exactly the DIDs answered, two ECUs
        that agree in a sweep): one or two readings are not a measurement
    D   hypothesis: a claim of the repository with neither open source nor passing
        check, or an open source written for a response of another length
    (none)  no claim at all: the DID only gets a nature

A DID is "read live" when it has a timestamped series: a timed poll or a live
recording. Two readings a few seconds apart in a sweep are not a series.

An open source counts only when it was written for the same ECU family. For
an ECU that reuses the DID numbers of another model with other contents,
name those sources with `--leads`: their names become leads, worth grade D
at most, except on the identifiers whose name comes from a standard or a
manufacturer convention (identification, Mode 01 mirrors, Mode 09
information), where the name holds whatever the model. A lead written for
a response of another length is not even a lead: when nothing else names
the DID, it gets no claim, only a nature and a comment. With `--fit`, a
source whose claim was judged `incompatible` with the readings is set
aside for that DID and no longer counts at all. With `--shared`, a DID of
those ranges that no source names for this ECU takes the name the sources
give to the same number on other ECUs: always in the ISO 14229 range
(`F180` to `F19F`), elsewhere only when at least three definitions carry
that name with the length this ECU answers.
A failed check caps the grade at B and is reported: it must be written up as
a contradiction. A grade given by hand in the claims table wins and carries
its reason in the `rule` column. Given as `none`, it withdraws the claim
that the readings contradicted: the DID keeps only a nature, and the claim
stays written, marked `withdrawn`, next to the reason.

Natures: `identification` (part numbers, versions, names), `table` (a list
of items or a support mask), `truncated`, `never-live`, `constant` (read live,
never moved), `varies-unexplained` (moves, no claim).

Output: `confrontation-<ecu>.csv` (everything, one line per DID) and
`grades-<ecu>.csv` (the columns to merge into the status table with
update_status.py). Both hold names and counts, no value read on a car, but
they sit next to tables that do: the script refuses to write inside a git
work tree. Standard library only.

Usage:

    python3 tools/analysis/grade_dids.py --ecu DB --status <statut-pids.csv> --profile <profile-db.csv> \
        --sources <sources-db-dc.csv> --checks <bms-checks-by-did.csv> [--coverage <coverage.csv>] \
        [--claims <claims-db.csv>] [--leads canze-zoe-ph2 obdb-zoe ...] [--fit <fit-db-claims.csv>] \
        [--shared <sources-db-dc-shared.csv>] \
        --lot 4b --date 2026-12-21 --out <dir outside the repository>
    python3 tools/analysis/grade_dids.py --self-test
"""
import argparse
import collections
import csv
import pathlib
import re
import subprocess
import tempfile

TABLE_WORDS = ("table", "masque", "supported in range", "history", "matrix", "buffer")
FIELDS = ["ecu", "did", "length_bytes", "repo_status", "repo_confidence", "sources", "lead_sources", "rejected_sources",
          "source_fits", "layouts", "kind",
          "timed", "timed_distinct", "live_recordings", "live_max_distinct", "read_live", "moved",
          "checks_passed", "checks_failed", "checks_inconclusive", "checks_noted",
          "grade", "nature", "rule", "claim", "measure_evidence", "cross_check", "states_seen", "comment"]
UPDATE_FIELDS = ["ecu", "did", "grade", "nature", "claim", "measure_evidence", "cross_check", "states_seen", "lot", "updated", "comment"]


def number(text):
    try:
        return int(text)
    except (TypeError, ValueError):
        return 0


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def is_identification(did):
    value = int(did, 16)
    return 0xF010 <= value <= 0xF1FF or 0xF800 <= value <= 0xF8FF


def is_standard(did):
    """True when the name of the DID comes from a standard or a manufacturer convention, whatever the model."""
    return is_identification(did) or 0xF400 <= int(did, 16) <= 0xF4FF


def shared_name(rows, ecu, did):
    """The name other ECUs give to `did`, when it may stand for this ECU: (name, definitions) or None."""
    iso = 0xF180 <= int(did, 16) <= 0xF19F
    for row in rows:    # sorted by open_sources.py: most definitions first
        same_length = ecu in row["same_length_on"].split()
        if row["did"].upper() == did and (iso or (same_length and number(row["definitions"]) >= 3)):
            return row["name"], number(row["definitions"])
    return None


def tally(items):
    """'a@x a@y b@x' -> 'a (2 data sets), b'."""
    names = collections.Counter(item.split("@")[0] for item in items.split())
    return ", ".join(f"{name} ({count} data sets)" if count > 1 else name for name, count in names.items())


def decide(row):
    """(grade, rule) from the evidence gathered in `row`."""
    passed = row["balance_passed"] + row["behaviour_passed"]
    if not row["has_claim"]:
        return "", "no claim: nature only"
    if row["checks_failed"]:
        return ("B" if passed else "C" if row["source_fits"] == "yes" else "D"), "a check failed: write it up as a contradiction"
    if passed and row["read_live"] == "yes":
        if row["source_fits"] == "yes":
            return "A", "check passed and an open source says the same"
        if row["balance_passed"]:
            return "A", "balance passed, no open source of the same length"
        return "B", "behaviour only, no open source"
    if row["static_passed"] and (row["source_fits"] == "yes" or not row["sources"]):
        return "C", "static check passed on the readings of a sweep: not a measurement"
    if row["sources"]:
        if row["source_fits"] != "yes" and not row["identification"]:
            return "D", "the open sources describe a response of another length"
        if row["read_live"] != "yes":
            return "C", "open source only: never read live"
        if row["moved"] != "yes":
            return "C", "open source only: read live, never moved"
        return "C", "open source only: seen moving, no check settles it"
    if row["lead_sources"] and row["repo_status"] == "unknown":
        return "D", "named only by sources written for another ECU family: a lead"
    return "D", "claim of the repository without open source or passing check"


def nature_of(row, grade):
    if row["has_claim"] and row["identification"]:
        return "identification"
    if row["has_claim"] and row["table"]:
        return "table"
    if row["truncated"]:
        return "truncated"
    if row["read_live"] != "yes":
        return "never-live"
    if row["moved"] != "yes":
        return "constant"
    return "" if grade else "varies-unexplained"


def run(ecu, status, profile, sources, checks, out_dir, coverage=None, claims=None, lot="", date="", leads=(), fit=None,
        shared=None):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecu = ecu.upper()
    profiles = {row["did"].upper(): row for row in read(profile) if row["ecu"].upper() == ecu}
    by_source = collections.defaultdict(list)
    for row in read(sources):
        if row["ecu"].upper() == ecu and row["present"] == "yes":
            by_source[row["did"].upper()].append(row)
    checked = collections.defaultdict(lambda: collections.defaultdict(list))
    for path in checks or []:
        for row in read(path):
            for column in ("passed", "failed", "inconclusive", "noted"):
                checked[row["did"].upper()][column].extend(row.get(column, "").split())
    recordings = collections.defaultdict(list)
    if coverage:
        for row in read(coverage):
            if row["target"].upper() == ecu and row["service"] == "22":
                recordings[row["id"].upper()] = [re.sub(r"^[0-9_-]+", "", name).removesuffix(".csv") for name, count in row.items()
                                                 if name.endswith(".csv") and count]
    leads = tuple(leads or ())
    rejected = {(row["did"].upper(), row["source"]) for row in read(fit)
                if row["ecu"].upper() == ecu and row["judgement"] == "incompatible"} if fit else set()
    shared_rows = read(shared) if shared else []
    by_hand = {row["did"].upper(): row for row in read(claims)} if claims else {}
    unknown = sorted(set(by_hand) - {row["did"].upper() for row in read(status) if row["ecu"].upper() == ecu})
    if unknown:
        raise SystemExit(f"claims for DIDs that are not in the status table for {ecu}: {' '.join(unknown)}")

    lines, updates = [], []
    for entry in read(status):
        if entry["ecu"].upper() != ecu:
            continue
        did = entry["did"].upper()
        seen = profiles.get(did, {})
        named = by_source.get(did, [])
        kept = [item for item in named if (did, item["source"]) not in rejected]
        found = kept if is_standard(did) or not leads else [item for item in kept if not item["source"].startswith(leads)]
        lead_only = len(kept) - len(found)
        borrowed = shared_name(shared_rows, ecu, did) if is_standard(did) and not kept else None
        if borrowed:
            found = kept = [{"source": "shared-names", "names": borrowed[0], "layout": "", "fields": 1, "length_check": "equal"}]
        hand = by_hand.get(did, {})
        lead_fits = any(item["length_check"] == "equal" for item in kept if item["source"].startswith(leads)) if lead_only else False
        dropped = bool(lead_only and not lead_fits and not found and entry["repo_status"] == "unknown" and not hand.get("claim"))
        claim = hand.get("claim") or " ; ".join(part for part in (entry["repo_meaning"], entry["repo_decoding"]) if part)
        if not hand.get("claim") and entry["repo_status"] == "unknown" and lead_only and not found:
            claim = "lead: " + " | ".join(dict.fromkeys(item["names"] for item in kept))[:200]
        words = (entry["repo_meaning"] + " " + " ".join(row["names"] for row in kept)).lower()
        timed, live = number(seen.get("timed")), number(seen.get("live_recordings"))
        row = {
            "ecu": ecu, "did": did, "length_bytes": entry["length_bytes"], "repo_status": entry["repo_status"],
            "repo_confidence": entry["repo_confidence"], "sources": len(found), "lead_sources": lead_only,
            "rejected_sources": len(named) - len(kept),
            "source_fits": "" if not found else "yes" if any(item["length_check"] == "equal" for item in found) else "no",
            "layouts": len({item["layout"] for item in found}), "kind": seen.get("kind", ""),
            "timed": timed, "timed_distinct": number(seen.get("timed_distinct")), "live_recordings": live,
            "live_max_distinct": number(seen.get("live_max_distinct")),
            "read_live": "yes" if timed or live else "no",
            "moved": "yes" if number(seen.get("timed_distinct")) > 1 or number(seen.get("live_max_distinct")) > 1 else "no",
            "checks_passed": " ".join(checked[did]["passed"]), "checks_failed": " ".join(checked[did]["failed"]),
            "checks_inconclusive": " ".join(checked[did]["inconclusive"]), "checks_noted": " ".join(checked[did]["noted"]),
            "balance_passed": sum("[balance]" in item for item in checked[did]["passed"]),
            "behaviour_passed": sum("[behaviour]" in item for item in checked[did]["passed"]),
            "static_passed": sum("[static]" in item for item in checked[did]["passed"]),
            "has_claim": entry["repo_status"] != "unknown" or (bool(kept) and not dropped) or bool(hand.get("claim")),
            "identification": hand.get("nature") == "identification" or (is_identification(did) and not any(word in words for word in TABLE_WORDS)),
            "table": hand.get("nature") == "table" or any(word in words for word in TABLE_WORDS)
            or max((number(item["fields"]) for item in kept), default=0) >= 8,
            "truncated": entry.get("nature") == "truncated" or entry.get("static_truncated") == "yes",
            "claim": claim if entry["repo_status"] != "unknown" or (kept and not dropped) or hand.get("claim") else "",
        }
        if hand.get("nature") in ("identification", "table"):
            row["identification"], row["table"] = hand["nature"] == "identification", hand["nature"] == "table"
        grade, rule = decide(row)
        if hand.get("grade"):
            if not hand.get("reason"):
                raise SystemExit(f"{did}: a grade given by hand needs a reason")
            if hand["grade"] not in ("A", "B", "C", "D", "none"):
                raise SystemExit(f"{did}: a grade given by hand is A, B, C, D or none, not {hand['grade']}")
            if hand["grade"] == "none":
                rule = f"claim withdrawn by hand (the rules gave {grade or 'no grade'}): {hand['reason']}"
                row["claim"] = "withdrawn: " + row["claim"] if row["claim"] else ""
                grade = ""
            else:
                if grade != hand["grade"]:
                    rule = f"set by hand to {hand['grade']} (the rules gave {grade or 'no grade'}): {hand['reason']}"
                grade = hand["grade"]
        if row["read_live"] != "yes" and grade in ("A", "B"):
            raise SystemExit(f"{did}: never read live, cannot be graded {grade}")
        row["grade"], row["rule"] = grade, rule
        row["nature"] = hand.get("nature") or nature_of(row, grade)

        parts = []
        if timed:
            parts.append(f"timed polls: {timed} readings, {row['timed_distinct']} distinct")
        if live:
            parts.append(f"live recordings: {live}, up to {row['live_max_distinct']} distinct values")
        if number(seen.get("swept")):
            parts.append(f"sweep: {seen['swept']} readings")
        for label, column in (("checks passed", "checks_passed"), ("checks failed", "checks_failed"),
                              ("not conclusive", "checks_inconclusive"), ("described", "checks_noted")):
            if row[column]:
                parts.append(f"{label}: {tally(row[column])}")
        row["measure_evidence"] = "; ".join(parts)
        row["cross_check"] = " ".join(item for item in checked[did]["passed"] if "[balance]" in item or "[static]" in item)
        states = (["timed polls"] if timed else []) + recordings.get(did, []) + (["sweep"] if number(seen.get("swept")) else [])
        row["states_seen"] = ", ".join(states)
        notes = [hand.get("comment", "")]
        if row["layouts"] > 1:
            notes.append(f"the open sources give {row['layouts']} different layouts")
        if found and row["source_fits"] == "no":
            notes.append("no open source describes a response of this length")
        if borrowed:
            notes.append(f"no source for this ECU: name carried by {borrowed[1]} definition(s) of the same number on other ECUs")
        if dropped:
            notes.append(f"named by {lead_only} source(s) written for another ECU family, for a response of another length: not kept")
        elif lead_only:
            notes.append(f"named by {lead_only} source(s) written for another ECU family: a lead, not a source")
        if len(named) > len(kept):
            notes.append(f"{len(named) - len(kept)} source(s) set aside: contradicted by the readings")
        row["comment"] = " | ".join(note for note in notes if note)
        lines.append(row)
        updates.append({"ecu": ecu, "did": did, "grade": grade or "(clear)", "nature": row["nature"] or "(clear)",
                        "claim": row["claim"] or "(clear)", "measure_evidence": row["measure_evidence"] or "(clear)",
                        "cross_check": row["cross_check"] or "(clear)", "states_seen": row["states_seen"] or "(clear)",
                        "lot": lot, "updated": date, "comment": row["comment"] or "(clear)"})

    for name, fields, rows in ((f"confrontation-{ecu.lower()}.csv", FIELDS, lines), (f"grades-{ecu.lower()}.csv", UPDATE_FIELDS, updates)):
        with open(out_dir / name, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
    return lines


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def updates_of(folder):
    return {row["did"]: row for row in read(pathlib.Path(folder) / "grades-db.csv")}


def self_test():
    """Run on made-up tables; names and counts are fictitious."""
    assert is_identification("F188") and not is_identification("F45B") and tally("a@x a@y b@x") == "a (2 data sets), b"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)

        def table(name, header, rows):
            with open(tmp / name, "w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(header)
                writer.writerows(rows)
            return tmp / name
        cases = {   # did: status, source length check ('' = no source), timed readings, distinct, passed checks, failed
            "1001": ("identified", "equal", 40, 9, "sum[balance]@polls", ""),       # A: check + source
            "1002": ("probable", "", 40, 9, "twin[balance]@polls", ""),             # A: balance, no source
            "1003": ("probable", "", 40, 9, "moves[behaviour]@polls", ""),          # B
            "1004": ("identified", "equal", 0, 0, "", ""),                          # C: never live
            "1005": ("identified", "equal", 40, 1, "", ""),                         # C: constant
            "1006": ("identified", "equal", 40, 9, "", ""),                         # C: moves, nothing settles it
            "1007": ("probable", "", 0, 0, "", ""),                                 # D: no source
            "1008": ("probable", "longer", 0, 0, "", ""),                           # D: source for another length
            "1009": ("unknown", "", 0, 0, "", ""),                                  # no claim, never live
            "100A": ("unknown", "", 40, 9, "", ""),                                 # no claim, moves
            "100B": ("identified", "equal", 40, 9, "sum[balance]@polls", "sign[behaviour]@polls"),   # capped at B
            "F188": ("identified", "shorter", 0, 0, "", ""),                        # identification, C
            "100C": ("identified", "equal", 40, 9, "sum[balance]@polls", ""),       # set to C by hand
            "100D": ("probable", "", 0, 0, "mask[static]@sweep", ""),               # C: static check on a sweep, never live
            "100F": ("probable", "", 40, 1, "mask[static]@sweep", ""),              # C: static check, read live but constant
            "100E": ("unknown", "", 0, 0, "", ""),                                  # no claim, never live
            "1010": ("probable", "", 40, 9, "", ""),                                # claim withdrawn by hand
        }
        header = ["ecu", "did", "length_bytes", "repo_status", "repo_confidence", "repo_meaning", "repo_decoding", "nature", "static_truncated"]
        status = table("status.csv", header, [["DB", did, 2, case[0], "", "" if case[0] == "unknown" else "Made-up quantity", "raw", "", ""]
                                              for did, case in cases.items()] + [["DC", "1001", 2, "unknown", "", "", "", "", ""]])
        profile = table("profile.csv", ["ecu", "did", "kind", "timed", "timed_distinct", "swept", "live_recordings", "live_max_distinct"],
                        [["DB", did, "varies", case[2], case[3], 2, 0, 0] for did, case in cases.items()])
        sources = table("sources.csv", ["ecu", "did", "source", "present", "names", "layout", "fields", "length_check"],
                        [["DB", did, "made-up", "yes", "Made-up name", "0+16 unsigned x1+0", 1, case[1]] for did, case in cases.items() if case[1]])
        checks = table("checks.csv", ["did", "passed", "failed", "inconclusive", "noted"],
                       [[did, case[4], case[5], "", ""] for did, case in cases.items() if case[4] or case[5]])
        claims = table("claims.csv", ["did", "claim", "comment", "grade", "nature", "reason"],
                       [["100C", "Made-up claim", "a note", "C", "", "the check does not bear on this claim"],
                        ["1010", "", "a note", "none", "", "another reading contradicts it"]])
        lines = run("db", status, profile, sources, [checks], tmp / "out", claims=claims, lot="x", date="2000-01-01")
        got = {row["did"]: (row["grade"], row["nature"]) for row in lines}
        assert got == {"1001": ("A", ""), "1002": ("A", ""), "1003": ("B", ""), "1004": ("C", "never-live"), "1005": ("C", "constant"),
                       "1006": ("C", ""), "1007": ("D", "never-live"), "1008": ("D", "never-live"), "1009": ("", "never-live"),
                       "100A": ("", "varies-unexplained"), "100B": ("B", ""), "F188": ("C", "identification"), "100C": ("C", ""),
                       "100D": ("C", "never-live"), "100E": ("", "never-live"), "100F": ("C", "constant"),
                       "1010": ("", "varies-unexplained")}, got
        rules = {row["did"]: row["rule"] for row in lines}
        assert "contradiction" in rules["100B"] and rules["100C"].startswith("set by hand to C (the rules gave A)"), rules
        assert rules["100D"].startswith("static check passed") and rules["100F"] == rules["100D"], rules
        assert rules["1010"] == "claim withdrawn by hand (the rules gave D): another reading contradicts it", rules
        assert updates_of(tmp / "out")["100D"]["cross_check"] == "mask[static]@sweep"
        updates = {row["did"]: row for row in read(tmp / "out" / "grades-db.csv")}
        assert updates["1009"]["grade"] == "(clear)" and updates["1001"]["nature"] == "(clear)" and updates["100C"]["claim"] == "Made-up claim"
        assert updates["1010"]["grade"] == "(clear)" and updates["1010"]["claim"] == "withdrawn: Made-up quantity ; raw", updates["1010"]
        assert updates["1001"]["cross_check"] == "sum[balance]@polls" and "timed polls: 40 readings, 9 distinct" in updates["1001"]["measure_evidence"]
        assert len(lines) == len(cases)

        # Sources written for another ECU family, and sources that live readings contradicted.
        other = table("other.csv", ["ecu", "did", "source", "present", "names", "layout", "fields", "length_check"],
                      [["DB", "1004", "other-model", "yes", "Borrowed name", "0+16 unsigned x1+0", 1, "equal"],
                       ["DB", "1009", "other-model", "yes", "Borrowed name", "0+16 unsigned x1+0", 1, "equal"],
                       ["DB", "100A", "other-model", "yes", "Borrowed name", "0+16 unsigned x1+0", 1, "equal"],
                       ["DB", "100A", "made-up", "yes", "Made-up name", "0+16 unsigned x1+0", 1, "equal"],
                       ["DB", "1006", "made-up", "yes", "Made-up name", "0+16 unsigned x1+0", 1, "equal"],
                       ["DB", "100E", "other-model", "yes", "Borrowed name", "0+32 unsigned x1+0", 1, "longer"],
                       ["DB", "F188", "other-model", "yes", "Standard name", "0+16 string", 1, "shorter"]])
        judged = table("fit.csv", ["ecu", "did", "source", "judgement"],
                       [["DB", "100A", "other-model", "incompatible"], ["DB", "100A", "made-up", "not testable"],
                        ["DB", "1006", "made-up", "incompatible"], ["DC", "1004", "other-model", "incompatible"]])
        lines = run("DB", status, profile, other, [], tmp / "out2", leads=["other-"], fit=judged)
        by = {row["did"]: row for row in lines}
        got = {did: (by[did]["grade"], by[did]["sources"], by[did]["lead_sources"], by[did]["rejected_sources"])
               for did in ("1004", "1009", "100A", "1006", "F188", "1007", "100E")}
        assert got == {"1004": ("D", 0, 1, 0),      # claim of the repository, named by another family only
                       "1009": ("D", 0, 1, 0),      # unknown in the repository: the borrowed name is a lead
                       "100E": ("", 0, 1, 0),       # borrowed name written for another length: not even a lead
                       "100A": ("C", 1, 0, 1),      # one source contradicted and set aside, the other one kept
                       "1006": ("D", 0, 0, 1),      # its only source is contradicted: the claim of the repository stands alone
                       "F188": ("C", 1, 0, 0),      # a standard name holds whatever the model
                       "1007": ("D", 0, 0, 0)}, got
        assert by["1009"]["rule"].startswith("named only by sources written for another ECU family")
        assert by["1004"]["rule"].startswith("claim of the repository") and "a lead, not a source" in by["1004"]["comment"]
        assert "1 source(s) set aside" in by["100A"]["comment"] and by["1009"]["claim"] == "lead: Borrowed name"
        assert by["100E"]["claim"] == "" and by["100E"]["nature"] == "never-live" and "not kept" in by["100E"]["comment"]
        lines = run("DB", status, profile, other, [], tmp / "out3", fit=judged)
        grades = {row["did"]: row["grade"] for row in lines}
        assert grades["1009"] == "C" and grades["100E"] == "D"   # without --leads every source counts

        # Names shared across ECUs stand in for a missing source on standard and convention DIDs only.
        more = table("status2.csv", header, [["DB", did, 2, "identified", "", "Made-up name", "raw", "", ""]
                                             for did in ("F187", "F1A1", "F1A2", "F0A5", "1007")])
        none = table("none.csv", ["ecu", "did", "source", "present", "names", "layout", "fields", "length_check"], [])
        names = table("shared.csv", ["did", "answered_by", "name", "bytes_read", "definitions", "sources", "written_for", "same_length_on"],
                      [["F187", "DB:2", "Part number", 10, 22, 22, "DA DC", ""],          # ISO range: holds whatever the length
                       ["F1A1", "DB:2", "Other reference", 2, 14, 14, "DA DC", "DB"],     # convention, same length, many
                       ["F1A2", "DB:2", "Rare reference", 2, 2, 2, "DA DC", "DB"],        # too few definitions
                       ["F0A5", "DB:2", "Counter", 1, 9, 9, "DA DC", "DC"],               # another length here
                       ["1007", "DB:2", "Functional", 2, 9, 9, "DA DC", "DB"]])           # not a standard range
        lines = run("DB", more, profile, none, [], tmp / "out4", shared=names)
        got = {row["did"]: (row["grade"], row["nature"]) for row in lines}
        assert got == {"F187": ("C", "identification"), "F1A1": ("C", "identification"), "F1A2": ("D", "identification"),
                       "F0A5": ("D", "identification"), "1007": ("D", "never-live")}, got
        assert "carried by 22 definition(s)" in {row["did"]: row["comment"] for row in lines}["F187"]
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--ecu", help="ECU to grade, for example DB")
    parser.add_argument("--status", help="status table")
    parser.add_argument("--profile", help="profile-<ecu>.csv written by did_profile.py")
    parser.add_argument("--sources", help="sources-<ecus>.csv written by open_sources.py")
    parser.add_argument("--checks", nargs="*", default=[], help="*-checks-by-did.csv tables")
    parser.add_argument("--coverage", help="coverage.csv written by inventory_recordings.py")
    parser.add_argument("--claims", help="claims written by hand: did, claim, comment, grade, nature, reason")
    parser.add_argument("--leads", nargs="*", default=[], metavar="PREFIX",
                        help="start of the names of the sources written for another ECU family")
    parser.add_argument("--fit", help="fit-<ecu>-claims.csv written by source_fit.py, with its judgements")
    parser.add_argument("--shared", help="sources-<ecus>-shared.csv written by open_sources.py --shared")
    parser.add_argument("--lot", default="", help="label written in the `lot` column")
    parser.add_argument("--date", default="", help="date written in the `updated` column")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up tables")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.ecu and args.status and args.profile and args.sources and args.out):
        parser.error("--ecu, --status, --profile, --sources and --out are required")
    lines = run(args.ecu, args.status, args.profile, args.sources, args.checks, args.out, args.coverage, args.claims, args.lot,
                args.date, args.leads, args.fit, args.shared)
    grades = collections.Counter(row["grade"] or "none" for row in lines)
    natures = collections.Counter(row["nature"] or "none" for row in lines)
    print(f"{len(lines)} identifiers of {args.ecu.upper()}: grades " + ", ".join(f"{grade} {count}" for grade, count in sorted(grades.items()))
          + "; natures " + ", ".join(f"{nature} {count}" for nature, count in sorted(natures.items())))


if __name__ == "__main__":
    main()
