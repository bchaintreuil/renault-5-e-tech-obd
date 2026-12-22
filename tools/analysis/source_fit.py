#!/usr/bin/env python3
"""Decode live recordings and sweep answers with the layouts open sources give, and write what comes out.

An open source that names a DID is a claim: "these bits, with this scale,
are this quantity". For an ECU whose open sources were written for another
model, the claim has to be tried before it is used. For each DID of one ECU
that a source defines, and each field of the definition, this script takes
the Car Scanner recordings that read the DID with a raw formula (the
big-endian integer of its first bytes), cuts the field out of the raw value,
applies the sign, scale and offset of the source, and writes:

    fit-<ecu>.csv             one line per DID, source and field: the length the
                              car answers against the bytes the source reads, how
                              the DID was read live, the decoded range overall and
                              per state, and what stops a comparison
    fit-<ecu>-recordings.csv  one line per DID, source, field and recording
    fit-<ecu>-claims.csv      one line per DID and source: the names the source
                              gives, the facts the script can establish, and the
                              judgement written by hand when there is one
    fit-<ecu>-sweep.csv       with `--sweep`: one line per DID, source and field,
                              decoded on the complete answers of a Pelican log
                              instead of live recordings

A sweep reads each DID once or twice with the car standing: it cannot show a
quantity moving, but it reads every DID in full, the ones never recorded
live included. A value that is impossible for a parked car, or bits set
where the source describes none, rule a layout out just the same. With
`--sweep` the recordings become optional, and so does `--pids`: without it
the inventory is the sweep itself (every DID with a complete answer, with
the length of that answer), which is how an ECU outside the published
inventory is handled.

Columns of the first table:

    length_bytes, source_bytes, length_check
                     as in open_sources.py: `equal`, `shorter`, `longer`
    live_recordings, live_readings, bytes_read
                     recordings that read the DID with a raw formula, and how
                     many bytes of the answer that formula keeps
    decoded          `yes`, or why not: `never read live`, `no raw formula`
                     (the recordings only hold the result of another formula),
                     `field beyond the bytes read`, `no layout` (the source
                     gives an equation the script cannot cut into bits)
    raw_distinct     most distinct raw values of the DID in one recording
    field_distinct   most distinct values of this field in one recording
    decoded_min, decoded_max, unit
                     with the scale and offset of the source (raw field value
                     for states and equations)
    by_state         decoded range per state, with the number of recordings
    outside_range    `yes` when the source states a minimum or a maximum and
                     the decoded values leave it
    bits_outside     `yes` when live values set bits that no field of this
                     source covers: the answer holds something the source
                     does not describe, so its layout is another one
    unlisted_state   `yes` when the source lists the states of the field and
                     a value read is not one of them (left empty when the
                     list was cut short in the sources table)
    raw_values       the most frequent raw values of the DID, in hexadecimal

Columns of the sweep table that the first one does not have:

    sweep_readings, sweep_payloads
                     complete answers to the DID in the log, and how many
                     distinct ones (masked answers are left out)
    decoded_values   the field decoded on each distinct answer, most frequent
                     first; with the name of the state when the source lists
                     its states; text for a string field
    payloads         the distinct answers, in hexadecimal

The script judges nothing. A decoded value in a plausible range proves
nothing either; a value outside any possible range, or a field that never
moves where the quantity must move, does rule a claim out. The third table
only states facts, in its `facts` column:

    no layout                  the source gives no bit layout
    source reads fewer bytes, source reads more bytes
                               the answer of the car has another length
    never read live, no raw formula
                               nothing to decode
    bits outside the layout    live values set bits the source does not describe
    outside the stated range   a decoded value leaves the range of the source
    never moved                the raw value is the same in every recording read
    fields never moved         the raw value moves, no field of the source does
    moved                      at least one field of the source moves
    moved, no field decoded    the raw value moves, and no field of the source
                               fits in the bytes the recordings kept
    state not listed           the source lists the states of a field, and a
                               value read is not in the list
    sweep: bits outside the layout, sweep: outside the stated range,
    sweep: state not listed    the same findings on the answers of the sweep

The judgement is written by hand in a table given with `--judgements`
(`did`, `source`, `judgement`, `reason`): `compatible`, `incompatible` or
`not testable`. A line without a source applies to every source of the DID;
a line with one wins over it. `--note PREFIX=TEXT` copies a caution to the
`note` column of every source whose name starts with the prefix, for
example the rule that forbids carrying the names of one model to another.

States come from an optional table written by hand (`recording`, `state`):
a label per recording such as `parked`, `road`, `ac charge`. Without it each
recording is its own state.

Usage:

    python3 tools/analysis/source_fit.py --ecu DA --fields <sources-da-fields.csv> \
        --pids data/pids-29bit.csv --recordings <dir> --lists <dir> [<dir> ...] \
        [--sweep <pelican_readings.csv>] [--states <states.csv>] [--judgements <judgements.csv>] \
        [--note PREFIX=TEXT ...] --out <dir outside the repository>
    python3 tools/analysis/source_fit.py --ecu 763 --fields <sources-11bit-fields.csv> \
        --sweep <pelican_readings.csv> --out <dir outside the repository>
    python3 tools/analysis/source_fit.py --self-test

`--fields` is written by open_sources.py, `--sweep` by pelican_dids.py with
`--readings`. The tables hold values read on a car: the script refuses to
write inside a git work tree.
Standard library only.
"""
import argparse
import collections
import csv
import json
import math
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)

FIELDS = ["ecu", "did", "source", "field", "name", "unit", "bit_start", "bit_length", "kind", "scale", "offset",
          "length_bytes", "source_bytes", "length_check", "live_recordings", "live_readings", "bytes_read",
          "decoded", "raw_distinct", "field_distinct", "decoded_min", "decoded_max", "by_state", "outside_range",
          "bits_outside", "unlisted_state", "raw_values", "flags"]
CLAIM_FIELDS = ["ecu", "did", "source", "names", "fields", "length_bytes", "source_bytes", "length_check",
                "live_recordings", "live_readings", "decoded_fields", "ranges", "sweep_readings", "sweep_values",
                "facts", "judgement", "reason", "note"]
SWEEP_FIELDS = ["ecu", "did", "source", "field", "name", "unit", "bit_start", "bit_length", "kind", "scale", "offset",
                "length_bytes", "source_bytes", "length_check", "sweep_readings", "sweep_payloads", "decoded",
                "decoded_values", "decoded_min", "decoded_max", "outside_range", "bits_outside", "unlisted_state",
                "payloads", "flags"]
JUDGEMENTS = ("compatible", "incompatible", "not testable")
RECORDING_FIELDS = ["ecu", "did", "source", "field", "name", "recording", "state", "readings", "raw_distinct",
                    "field_distinct", "decoded_min", "decoded_max", "most_frequent", "share_most_frequent"]


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def shown(value):
    """A decoded value without float noise."""
    if value is None:
        return ""
    return str(int(value)) if value == int(value) and abs(value) < 1e15 else f"{value:.6g}"


def cut(raw, width, start, length, signed):
    """The field of `length` bits that starts at bit `start` of a big-endian value of `width` bytes."""
    value = (raw >> (8 * width - start - length)) & ((1 << length) - 1)
    if signed and value >= 1 << (length - 1):
        value -= 1 << length
    return value


def load_sweep(path, ecu):
    """{did: [(payload bytes, readings), ...]}: the distinct complete answers of `ecu` to service 22 in a
    Pelican readings table, most frequent first. Masked answers are left out."""
    counts = collections.defaultdict(collections.Counter)
    for row in read(path):
        payload = row["payload"].strip()
        if row["ecu"].upper() != ecu or row["service"] != "22" or row["complete"] != "yes":
            continue
        if not payload or len(payload) % 2 or any(letter not in "0123456789ABCDEFabcdef" for letter in payload):
            continue
        counts[row["id"].upper()][bytes.fromhex(payload)] += 1
    return {did: seen.most_common() for did, seen in counts.items()}


def state_names(text):
    """{'2': 'Fully applied'} from '0:Applied;2:Fully applied'."""
    pairs = (item.split(":", 1) for item in (text or "").split(";") if ":" in item)
    return {key.strip(): label.strip() for key, label in pairs}


def cut_short(text):
    """True when the list of states was too long for its cell (open_sources.py ends it with `...`): a state may be missing."""
    return (text or "").rstrip().endswith("...")


def on_sweep(row, payloads, covered, length):
    """The columns of one field decoded on the distinct answers of a sweep."""
    line = {"sweep_readings": sum(count for _, count in payloads), "sweep_payloads": len(payloads), "decoded_values": "",
            "decoded_min": "", "decoded_max": "", "outside_range": "", "bits_outside": "", "unlisted_state": "",
            "payloads": " ".join(payload.hex().upper()[:64] for payload, _ in payloads[:4])}
    if not payloads:
        return dict(line, decoded="not in the sweep")
    if row["bit_start"] == "" or row["bit_length"] == "":
        return dict(line, decoded="no layout")
    start, size = int(row["bit_start"]), int(row["bit_length"])
    numeric = row["kind"] in ("signed", "unsigned") and row["scale"] != ""
    scale, offset = (float(row["scale"]), float(row["offset"] or 0)) if numeric else (1.0, 0.0)
    names, texts, numbers, stray, unlisted = state_names(row.get("states")), [], [], False, False
    closed = bool(names) and not cut_short(row.get("states"))
    for payload, _ in payloads:
        width, raw = len(payload), int.from_bytes(payload, "big")
        mask = (covered >> (8 * (length - width))) if length >= width else covered << (8 * (width - length))
        stray = stray or bool(raw & ~mask & ((1 << 8 * width) - 1))
        if start + size > 8 * width:
            continue
        value = cut(raw, width, start, size, row["kind"] == "signed")
        if row["kind"] == "string" and start % 8 == 0 and size % 8 == 0:
            piece = payload[start // 8:(start + size) // 8]
            text = piece.decode("ascii") if all(32 <= byte < 127 for byte in piece) else piece.hex().upper()
        elif numeric:
            numbers.append(value * scale + offset)
            text = shown(numbers[-1])
        else:
            text = f"{value:0{math.ceil(size / 4)}X}"
        label = names.get(str(value))
        unlisted = unlisted or (closed and label is None)
        texts.append(f"{text} ({label})" if label else text)
    if not texts:
        return dict(line, decoded="field beyond the answer", bits_outside="yes" if stray else "no")
    limits = [(row.get("minimum", ""), min(numbers, default=None), lambda bound, value: value < bound),
              (row.get("maximum", ""), max(numbers, default=None), lambda bound, value: value > bound)]
    outside = any(bound != "" and value is not None and breaks(float(bound), value) for bound, value, breaks in limits)
    return dict(line, decoded="yes", decoded_values=" | ".join(list(dict.fromkeys(texts))[:6]),
                decoded_min=shown(min(numbers)) if numbers else "", decoded_max=shown(max(numbers)) if numbers else "",
                outside_range="yes" if outside else "", bits_outside="yes" if stray else "no",
                unlisted_state=("yes" if unlisted else "no") if closed else "")


def load_raw(recordings_dir, list_dirs, ecu):
    """{recording: {did: (bytes read, [raw integers in time order])}} and {did: formulas} for the others.

    Only sensors whose formula is the plain big-endian integer of the first bytes are kept. When a
    recording reads a DID with several such sensors, the one that keeps the most bytes wins.
    """
    lists = inventory_recordings.load_lists(list_dirs)
    raw, other = {}, collections.defaultdict(set)
    for path in sorted(pathlib.Path(recordings_dir).glob("*.csv")):
        series = collections.defaultdict(list)
        for _, name, value, _ in inventory_recordings.read_recording(path):
            series[name].append(value)
        overlap = {name: len(set(series) & set(sensors)) for name, sensors in lists.items()}
        best = max(overlap, key=lambda name: (overlap[name], -len(lists[name])), default="")
        kept = {}
        for name, values in series.items():
            definition = lists[best].get(name) if best else None
            if definition is None:
                definition = next((sensors[name] for sensors in lists.values() if name in sensors), None)
            if definition is None or definition["target"] != ecu or definition["service"] != "22":
                continue
            if not definition["raw_bytes"]:
                other[definition["id"]].add(definition["formula"])
                continue
            numbers = [inventory_recordings.number(value) for value in values]
            integers = [int(number) for number in numbers if number is not None and number == int(number)]
            if integers and (definition["id"] not in kept or kept[definition["id"]][0] < definition["raw_bytes"]):
                kept[definition["id"]] = (definition["raw_bytes"], integers)
        raw[path.name] = kept
    return raw, other


def facts_of(lines):
    """What the script can state about the fields one source gives for one DID."""
    first, facts = lines[0], []
    if first["length_check"] == "":
        facts.append("no layout")
    elif first["length_check"] != "equal":
        facts.append("source reads fewer bytes" if first["length_check"] == "shorter" else "source reads more bytes")
    if not first["live_recordings"]:
        facts.append("no raw formula" if first["decoded"].startswith("no raw formula") else "never read live")
        return facts
    if first["bits_outside"] == "yes":
        facts.append("bits outside the layout")
    if any(line["outside_range"] for line in lines):
        facts.append("outside the stated range")
    if any(line.get("unlisted_state") == "yes" for line in lines):
        facts.append("state not listed")
    decoded = [line for line in lines if line["decoded"] == "yes"]
    if first["raw_distinct"] == 1:
        facts.append("never moved")
    elif decoded and all(line["field_distinct"] == 1 for line in decoded):
        facts.append("fields never moved")
    else:
        facts.append("moved" if decoded else "moved, no field decoded")
    return facts


def load_judgements(path):
    """{(did, source or ""): (judgement, reason)} from the table written by hand."""
    judged = {}
    for number, row in enumerate(read(path), start=2):
        key = (row["did"].strip().upper(), row.get("source", "").strip())
        if row["judgement"].strip() not in JUDGEMENTS:
            raise SystemExit(f"{path}, line {number}: judgement must be one of {', '.join(JUDGEMENTS)}")
        if key in judged:
            raise SystemExit(f"{path}, line {number}: {key[0]} {key[1]} is judged twice")
        judged[key] = (row["judgement"].strip(), row.get("reason", "").strip())
    return judged


def claims(summary, judged, notes, swept=()):
    """One line per DID and source, and the judgement lines that matched nothing."""
    grouped, static = collections.defaultdict(list), collections.defaultdict(list)
    for line in summary:
        grouped[(line["did"], line["source"])].append(line)
    for line in swept:
        static[(line["did"], line["source"])].append(line)
    rows, used = [], set()
    for (did, source), lines in sorted(grouped.items()):
        first = lines[0]
        still = static.get((did, source), [])
        facts = facts_of(lines)
        if any(line["bits_outside"] == "yes" for line in still):
            facts.append("sweep: bits outside the layout")
        if any(line["outside_range"] for line in still):
            facts.append("sweep: outside the stated range")
        if any(line["unlisted_state"] == "yes" for line in still):
            facts.append("sweep: state not listed")
        values = [f"{line['name'] or line['field']}: {line['decoded_values']}" + (f" {line['unit']}" if line["unit"] else "")
                  for line in still if line["decoded"] == "yes"]
        names = list(dict.fromkeys(line["name"] for line in lines if line["name"]))
        decoded = [line for line in lines if line["decoded"] == "yes"]
        ranges = [f"{line['name'] or line['field']}: {line['decoded_min']} to {line['decoded_max']}"
                  + (f" {line['unit']}" if line["unit"] else "") for line in decoded]
        key = (did, source) if (did, source) in judged else (did, "")
        judgement, reason = judged.get(key, ("", ""))
        used.add(key)
        rows.append({"ecu": first["ecu"], "did": did, "source": source, "names": " | ".join(names), "fields": len(lines),
                     "length_bytes": first["length_bytes"], "source_bytes": first["source_bytes"],
                     "length_check": first["length_check"], "live_recordings": first["live_recordings"],
                     "live_readings": first["live_readings"], "decoded_fields": len(decoded),
                     "ranges": "; ".join(ranges), "sweep_readings": still[0]["sweep_readings"] if still else "",
                     "sweep_values": "; ".join(values)[:400], "facts": "; ".join(facts), "judgement": judgement,
                     "reason": reason, "note": " ".join(text for prefix, text in notes if source.startswith(prefix))})
    return rows, sorted(set(judged) - used)


def run(ecu, fields_path, pids_path, recordings_dir, list_dirs, out_dir, states_path=None, judgements_path=None,
        notes=(), sweep_path=None):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecu = ecu.upper()
    sweep = load_sweep(sweep_path, ecu) if sweep_path else {}
    if pids_path:
        lengths = {row["did"].upper(): int(row["length_bytes"]) for row in read(pids_path) if row["ecu"].upper() == ecu}
    else:   # no inventory table: every DID with a complete answer in the sweep, with the length of that answer
        lengths = {did: len(payloads[0][0]) for did, payloads in sweep.items()}
    states = {row["recording"]: row["state"] for row in read(states_path)} if states_path else {}
    raw, other = load_raw(recordings_dir, list_dirs or [], ecu) if recordings_dir else ({}, {})

    definitions = collections.defaultdict(list)
    for row in read(fields_path):
        if row["ecu"].upper() == ecu and row["service"] == "22" and row["did"].upper() in lengths:
            definitions[(row["did"].upper(), row["source"])].append(row)

    summary, details, swept = [], [], []
    for (did, source), rows in sorted(definitions.items()):
        ends = [int(r["bit_start"]) + int(r["bit_length"]) for r in rows if r["bit_start"] != "" and r["bit_length"] != ""]
        source_bytes = math.ceil(max(ends) / 8) if ends else ""
        length = lengths[did]
        check = "" if not ends else "equal" if source_bytes == length else "shorter" if source_bytes < length else "longer"
        readings = {name: kept[did] for name, kept in raw.items() if did in kept}
        covered = 0  # bits of the whole answer that a field of this source covers, first bit = highest
        for r in rows:
            if r["bit_start"] != "" and r["bit_length"] != "":
                covered |= ((1 << int(r["bit_length"])) - 1) << max(8 * length - int(r["bit_start"]) - int(r["bit_length"]), 0)
        stray = "" if not ends or not readings else "no"
        seen = collections.Counter()
        for width, values in readings.values():
            seen.update(f"{value:0{2 * width}X}" for value in values)
            mask = (covered >> (8 * (length - width))) if length >= width else covered << (8 * (width - length))
            if ends and any(value & ~mask & ((1 << 8 * width) - 1) for value in values):
                stray = "yes"
        common = " ".join(value for value, _ in seen.most_common(6))
        for row in rows if sweep_path else ():
            line = {key: row.get(key, "") for key in ("source", "field", "name", "unit", "bit_start", "bit_length",
                                                         "kind", "scale", "offset", "flags")}
            line.update(ecu=ecu, did=did, length_bytes=length, source_bytes=source_bytes, length_check=check)
            swept.append(dict(line, **on_sweep(row, sweep.get(did, []), covered, length)))
        for row in rows:
            line = {key: row.get(key, "") for key in ("source", "field", "name", "unit", "bit_start", "bit_length",
                                                         "kind", "scale", "offset", "flags")}
            line.update(ecu=ecu, did=did, length_bytes=length, source_bytes=source_bytes, length_check=check,
                        live_recordings=len(readings), live_readings=sum(len(values) for _, values in readings.values()),
                        bytes_read=max((width for width, _ in readings.values()), default=""),
                        raw_distinct=max((len(set(values)) for _, values in readings.values()), default=""),
                        field_distinct="", decoded_min="", decoded_max="", by_state="", outside_range="",
                        bits_outside=stray, unlisted_state="", raw_values=common)
            if not readings:
                line["decoded"] = "no raw formula: " + " | ".join(sorted(other[did])) if did in other else "never read live"
                summary.append(line)
                continue
            if row["bit_start"] == "" or row["bit_length"] == "":
                line["decoded"] = "no layout"
                summary.append(line)
                continue
            start, size = int(row["bit_start"]), int(row["bit_length"])
            numeric = row["kind"] in ("signed", "unsigned") and row["scale"] != ""
            scale, offset = (float(row["scale"]), float(row["offset"] or 0)) if numeric else (1.0, 0.0)
            per_state, low, high, most = collections.defaultdict(list), None, None, 0
            listed, strangers = ({} if cut_short(row.get("states")) else state_names(row.get("states"))), False
            for name, (width, values) in sorted(readings.items()):
                if start + size > 8 * width:
                    continue
                pieces = [cut(value, width, start, size, row["kind"] == "signed") for value in values]
                strangers = strangers or (bool(listed) and any(str(piece) not in listed for piece in set(pieces)))
                decoded = [piece * scale + offset for piece in pieces]
                counts = collections.Counter(decoded)
                value, times = counts.most_common(1)[0]
                state = states.get(name, name)
                per_state[state].append((min(decoded), max(decoded)))
                low = min(decoded) if low is None else min(low, min(decoded))
                high = max(decoded) if high is None else max(high, max(decoded))
                most = max(most, len(counts))
                details.append({"ecu": ecu, "did": did, "source": source, "field": row["field"], "name": row["name"],
                                "recording": name, "state": state, "readings": len(decoded),
                                "raw_distinct": len(set(values)), "field_distinct": len(counts),
                                "decoded_min": shown(min(decoded)), "decoded_max": shown(max(decoded)),
                                "most_frequent": shown(value), "share_most_frequent": f"{times / len(decoded):.2f}"})
            if low is None:
                line["decoded"] = "field beyond the bytes read"
                summary.append(line)
                continue
            limits = [(row.get("minimum", ""), low, lambda bound, value: value < bound),
                      (row.get("maximum", ""), high, lambda bound, value: value > bound)]
            outside = any(bound != "" and breaks(float(bound), value) for bound, value, breaks in limits)
            line.update(decoded="yes", field_distinct=most, decoded_min=shown(low), decoded_max=shown(high),
                        outside_range="yes" if outside else "",
                        unlisted_state=("yes" if strangers else "no") if listed else "",
                        by_state="; ".join(f"{state}: {shown(min(a for a, _ in spans))} to {shown(max(b for _, b in spans))}"
                                           f" ({len(spans)})" for state, spans in sorted(per_state.items())))
            summary.append(line)

    by_source, unmatched = claims(summary, load_judgements(judgements_path) if judgements_path else {}, notes, swept)
    for did, source in unmatched:
        print(f"judgement without a claim: {did} {source}".rstrip(), file=sys.stderr)
    tables = [(f"fit-{ecu.lower()}.csv", summary, FIELDS), (f"fit-{ecu.lower()}-recordings.csv", details, RECORDING_FIELDS),
              (f"fit-{ecu.lower()}-claims.csv", by_source, CLAIM_FIELDS)]
    if sweep_path:
        tables.append((f"fit-{ecu.lower()}-sweep.csv", swept, SWEEP_FIELDS))
    for name, rows, columns in tables:
        with open(out_dir / name, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns)
            writer.writeheader()
            writer.writerows(rows)
    return summary, details, by_source


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on a made-up list, recordings and source fields; every value is fictitious."""
    assert cut(0x1234, 2, 0, 16, False) == 0x1234 and cut(0x1234, 2, 4, 4, False) == 2 and cut(0x12FF, 2, 8, 8, True) == -1
    assert cut(0x800000, 3, 0, 1, False) == 1 and shown(2.50) == "2.5" and shown(3.0) == "3" and shown(None) == ""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "one [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "one short [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A", "SkipCycles": 0},
            {"NM": "two [2222]", "HDR": "DADAF1", "CMD": "222222", "FR": "A", "SkipCycles": 0},
            {"NM": "three [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "(A*256+B)/100", "SkipCycles": 0},
            {"NM": "other ecu [1111]", "HDR": "DADBF1", "CMD": "221111", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "five [5555]", "HDR": "DADAF1", "CMD": "225555", "FR": "A", "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8")
        for name, values in (("parked.csv", [1000, 1000, 1000]), ("road.csv", [1000, 4000, 9000])):
            lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
            for index, value in enumerate(values):
                lines.append(f'"{100 + index}.0";"one [1111]";"{value}";"";"0";"0";')
                lines.append(f'"{100 + index}.2";"one short [1111]";"{value >> 8}";"";"0";"0";')
                lines.append(f'"{100 + index}.4";"two [2222]";"{200 + index}";"";"0";"0";')
                lines.append(f'"{100 + index}.6";"three [3333]";"12.5";"";"0";"0";')
                lines.append(f'"{100 + index}.8";"other ecu [1111]";"7";"";"0";"0";')
                lines.append(f'"{100 + index}.9";"five [5555]";"{58 + index}";"";"0";"0";')
            (tmp / "rec" / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        (tmp / "pids.csv").write_text("ecu,did,length_bytes\nDA,1111,2\nDA,2222,4\nDA,3333,2\nDA,4444,1\nDA,5555,1\n"
                                      "DA,6666,3\nDB,1111,2\n")
        (tmp / "sweep.csv").write_text(
            "log,timestamp,utc,source,ecu,service,id,complete,payload\n"
            "made,1,,3,DA,22,1111,yes,03E8\nmade,2,,3,DA,22,1111,yes,03E8\nmade,3,,3,DA,22,1111,yes,2328\n"
            "made,4,,3,DA,22,2222,yes,C8010200\nmade,5,,3,DA,22,4444,yes,(masked)\nmade,6,,3,DA,22,5555,,3A\n"
            "made,7,,3,DA,22,6666,yes,414243\nmade,8,,3,DB,22,1111,yes,FFFF\nmade,9,,3,DA,01,0D,yes,00\n")
        (tmp / "states.csv").write_text("recording,state\nparked.csv,parked\nroad.csv,road\n")
        header = ("source,ecu,service,did,field,name,bit_start,bit_length,kind,scale,offset,unit,minimum,maximum,flags,"
                  "as_written,in_inventory,states\n")
        (tmp / "fields.csv").write_text(
            header
            + "made-up,DA,22,1111,a,Speed,0,16,unsigned,0.01,0,km/h,0,60,,x,yes\n"
            + "made-up,DA,22,1111,b,Low nibble,12,4,states,,,,,,,x,yes,8:Eight;1:One\n"
            + "other,DA,22,1111,c,Level,0,32,unsigned,1,0,,,,,x,yes\n"
            + "made-up,DA,22,2222,d,Second byte,8,8,unsigned,1,0,,,,,x,yes\n"
            + "made-up,DA,22,2222,e,First byte,0,8,signed,1,-40,C,,,,x,yes\n"
            + "made-up,DA,22,3333,f,Scaled,0,16,unsigned,1,0,,,,,x,yes\n"
            + "made-up,DA,22,4444,g,Never,0,8,unsigned,1,0,,,,,x,yes\n"
            + "made-up,DA,22,4444,h,Written out,,,equation,,,,,,,A+B,yes\n"
            + "made-up,DA,22,5555,k,Flag in the last bit,7,1,unsigned,1,0,,,,,x,yes\n"
            + "made-up,DA,22,6666,l,Name,0,24,string,1,0,,,,,x,yes\n"
            + "made-up,DA,22,6666,m,Beyond,24,8,unsigned,1,0,,,,,x,yes\n"
            + "made-up,DA,22,9999,i,Not answered,0,8,unsigned,1,0,,,,,x,no\n"
            + "made-up,DB,22,1111,j,Other ECU,0,16,unsigned,1,0,,,,,x,yes\n")
        (tmp / "judged.csv").write_text("did,source,judgement,reason\n1111,,incompatible,leaves the range\n"
                                        "1111,other,not testable,reads more than the answer\n2222,,compatible,\n"
                                        "7777,,compatible,no such claim\n")
        summary, details, by_source = run("da", tmp / "fields.csv", tmp / "pids.csv", tmp / "rec", [tmp / "lists"],
                                          tmp / "out", tmp / "states.csv", tmp / "judged.csv",
                                          [("made", "written for another model.")])
        by = {(row["did"], row["field"]): row for row in summary}
        assert sorted(by) == [("1111", "a"), ("1111", "b"), ("1111", "c"), ("2222", "d"), ("2222", "e"), ("3333", "f"),
                              ("4444", "g"), ("4444", "h"), ("5555", "k"), ("6666", "l"), ("6666", "m")], sorted(by)
        assert not (tmp / "out" / "fit-da-sweep.csv").exists()
        speed = by[("1111", "a")]
        assert (speed["length_check"], speed["live_recordings"], speed["live_readings"], speed["bytes_read"]) == ("equal", 2, 6, 2)
        assert (speed["decoded"], speed["decoded_min"], speed["decoded_max"], speed["field_distinct"]) == ("yes", "10", "90", 3)
        assert speed["by_state"] == "parked: 10 to 10 (1); road: 10 to 90 (1)" and speed["outside_range"] == "yes", speed
        assert by[("1111", "b")]["decoded_min"] == "0" and by[("1111", "b")]["decoded_max"] == "8"  # 0x3E8, 0xFA0, 0x2328
        assert speed["bits_outside"] == "no" and speed["raw_values"].split()[0] == "03E8", speed
        assert by[("2222", "e")]["bits_outside"] == "no" and by[("4444", "g")]["bits_outside"] == ""
        assert by[("5555", "k")]["bits_outside"] == "yes" and by[("5555", "k")]["decoded_max"] == "1", by[("5555", "k")]
        assert by[("1111", "c")]["decoded"] == "field beyond the bytes read" and by[("1111", "c")]["length_check"] == "longer"
        assert by[("2222", "d")]["decoded"] == "field beyond the bytes read" and by[("2222", "d")]["length_check"] == "shorter"
        assert by[("2222", "e")]["decoded_min"] == "-96" and by[("2222", "e")]["decoded_max"] == "-94"  # 200 to 202, signed
        assert by[("3333", "f")]["decoded"] == "no raw formula: (A*256+B)/100" and by[("4444", "g")]["decoded"] == "never read live"
        assert by[("4444", "h")]["decoded"] == "never read live" and len(details) == 8, len(details)
        one = next(row for row in details if row["field"] == "a" and row["recording"] == "parked.csv")
        assert (one["state"], one["readings"], one["field_distinct"], one["share_most_frequent"]) == ("parked", 3, 1, "1.00")
        claim = {(row["did"], row["source"]): row for row in by_source}
        assert sorted(claim) == [("1111", "made-up"), ("1111", "other"), ("2222", "made-up"), ("3333", "made-up"),
                                 ("4444", "made-up"), ("5555", "made-up"), ("6666", "made-up")], sorted(claim)
        assert claim[("1111", "made-up")]["sweep_readings"] == "" and claim[("1111", "made-up")]["sweep_values"] == ""
        one = claim[("1111", "made-up")]
        assert (one["names"], one["fields"], one["decoded_fields"]) == ("Speed | Low nibble", 2, 2), one
        assert one["facts"] == "outside the stated range; state not listed; moved" and one["judgement"] == "incompatible", one
        assert one["ranges"] == "Speed: 10 to 90 km/h; Low nibble: 0 to 8" and one["note"] == "written for another model."
        assert claim[("1111", "other")]["facts"] == "source reads more bytes; moved, no field decoded"
        assert claim[("1111", "other")]["judgement"] == "not testable" and claim[("1111", "other")]["note"] == ""
        assert claim[("2222", "made-up")]["facts"] == "source reads fewer bytes; moved"
        assert claim[("2222", "made-up")]["judgement"] == "compatible" and claim[("3333", "made-up")]["judgement"] == ""
        assert claim[("3333", "made-up")]["facts"] == "no raw formula" and claim[("4444", "made-up")]["facts"] == "never read live"
        assert claim[("5555", "made-up")]["facts"] == "bits outside the layout; moved"
        assert facts_of([dict(by[("1111", "a")], raw_distinct=1, outside_range="")]) == ["never moved"]
        assert facts_of([dict(by[("1111", "a")], field_distinct=1, outside_range="")]) == ["fields never moved"]
        assert facts_of([dict(by[("4444", "h")], length_check="")]) == ["no layout", "never read live"]
        for text in ("did,source,judgement,reason\n1111,,maybe,\n", "did,source,judgement,reason\n1111,,compatible,\n1111,,compatible,\n"):
            (tmp / "bad.csv").write_text(text)
            try:
                load_judgements(tmp / "bad.csv")
            except SystemExit:
                pass
            else:
                raise AssertionError("a judgement table with a mistake was accepted")
        summary, details, by_source = run("DA", tmp / "fields.csv", tmp / "pids.csv", tmp / "rec", [tmp / "lists"], tmp / "out2")
        assert {row["state"] for row in details} == {"parked.csv", "road.csv"}
        assert all(row["judgement"] == "" and row["note"] == "" for row in by_source)

        # The answers of a sweep, with the recordings and then alone, the sweep being the inventory.
        assert load_sweep(tmp / "sweep.csv", "DA")["1111"] == [(b"\x03\xe8", 2), (b"\x23\x28", 1)]
        assert state_names("0:Off;2: Fully on") == {"0": "Off", "2": "Fully on"} and state_names(None) == {}
        summary, details, by_source = run("DA", tmp / "fields.csv", tmp / "pids.csv", tmp / "rec", [tmp / "lists"], tmp / "out3",
                                          sweep_path=tmp / "sweep.csv")
        with open(tmp / "out3" / "fit-da-sweep.csv", newline="", encoding="utf-8") as handle:
            still = {(row["did"], row["field"]): row for row in csv.DictReader(handle)}
        assert len(still) == len(summary) and still[("1111", "a")]["decoded_values"] == "10 | 90", still[("1111", "a")]
        assert (still[("1111", "a")]["sweep_readings"], still[("1111", "a")]["sweep_payloads"]) == ("3", "2")
        assert still[("1111", "a")]["outside_range"] == "yes" and still[("1111", "a")]["payloads"] == "03E8 2328"
        assert still[("1111", "b")]["decoded_values"] == "8 (Eight)" and still[("1111", "b")]["decoded_min"] == ""
        assert still[("1111", "b")]["unlisted_state"] == "no" and still[("1111", "a")]["unlisted_state"] == ""
        assert state_names("0:Off;8:Made up") == {"0": "Off", "8": "Made up"} and cut_short("0:Off;...") and not cut_short("0:Off")
        assert by[("1111", "b")]["unlisted_state"] == "yes" and by[("1111", "a")]["unlisted_state"] == ""  # live: 8, 0 and 8
        assert still[("1111", "c")]["decoded"] == "field beyond the answer" and still[("2222", "e")]["decoded_values"] == "-96"
        assert still[("2222", "d")]["decoded_values"] == "1" and still[("2222", "d")]["bits_outside"] == "yes"
        assert still[("4444", "g")]["decoded"] == "not in the sweep" and still[("5555", "k")]["decoded"] == "not in the sweep"
        assert still[("4444", "h")]["decoded"] == "not in the sweep" and still[("3333", "f")]["sweep_readings"] == "0"
        assert still[("6666", "l")]["decoded_values"] == "ABC" and still[("6666", "m")]["decoded"] == "field beyond the answer"
        claim = {(row["did"], row["source"]): row for row in by_source}
        assert claim[("1111", "made-up")]["facts"] == ("outside the stated range; state not listed; moved; "
                                                       "sweep: outside the stated range")
        assert claim[("1111", "made-up")]["sweep_values"] == "Speed: 10 | 90 km/h; Low nibble: 8 (Eight)"
        assert claim[("2222", "made-up")]["facts"] == "source reads fewer bytes; moved; sweep: bits outside the layout"
        assert claim[("6666", "made-up")]["facts"] == "source reads more bytes; never read live"
        assert claim[("6666", "made-up")]["sweep_readings"] == 1 and claim[("6666", "made-up")]["sweep_values"] == "Name: ABC"
        summary, details, by_source = run("DA", tmp / "fields.csv", None, None, None, tmp / "out4", sweep_path=tmp / "sweep.csv")
        assert sorted({row["did"] for row in summary}) == ["1111", "2222", "6666"] and details == []
        assert all(row["decoded"] == "never read live" for row in summary)
        assert {row["did"]: row["length_bytes"] for row in summary} == {"1111": 2, "2222": 4, "6666": 3}
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--ecu", help="ECU to decode, for example DA")
    parser.add_argument("--fields", help="sources-<ecus>-fields.csv written by open_sources.py")
    parser.add_argument("--pids", help="data/pids-29bit.csv, or any table with ecu, did, length_bytes; "
                                       "without it, the DIDs answered in the sweep")
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--sweep", help="pelican_readings.csv written by pelican_dids.py --readings: also decode its answers")
    parser.add_argument("--states", help="optional table written by hand: recording, state")
    parser.add_argument("--judgements", help="optional table written by hand: did, source, judgement, reason")
    parser.add_argument("--note", nargs="*", default=[], metavar="PREFIX=TEXT",
                        help="caution copied to every source whose name starts with the prefix")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.ecu and args.fields and args.out):
        parser.error("--ecu, --fields and --out are required")
    if not args.sweep and not (args.pids and args.recordings and args.lists):
        parser.error("without --sweep, --pids, --recordings and --lists are required")
    if bool(args.recordings) != bool(args.lists):
        parser.error("--recordings and --lists go together")
    if any("=" not in note for note in args.note):
        parser.error("--note takes PREFIX=TEXT")
    summary, details, by_source = run(args.ecu, args.fields, args.pids, args.recordings, args.lists, args.out, args.states,
                                      args.judgements, [tuple(note.split("=", 1)) for note in args.note], args.sweep)
    decoded = sum(1 for row in summary if row["decoded"] == "yes")
    print(f"{len(summary)} fields of {len({row['did'] for row in summary})} identifiers, {decoded} decoded on live readings, "
          f"{sum(1 for row in summary if row['outside_range'])} outside the range their source states")
    judged = collections.Counter(row["judgement"] or "not judged" for row in by_source)
    print(f"{len(by_source)} claims (identifier and source): "
          + ", ".join(f"{count} {name}" for name, count in sorted(judged.items())))


if __name__ == "__main__":
    main()
