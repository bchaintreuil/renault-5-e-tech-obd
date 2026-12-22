#!/usr/bin/env python3
"""Turn what the state scripts found into checks by DID, in the form `grade_dids.py` reads.

Nothing is measured here. The script applies one fixed rule to tables written by `events.py` and
`state_values.py`, for the DIDs of one ECU, so that two DIDs with the same evidence get the same check.

Two kinds of evidence:

    announced-<state>     for the DID a watched state is read from (the table given to `events.py`): the
                          changes of that state that somebody in the car announced and that the recording
                          shows at the announced time (`pairs.csv` of `events.py`). Passed with at least
                          `--events` paired changes (three by default), not conclusive with fewer. The
                          announced changes that the recording does not show are only reported (`noted`):
                          an announcement can be wrong, each one has to be explained by hand.
    <field>=f(<states>)   for a byte or a bit: in the steady readings of a set of recordings (the lines
                          `*` of a `state_functions.csv` written by `state_values.py`), the field is a
                          function of one or two watched states. Passed when every combination of these
                          states was entered at least twice and the table counts at least `--events`
                          changes of combination; not conclusive otherwise, or when three states are
                          needed. A field is written `<byte>` or `<byte>.b<bit>`, bytes and bits counted
                          from 0 as in the tables.

A watched state proves nothing about the DID it is read from: for that DID only the announcements count,
and the functions of its own state are left out. It may still be a function of another watched state
(two DIDs that agree), which is kept.

Each set of recordings is given with a label (`--functions standstill=<file> all=<file>`): the label ends
the name of the check (`@standstill`). A field that is a function of some states in one set and not in
another is reported for the other set as `noted` (`not-a-function`), never as failed: a state copied at
standstill may be mixed with something else on the road, which narrows the claim and does not contradict
it.

With `--later <state> ...`, the checks that rest on one of these states are only reported (`noted`, with
the prefix `later:`): the states of a lot that has not been analysed yet (the plug and the charge before
the charging recordings are read, for instance) must not give a grade.

Output: `state-checks-<ecu>-by-did.csv`, columns `did, passed, failed, inconclusive, noted`, one line per
DID with at least one entry. Every check carries the tag `[behaviour]`: it comes from timestamped
recordings. The table holds names and counts, no value read on a car, but it sits next to tables that
do: the script refuses to write inside a git work tree. Standard library only.

Usage:

    python3 tools/analysis/state_checks.py --ecu DA --watch <watch.csv> --pairs <pairs.csv> \
        --functions standstill=<state_functions.csv> [all=<state_functions.csv> ...] \
        --out <dir outside the repository> [--events 3] [--later <state> ...]

    python3 tools/analysis/state_checks.py --self-test

Limits: a function of states says that a field copies a state, not what the state means: the meaning
comes from the announcements and has to be written by hand in the claims table; two states that always
change together cannot be told apart; the rule counts episodes, not their length.
"""
import argparse
import collections
import csv
import pathlib
import re
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: refusal to write inside a git work tree)
import events  # noqa: E402  (sibling script: table of the watched states)

FIELDS = ["did", "passed", "failed", "inconclusive", "noted"]
EPISODES = re.compile(r"\[(\d+) r, (\d+) e\]")


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def place_of(row):
    return row["byte"] if row["bit"] == "" else f"{row['byte']}.b{row['bit']}"


def judge_function(row, own, wanted):
    """(column, set of states) for one pooled line of state_functions.csv, or None when it says nothing."""
    if row["explained"] != "yes":
        return None
    first = row["states"].split(" | ")[0].split("+")
    if own in first:
        return None
    episodes = [int(count) for _, count in EPISODES.findall(row["table"])]
    enough = (len(first) <= 2 and len(episodes) >= 2 and min(episodes) >= 2 and sum(episodes) - 1 >= wanted)
    return ("passed" if enough else "inconclusive"), "+".join(first)


def announced(pairs, states, wanted, later=()):
    """{did: {column: [labels]}} from the pairs of events.py; `states` maps a state name to its DID."""
    counts = collections.defaultdict(collections.Counter)
    for row in pairs:
        if row["signal"] in states:
            counts[row["signal"]][row["status"]] += 1
    found = collections.defaultdict(lambda: collections.defaultdict(list))
    for name, count in sorted(counts.items()):
        paired, missing = count["paired"], count["no such change"]
        if paired and name in later:
            found[states[name]]["noted"].append(f"later:announced-{name}[behaviour]@{paired}-paired")
        elif paired:
            column = "passed" if paired >= wanted else "inconclusive"
            found[states[name]][column].append(f"announced-{name}[behaviour]@{paired}-paired")
        if missing:
            found[states[name]]["noted"].append(f"announced-{name}-not-found[behaviour]@{missing}")
    return found


def run(ecu, watch_path, pairs_path, functions, out_dir, wanted=3, later=()):
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    decode_recording.refuse_git_tree(out_dir)
    ecu = ecu.upper()
    watched = {watch.name: watch.id.upper() for watch in events.read_watch(watch_path)
               if watch.target.upper() == ecu and watch.service == "22"}
    own = {did: name for name, did in watched.items()}
    found = announced(read(pairs_path), watched, wanted, later) if pairs_path else collections.defaultdict(
        lambda: collections.defaultdict(list))
    seen = collections.defaultdict(dict)                    # (did, place) -> {label: column}
    unexplained = collections.defaultdict(set)              # label -> {(did, place)}
    for label, path in functions:
        for row in read(path):
            if row["recording"] != "*" or row["target"].upper() != ecu or row["service"] != "22":
                continue
            did, place = row["id"].upper(), place_of(row)
            verdict = judge_function(row, own.get(did), wanted)
            if verdict is None:
                if row["explained"] == "no":
                    unexplained[label].add((did, place))
                continue
            column, states = verdict
            seen[(did, place)][label] = column
            if set(states.split("+")) & set(later):
                found[did]["noted"].append(f"later:{place}=f({states})[behaviour]@{label}")
            else:
                found[did][column].append(f"{place}=f({states})[behaviour]@{label}")
    for (did, place), labels in seen.items():
        for label in unexplained:
            if label not in labels and (did, place) in unexplained[label]:
                found[did]["noted"].append(f"{place}=not-a-function[behaviour]@{label}")
    rows = [dict({"did": did}, **{column: " ".join(sorted(found[did][column])) for column in FIELDS[1:]})
            for did in sorted(found) if any(found[did].values())]
    decode_recording.write_table(out_dir / f"state-checks-{ecu.lower()}-by-did.csv", rows, FIELDS)
    return rows


def self_test():
    """Run on made-up tables; every value is fictitious."""
    line = {"recording": "*", "target": "DA", "service": "22", "byte": "0", "bit": "", "explained": "yes"}
    assert judge_function(dict(line, states="lever", table="lever=1: 5 [40 r, 2 e] | lever=2: 6 [30 r, 2 e]"),
                          None, 3) == ("passed", "lever")
    assert judge_function(dict(line, states="lever", table="lever=1: 5 [40 r, 2 e] | lever=2: 6 [30 r, 1 e]"),
                          None, 3) == ("inconclusive", "lever")
    assert judge_function(dict(line, states="lever | pedal", table="lever=1: 5 [40 r, 2 e] | lever=2: 6 [30 r, 2 e]"),
                          "lever", 3) is None
    assert judge_function(dict(line, states="a+b+c", table="a=1 b=1 c=1: 5 [9 r, 2 e] | a=2 b=1 c=1: 6 [9 r, 2 e]"),
                          None, 3) == ("inconclusive", "a+b+c")
    assert judge_function(dict(line, explained="no", states="", table=""), None, 3) is None
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "watch.csv").write_text(
            "name;target;service;id;first_byte;width;mask;threshold;comment\n"
            "pedal;DA;22;1111;0;1;;;\n"
            "lever;DA;22;2222;0;1;;;\n"
            "other;DB;22;9999;0;1;;;\n", encoding="utf-8")
        header = "recording,announced,signal,change,order,status,before,after,low,high\n"
        pairs = "".join(f"r.csv,00:0{index}:00,pedal,0>1,,paired,1,2,3,4\n" for index in range(3))
        pairs += "r.csv,00:05:00,lever,3>4,,paired,1,2,3,4\nr.csv,00:06:00,lever,4>3,,no such change,,,,\n"
        pairs += "r.csv,00:07:00,other,0>1,,paired,1,2,3,4\n"
        (tmp / "pairs.csv").write_text(header + pairs, encoding="utf-8")
        fields = "recording,target,service,id,byte,bit,readings,in_transition,values,explained,states,combinations,episodes,exceptions,table\n"

        def function(did, byte, bit, explained, states, table, recording="*", target="DA"):
            return f'{recording},{target},22,{did},{byte},{bit},50,0,2,{explained},{states},2,4,0,"{table}"\n'
        good = "pedal=0: 1 [30 r, 3 e] | pedal=1: 4 [20 r, 2 e]"
        still = (function("3333", 1, 2, "yes", "pedal", good) + function("3333", 0, "", "yes", "lever", "lever=3: 7 [45 r, 1 e] | lever=4: 8 [5 r, 1 e]")
                 + function("1111", 0, "", "yes", "pedal", good) + function("2222", 0, "", "yes", "lever | pedal", good)
                 + function("4444", 0, "", "yes", "pedal", good, recording="one.csv") + function("5555", 0, "", "yes", "pedal", good, target="DB")
                 + function("6666", 0, "", "no", "", ""))
        whole = function("3333", 1, 2, "no", "", "") + function("3333", 0, "", "yes", "lever", "lever=3: 7 [90 r, 4 e] | lever=4: 8 [60 r, 3 e]")
        (tmp / "still.csv").write_text(fields + still, encoding="utf-8")
        (tmp / "whole.csv").write_text(fields + whole, encoding="utf-8")
        rows = {row["did"]: row for row in run("da", tmp / "watch.csv", tmp / "pairs.csv",
                                               [("standstill", tmp / "still.csv"), ("all", tmp / "whole.csv")], tmp / "out")}
        assert sorted(rows) == ["1111", "2222", "3333"], sorted(rows)
        assert rows["1111"]["passed"] == "announced-pedal[behaviour]@3-paired" and not rows["1111"]["noted"], rows["1111"]
        assert rows["2222"]["inconclusive"] == "announced-lever[behaviour]@1-paired", rows["2222"]
        assert rows["2222"]["noted"] == "announced-lever-not-found[behaviour]@1" and not rows["2222"]["passed"], rows["2222"]
        assert rows["3333"]["passed"] == "0=f(lever)[behaviour]@all 1.b2=f(pedal)[behaviour]@standstill", rows["3333"]
        assert rows["3333"]["inconclusive"] == "0=f(lever)[behaviour]@standstill", rows["3333"]
        assert rows["3333"]["noted"] == "1.b2=not-a-function[behaviour]@all" and not rows["3333"]["failed"], rows["3333"]
        assert (tmp / "out" / "state-checks-da-by-did.csv").exists()
        rows = {row["did"]: row for row in run("da", tmp / "watch.csv", tmp / "pairs.csv",
                                               [("standstill", tmp / "still.csv"), ("all", tmp / "whole.csv")], tmp / "out",
                                               later=("pedal",))}
        assert rows["1111"]["noted"] == "later:announced-pedal[behaviour]@3-paired" and not rows["1111"]["passed"], rows["1111"]
        assert rows["3333"]["passed"] == "0=f(lever)[behaviour]@all", rows["3333"]
        assert "later:1.b2=f(pedal)[behaviour]@standstill" in rows["3333"]["noted"].split(), rows["3333"]
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--ecu", help="ECU whose DIDs are checked, DA for instance")
    parser.add_argument("--watch", help="table of the watched states, as for events.py")
    parser.add_argument("--pairs", help="pairs.csv written by events.py: announced changes found or not")
    parser.add_argument("--functions", nargs="+", default=[], metavar="LABEL=FILE",
                        help="state_functions.csv tables written by state_values.py, each with the label of its set")
    parser.add_argument("--events", type=int, default=3, help="changes needed before a check passes")
    parser.add_argument("--later", nargs="*", default=[], help="states left to another lot: their checks are only noted")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.ecu and args.watch and args.functions and args.out):
        parser.error("--ecu, --watch, --functions and --out are required")
    functions = []
    for item in args.functions:
        label, separator, path = item.partition("=")
        if not separator or not label or not path:
            parser.error(f"--functions wants LABEL=FILE, got {item}")
        functions.append((label, path))
    rows = run(args.ecu, args.watch, args.pairs, functions, args.out, args.events, tuple(args.later))
    counts = collections.Counter(column for row in rows for column in FIELDS[1:] if row[column])
    print(f"{len(rows)} DIDs: " + ", ".join(f"{counts[column]} with {column}" for column in FIELDS[1:]))


if __name__ == "__main__":
    main()
