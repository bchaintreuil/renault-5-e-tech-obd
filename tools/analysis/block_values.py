#!/usr/bin/env python3
"""Compare the fields of live recordings between blocks that only the driver can tell apart.

A drive is cut into blocks by what the driver says: "regeneration level 2 from now", "Eco mode", "automatic hold
off". Whether a reading of the car tells these blocks apart is the question. This script takes a table of blocks
written by hand from the announcements and gives every field read during them one verdict per set of blocks:

  same      one value through every block read: the field does not carry what was announced;
  follows   one value in each block, and not the same one everywhere. `strength` says what that proves:
            `returns` when two blocks of one label share a value and a block between them holds another one
            (time alone does not explain it), `steps` when no label comes back but every block was read at
            least `--readings` times, `single` when some block was read less than that (a slow counter does as
            much);
  mixes     one value in each block, but two blocks of one label disagree: the field follows something else,
            or not only what was announced;
  moves     several values inside a block: a measure. Its mean, lowest and highest value are given for each
            label, with `spread`: the distance between the two extreme label means, counted in standard
            deviations of the readings inside the blocks. A large spread is a lead and no more, since two blocks
            are never driven alike; `--where` narrows the comparison to like conditions (pedal released, speed
            above a threshold), as in `field_signatures.py`.

Fields: every known byte, and each bit of a byte that does not hold one value per block itself. For `moves`,
also the adjacent pairs, the groups of four and the runs of three, unsigned, and signed when the top bit is both
set and clear.

The table of blocks (`--blocks`, `;`-separated) has the columns
    recording   part of the file name of the recording
    set         what the blocks are about (`regeneration`, `mode`): a field is judged inside one set
    block       the label of the block; a label may come back (`level 3` before and after the others)
    start, end  HH:MM:SS; empty for the start or the end of the recording
    comment     free
With `--clocks` (a table `recording;lead`, the lead of the recording's clock over true time, as for
`state_diffs.py`) the hours are true time; without it they are hours of the recording's own clock. What is said
is rarely done at once: the readings taken less than `--margin` seconds after the start of a block or before its
end are left out.

Outputs, in `--out` (never inside the repository: they hold values read on a car):
    block_values.csv   one line per recording, set and field judged `follows`, `mixes` or `moves`
    block_same.csv     one line per recording, set and request: its bytes that hold one value through the blocks
    block_labels.csv   one line per set and field that follows the blocks in a recording: its verdict in each
                       recording, its values per label, and whether the recordings agree on them
    block_coverage.csv one line per recording, set and block: its bounds on the recording's clock, the requests
                       read in it and their readings; one more line per set counts the requests read in every
                       block. "Nothing follows the blocks" only holds for those.
    block_requests.csv one line per recording, set and request: its readings in each block, whether every block
                       was read, and how many of its bytes are same, follow, mix or move

Read-only on the recordings; nothing is sent to a car.

Usage:
    python3 tools/analysis/block_values.py --recordings <dir> --lists <dir> [<dir> ...] --blocks <blocks.csv> --out <dir>
        [--clocks <clocks.csv>] [--margin 4] [--readings 2] [--where <series> <expression>] [--only ...]
        [--targets ...]
    python3 tools/analysis/block_values.py --self-test
"""
import argparse
import bisect
import collections
import csv
import math
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings, refusal to write inside a git work tree)
import events  # noqa: E402  (sibling script: tables written by hand, hours)
import field_signatures  # noqa: E402  (sibling script: fields of a request, `--where`)
import inventory_recordings  # noqa: E402  (sibling script: sensor lists)
import pair_readings  # noqa: E402  (sibling script: how a series is named, expressions)

BLOCK_FIELDS = ["recording", "set", "block", "start", "end", "comment"]
VALUE_FIELDS = ["recording", "set", "target", "service", "id", "first", "width", "bit", "signed", "verdict",
                "strength", "blocks", "readings", "by_block", "tells_apart", "spread"]
SAME_FIELDS = ["recording", "set", "target", "service", "id", "blocks", "readings", "same_bytes", "values"]
LABEL_FIELDS = ["set", "target", "service", "id", "first", "width", "bit", "signed", "recordings", "verdicts",
                "by_label", "agree"]
COVERAGE_FIELDS = ["recording", "set", "block", "start", "end", "requests", "readings"]
REQUEST_FIELDS = ["recording", "set", "target", "service", "id", "readings_by_block", "every_block", "same",
                  "follows", "mixes", "moves"]
EVERY_BLOCK = "(every block)"

Block = collections.namedtuple("Block", "label start end")


def read_blocks(path, clocks_path=None):
    """([(part of a recording name, set, label, start, end)], {recording name: lead}); an open end is None."""
    leads = {}
    if clocks_path:
        leads = {row["recording"].strip(): float(row["lead"]) for row in events.read_table(clocks_path)
                 if (row.get("lead") or "").strip()}
    rows = []
    for row in events.read_table(path):
        if not (row.get("block") or "").strip():
            continue
        start, end = ((row.get(name) or "").strip() for name in ("start", "end"))
        rows.append((row["recording"].strip(), row["set"].strip(), row["block"].strip(),
                     events.seconds_of(start) if start else None, events.seconds_of(end) if end else None))
    return rows, leads


def blocks_of(name, rows, leads, margin):
    """{set: [Block]} of one recording, on its own clock, trimmed by the margin, in order of time."""
    mine = [row for row in rows if row[0] and row[0] in name]
    if not mine:
        return {}
    if leads and name not in leads:
        sys.exit(f"No lead in the table of clocks for {name}")
    lead = leads.get(name, 0.0)
    found = collections.defaultdict(list)
    for _, group, label, start, end in mine:
        low = -math.inf if start is None else start + lead + margin
        high = math.inf if end is None else end + lead - margin
        if high > low:
            found[group].append(Block(label, low, high))
    for group, blocks in found.items():
        blocks.sort(key=lambda block: block.start)
        for before, after in zip(blocks, blocks[1:]):
            if after.start < before.end:
                sys.exit(f"Blocks {before.label} and {after.label} of set {group} overlap in {name}")
    return dict(found)


def cut(series, blocks, keeps):
    """The values read in each block, in the order of the blocks."""
    times = [time for time, _ in series]
    found = []
    for block in blocks:
        low, high = bisect.bisect_left(times, block.start), bisect.bisect_right(times, block.end)
        found.append([value for time, value in series[low:high] if keeps(time)])
    return found


def judge(blocks, values, wanted):
    """(verdict, strength) of one field; ("", "") when fewer than two blocks were read."""
    read = [(block.label, found) for block, found in zip(blocks, values) if found]
    if len(read) < 2:
        return "", ""
    if any(len(set(found)) > 1 for _, found in read):
        return "moves", ""
    held = [(label, found[0]) for label, found in read]
    if len({value for _, value in held}) == 1:
        return "same", ""
    by_label = collections.defaultdict(set)
    for label, value in held:
        by_label[label].add(value)
    if any(len(found) > 1 for found in by_label.values()):
        return "mixes", ""
    for first in range(len(held)):
        for last in range(first + 2, len(held)):
            if held[first][0] == held[last][0] and any(held[between][1] != held[first][1]
                                                       for between in range(first + 1, last)):
                return "follows", "returns"
    return "follows", "steps" if all(len(found) >= wanted for _, found in read) else "single"


def spread(blocks, values):
    """Distance between the extreme label means, in standard deviations inside the blocks; None if undefined."""
    by_label, within, freedom = collections.defaultdict(list), 0.0, 0
    for block, found in zip(blocks, values):
        if found:
            by_label[block.label] += found
            mean = sum(found) / len(found)
            within += sum((value - mean) ** 2 for value in found)
            freedom += len(found) - 1
    means = [sum(found) / len(found) for found in by_label.values()]
    if len(means) < 2 or freedom <= 0 or within == 0:
        return None
    return (max(means) - min(means)) / math.sqrt(within / freedom)


def number(value):
    return f"{value:.4g}"


def held_text(blocks, values):
    """`label: value (readings)` for each block read, in order of time."""
    return " | ".join(f"{block.label}: {found[0]} ({len(found)})" for block, found in zip(blocks, values) if found)


def moved_text(blocks, values):
    """`label: mean [lowest..highest] readings` for each label, in order of first appearance."""
    by_label = collections.OrderedDict()
    for block, found in zip(blocks, values):
        if found:
            by_label.setdefault(block.label, []).extend(found)
    return " | ".join(f"{label}: {number(sum(found) / len(found))} [{min(found)}..{max(found)}] {len(found)}"
                      for label, found in by_label.items())


def apart_text(blocks, values):
    """The labels sorted by the value they hold: `a = b / c` when a and b share one."""
    by_value = collections.OrderedDict()
    for block, found in zip(blocks, values):
        if found and block.label not in by_value.setdefault(found[0], []):
            by_value[found[0]].append(block.label)
    return " / ".join(" = ".join(labels) for labels in by_value.values())


def study(name, recording, sets, conditions, options):
    """(value lines, same lines, coverage lines, request lines) of one recording."""
    keep = field_signatures.Filter(conditions, recording, field_signatures.defaults())
    value_lines, same_lines, coverage_lines, request_lines = [], [], [], []
    for group, blocks in sorted(sets.items()):
        requests, readings, everywhere = [0] * len(blocks), [0] * len(blocks), 0
        for key in sorted(recording.requests):
            target, service, did = key
            if options.targets and target not in options.targets:
                continue
            request = recording.requests[key]
            base = {"recording": name, "set": group, "target": target, "service": service, "id": did}
            counts = [len(found) for found in cut([(time, 0) for time in request.times], blocks, keep.keeps)]
            requests = [total + (count > 0) for total, count in zip(requests, counts)]
            readings = [total + count for total, count in zip(readings, counts)]
            everywhere += all(counts)
            tally = collections.Counter()
            still, moving = [], set()
            for place in request.places():
                series = request.integer(place, 1)
                values = cut(series, blocks, keep.keeps)
                verdict, strength = judge(blocks, values, options.readings)
                if not verdict:
                    continue
                tally[verdict] += 1
                read = sum(1 for found in values if found)
                counted = sum(len(found) for found in values)
                if verdict == "same":
                    still.append((place, next(found[0] for found in values if found), read, counted))
                    continue
                moving.add(place)
                if verdict == "moves":
                    continue                                # written below, with the wider fields
                value_lines.append(dict(base, first=place, width=1, bit="", signed=0, verdict=verdict,
                                        strength=strength, blocks=read, readings=counted,
                                        by_block=held_text(blocks, values),
                                        tells_apart=apart_text(blocks, values) if verdict == "follows" else ""))
            for place in sorted(moving):
                series = request.integer(place, 1)
                if judge(blocks, cut(series, blocks, keep.keeps), options.readings)[0] == "follows":
                    continue
                for bit in range(8):
                    values = cut([(time, value >> bit & 1) for time, value in series], blocks, keep.keeps)
                    verdict, strength = judge(blocks, values, options.readings)
                    if verdict == "follows":
                        value_lines.append(dict(base, first=place, width=1, bit=bit, signed=0, verdict=verdict,
                                                strength=strength, blocks=sum(1 for found in values if found),
                                                readings=sum(len(found) for found in values),
                                                by_block=held_text(blocks, values),
                                                tells_apart=apart_text(blocks, values)))
            for first, width in field_signatures.fields_of(request):
                if not all(first + offset in moving for offset in range(width)):
                    continue
                unsigned = request.integer(first, width)
                variants = [(0, unsigned)]
                half = 1 << (8 * width - 1)
                if len({value >= half for _, value in unsigned}) == 2:
                    variants.append((1, [(time, value - 2 * half if value >= half else value)
                                         for time, value in unsigned]))
                for signed, series in variants:
                    values = cut(series, blocks, keep.keeps)
                    if judge(blocks, values, options.readings)[0] != "moves":
                        continue
                    distance = spread(blocks, values)
                    value_lines.append(dict(base, first=first, width=width, bit="", signed=signed, verdict="moves",
                                            strength="", blocks=sum(1 for found in values if found),
                                            readings=sum(len(found) for found in values),
                                            by_block=moved_text(blocks, values), tells_apart="",
                                            spread="" if distance is None else number(distance)))
            request_lines.append(dict(base, readings_by_block=" | ".join(
                f"{block.label}: {count}" for block, count in zip(blocks, counts)), every_block="yes" if all(counts) else "no",
                **{verdict: tally[verdict] for verdict in ("same", "follows", "mixes", "moves")}))
            if still:
                same_lines.append(dict(base, blocks=max(read for _, _, read, _ in still),
                                       readings=max(counted for _, _, _, counted in still),
                                       same_bytes=" ".join(str(place) for place, _, _, _ in still),
                                       values=" ".join(f"{value:02X}" for _, value, _, _ in still)))
        for block, asked, counted in zip(blocks, requests, readings):
            coverage_lines.append({"recording": name, "set": group, "block": block.label,
                                   "start": "" if math.isinf(block.start) else events.clock(block.start),
                                   "end": "" if math.isinf(block.end) else events.clock(block.end),
                                   "requests": asked, "readings": counted})
        coverage_lines.append({"recording": name, "set": group, "block": EVERY_BLOCK, "requests": everywhere})
    return value_lines, same_lines, coverage_lines, request_lines


def labels(value_lines, same_lines):
    """One line per set and field that follows the blocks somewhere: do the recordings agree on its values?"""
    quiet = {(line["recording"], line["set"], line["target"], line["service"], line["id"], int(place))
             for line in same_lines for place in line["same_bytes"].split()}
    seen = collections.defaultdict(dict)
    for line in value_lines:
        if line["verdict"] != "moves":
            key = (line["set"], line["target"], line["service"], line["id"], line["first"], line["width"], line["bit"],
                   line["signed"])
            seen[key][line["recording"]] = line
    recordings = sorted({line["recording"] for line in value_lines} | {line["recording"] for line in same_lines})
    found = []
    for key, lines in sorted(seen.items(), key=lambda item: tuple(str(part) for part in item[0])):
        if not any(line["verdict"] == "follows" for line in lines.values()):
            continue
        verdicts, by_label = [], collections.OrderedDict()
        for name in recordings:
            if name in lines:
                line = lines[name]
                verdicts.append(f"{name}: {line['verdict']} {line['strength']}".strip())
                for part in line["by_block"].split(" | "):
                    label, value = part.rsplit(": ", 1)
                    by_label.setdefault(label, set()).add(value.split(" ")[0])
            elif (name, key[0], key[1], key[2], key[3], key[4]) in quiet and key[6] == "":
                verdicts.append(f"{name}: same")
        follows = sum(1 for line in lines.values() if line["verdict"] == "follows")
        clash = any(len(values) > 1 for values in by_label.values())
        found.append(dict(zip(LABEL_FIELDS, key), recordings=len(lines), verdicts=" | ".join(verdicts),
                          by_label=" | ".join(f"{label}: {', '.join(sorted(values))}"
                                              for label, values in by_label.items()),
                          agree="no" if clash else "yes" if follows >= 2 else "one recording"))
    return found


def run(recordings, rows, leads, conditions, out_dir, options):
    value_lines, same_lines, coverage_lines, request_lines = [], [], [], []
    for name, recording in recordings:
        sets = blocks_of(name, rows, leads, options.margin)
        if sets:
            values, same, coverage, requests = study(name, recording, sets, conditions, options)
            value_lines += values
            same_lines += same
            coverage_lines += coverage
            request_lines += requests
    label_lines = labels(value_lines, same_lines)
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    decode_recording.write_table(out_dir / "block_values.csv", value_lines, VALUE_FIELDS)
    decode_recording.write_table(out_dir / "block_same.csv", same_lines, SAME_FIELDS)
    decode_recording.write_table(out_dir / "block_labels.csv", label_lines, LABEL_FIELDS)
    decode_recording.write_table(out_dir / "block_coverage.csv", coverage_lines, COVERAGE_FIELDS)
    decode_recording.write_table(out_dir / "block_requests.csv", request_lines, REQUEST_FIELDS)
    return value_lines, same_lines, label_lines


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def defaults(**changed):
    values = {"targets": [], "margin": 4.0, "readings": 2}
    values.update(changed)
    return argparse.Namespace(**values)


def self_test():
    """Run on made-up series; every value is fictitious."""
    blocks = [Block("c", 0, 100), Block("b", 100, 200), Block("a", 200, 300), Block("c", 300, 400)]
    assert judge(blocks, [[7, 7], [5, 5], [3], [7, 7]], 2) == ("follows", "returns")
    assert judge(blocks[:3], [[7, 7], [5, 5], [3, 3]], 2) == ("follows", "steps")
    assert judge(blocks[:3], [[7, 7], [5, 5], [3]], 2) == ("follows", "single")
    assert judge(blocks, [[7], [8], [9], [10]], 2) == ("mixes", "")
    assert judge(blocks, [[7, 7], [7], [], [7]], 2) == ("same", "")
    assert judge(blocks, [[7, 8], [7], [], [7]], 2) == ("moves", "")
    assert judge(blocks, [[7, 7], [], [], []], 2) == ("", "")
    assert judge(blocks, [[7, 7], [7], [5], [7]], 2) == ("follows", "returns")
    assert apart_text(blocks, [[7], [5], [5], [7]]) == "c / b = a"
    assert abs(spread(blocks[:2], [[10, 12], [20, 22]]) - 10 / math.sqrt(2)) < 1e-9
    assert spread(blocks[:2], [[10, 10], [20, 20]]) is None

    plan = [("c", 1000, 1200), ("b", 1200, 1320), ("a", 1320, 1500), ("d", 1500, 1700), ("c", 1700, 1900)]
    level = {"c": 30, "b": 20, "a": 10, "d": 40}
    gain = {"c": 1.0, "b": 2.0, "a": 3.0, "d": 4.0}

    def said(time):                       # the label announced at this true time
        return next(label for label, start, end in plan if start <= time < end)

    def done(time):                       # the driver acts 2 s after speaking
        return said(max(1000, time - 2))

    def swing(time):                      # made-up profile
        return 500 + 300 * math.sin(time / 17)

    def recording(name, lead, shift):
        made = decode_recording.Recording(name)

        def add(did, width, readings):
            request = decode_recording.Request(("E1", "22", did))
            for time, value in readings:
                request.times.append(time + lead)
                request.known.append(dict(enumerate(int(value).to_bytes(width, "big"))))
            made.requests[request.key] = request
        fast = [1000.3 + 1.0 * index for index in range(899)]
        slow = [1010.0 + 31.0 * index for index in range(29)]
        add("1001", 1, [(time, level[done(time)] + shift) for time in fast])              # the level itself
        add("1002", 2, [(1100.0 + 160.0 * index, 4000 + index) for index in range(5)])    # counter read once a block
        add("1003", 2, [(time, gain[done(time)] * swing(time)) for time in fast])         # measure, gain per label
        add("1004", 1, [(time, 77) for time in slow])                                     # constant
        add("1005", 1, [(time, (4 if done(time) in "ab" else 0) + index % 2)
                        for index, time in enumerate(fast)])                              # flag under a toggling bit
        add("1006", 1, [(time, 1 if 1400 <= time < 1600 else 0) for time in fast])        # something else
        add("1007", 1, [(time, 1 if swing(time) > 500 else 0) for time in fast])          # the condition of --where
        return made

    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        (folder / "blocks.csv").write_text(
            "recording;set;block;start;end;comment\n" + "".join(
                f"probe;level;{label};{events.clock(start) if index else ''};"
                f"{events.clock(end) if index < len(plan) - 1 else ''};made up\n"
                for index, (label, start, end) in enumerate(plan)), encoding="utf-8")
        (folder / "clocks.csv").write_text("recording;lead\nfirst_probe.csv;20\nsecond_probe.csv;0\n", encoding="utf-8")
        rows, leads = read_blocks(folder / "blocks.csv", folder / "clocks.csv")
        assert len(rows) == 5 and rows[0][3] is None and rows[-1][4] is None and leads["first_probe.csv"] == 20.0
        sets = blocks_of("first_probe.csv", rows, leads, 4.0)
        assert [block.label for block in sets["level"]] == ["c", "b", "a", "d", "c"]
        assert sets["level"][1].start == 1224.0 and sets["level"][1].end == 1336.0
        assert blocks_of("other.csv", rows, leads, 4.0) == {}
        recordings = [("first_probe.csv", recording("first_probe.csv", 20.0, 0)),
                      ("second_probe.csv", recording("second_probe.csv", 0.0, 0))]
        values, same, agreed = run(recordings, rows, leads, [], folder / "out", defaults())
        assert (folder / "out" / "block_labels.csv").exists()
        covered = read_rows(folder / "out" / "block_coverage.csv")
        assert [(row["block"], row["requests"]) for row in covered if row["recording"] == "first_probe.csv"] == [
            ("c", "7"), ("b", "7"), ("a", "7"), ("d", "7"), ("c", "7"), (EVERY_BLOCK, "7")], covered
        assert covered[1]["start"] == "00:20:24" and covered[1]["end"] == "00:22:16" and covered[0]["start"] == ""
        asked = {row["id"]: row for row in read_rows(folder / "out" / "block_requests.csv")
                 if row["recording"] == "first_probe.csv"}
        assert asked["1002"]["readings_by_block"] == "c: 1 | b: 1 | a: 1 | d: 1 | c: 1" and asked["1002"]["every_block"] == "yes"
        assert (asked["1002"]["same"], asked["1002"]["mixes"], asked["1001"]["follows"], asked["1003"]["moves"]) == (
            "1", "1", "1", "2"), asked

        def one(did, first=0, width=1, bit="", signed=0, name="first_probe.csv", lines=None):
            found = [line for line in (values if lines is None else lines)
                     if (line["recording"], line["id"], line["first"], line["width"], line["bit"], line["signed"])
                     == (name, did, first, width, bit, signed)]
            assert len(found) == 1, (did, first, width, bit, len(found))
            return found[0]
        told = one("1001")
        assert (told["verdict"], told["strength"], told["blocks"]) == ("follows", "returns", 5), told
        assert told["tells_apart"] == "c / b / a / d" and told["by_block"].startswith("c: 30 ("), told
        assert one("1002", 1)["verdict"] == "mixes"                  # one reading per block proves nothing
        measure = one("1003", 0, 2)
        assert measure["verdict"] == "moves" and float(measure["spread"]) > 1.5, measure
        assert [line["same_bytes"] for line in same if line["id"] == "1004"] == ["0", "0"]
        assert not [line for line in values if line["id"] == "1005" and line["bit"] == "" and line["verdict"] != "moves"]
        flag = one("1005", bit=2)
        assert (flag["verdict"], flag["tells_apart"]) == ("follows", "c = d / b = a"), flag
        assert not [line for line in values if line["id"] == "1005" and line["bit"] == 0]
        assert one("1006")["verdict"] == "moves"                     # changes inside two blocks
        both = [line for line in agreed if line["id"] == "1001"]
        assert len(both) == 1 and both[0]["agree"] == "yes" and both[0]["by_label"].startswith("c: 30 | b: 20"), both
        # without the margin, the readings taken before the driver acted make the level move inside its blocks
        loose, _, _ = run(recordings[:1], rows, leads, [], folder / "loose", defaults(margin=0.0))
        assert one("1001", lines=loose)["verdict"] == "moves"
        # two recordings that disagree on the values of the labels
        shifted = recordings[:1] + [("second_probe.csv", recording("second_probe.csv", 0.0, 1))]
        _, _, apart = run(shifted, rows, leads, [], folder / "shifted", defaults())
        assert [line["agree"] for line in apart if line["id"] == "1001"] == ["no"]
        # a condition narrows the readings compared
        conditions = [(pair_readings.Spec("E1:22:1007:0:1"), pair_readings.Expression("x==1", "x"))]
        narrowed, _, _ = run(recordings[:1], rows, leads, conditions, folder / "where", defaults())
        wide, narrow = one("1003", 0, 2), one("1003", 0, 2, lines=narrowed)
        assert narrow["readings"] < wide["readings"] and float(narrow["spread"]) > float(wide["spread"]), (wide, narrow)
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", default=[], help="directories holding the .csp sensor lists")
    parser.add_argument("--blocks", help="table of the blocks, written by hand")
    parser.add_argument("--clocks", help="table recording;lead, in seconds: the hours of the blocks are true time")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--only", nargs="*", default=[], help="keep the recordings whose name holds one of these")
    parser.add_argument("--targets", nargs="*", default=[], help="keep the requests sent to these ECUs")
    parser.add_argument("--where", nargs=2, action="append", default=[], metavar=("SERIES", "EXPRESSION"),
                        help="keep the readings taken while this series satisfies this expression of x")
    parser.add_argument("--margin", type=float, default=4.0, help="seconds left out at both ends of a block")
    parser.add_argument("--readings", type=int, default=2, help="readings per block needed for the strength `steps`")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.blocks and args.out):
        parser.error("--recordings, --lists, --blocks and --out are required")
    decode_recording.refuse_git_tree(args.out)
    rows, leads = read_blocks(args.blocks, args.clocks)
    conditions = [(pair_readings.Spec(series), pair_readings.Expression(expression, "x"))
                  for series, expression in args.where]
    args.targets = [target.upper() for target in args.targets]
    lists = inventory_recordings.load_lists(args.lists)
    formulas = {}
    recordings = [(path.name, decode_recording.load(path, lists, formulas))
                  for path in sorted(pathlib.Path(args.recordings).glob("*.csv"))
                  if (not args.only or any(part in path.name for part in args.only))
                  and any(part and part in path.name for part, *_ in rows)]
    values, same, agreed = run(recordings, rows, leads, conditions, args.out, args)
    verdicts = collections.Counter((line["verdict"], line["strength"]) for line in values)
    print(f"{len(recordings)} recordings, {len({(line['recording'], line['set']) for line in values + same})} sets, "
          f"{len(values)} field lines (" + ", ".join(f"{count} {' '.join(key).strip()}" for key, count in sorted(verdicts.items()))
          + f"), {len(same)} requests with still bytes, {len(agreed)} fields that follow the blocks somewhere")
    return 0


if __name__ == "__main__":
    sys.exit(main())
