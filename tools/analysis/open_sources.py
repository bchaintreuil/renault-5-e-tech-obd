#!/usr/bin/env python3
"""Collect what open sources say about the identifiers of an ECU.

Reads local copies of public definition files (OBDb signalsets, CanZE field
lists, ABRP PID lists, WiCAN vehicle profiles), keeps the definitions that
target the ECUs asked for, and compares them with `data/pids-29bit.csv`:

    sources-<ecus>.csv          one line per DID of the inventory and per
                                source: what the source defines, or `absent`
    sources-<ecus>-fields.csv   one line per field of each definition: bits,
                                sign, scale, offset, unit, name
    sources-<ecus>-by-did.csv   one line per DID: which sources define it,
                                and whether their layouts agree
    sources-<ecus>-outside.csv  identifiers a source defines for these ECUs
                                that are not in the inventory
    sources-<ecus>-pairs.csv    one line per pair of sources: identifiers in
                                common, how many with the same layout and the
                                same names (two files that agree everywhere
                                are one source, not two)
    sources-<ecus>-evidence.csv one line per DID: `ecu`, `did` and a
                                `source_evidence` text, ready for
                                `update_status.py`

A definition is reduced to `value = raw x scale + offset` on a bit range of
the data bytes (bit 0 = first bit after the service and identifier bytes).
An equation of an ABRP list or a WiCAN profile is reduced the same way when
it is a straight line on one big-endian field, and kept as written otherwise.
`length_check` says how the bits a source reads compare with the response
length measured on the car: `equal`, `shorter` (the source reads only the
first bytes) or `longer` (the source reads past the end: another layout).
`flags` keeps what a source says about its own definition, for example the
`dbg` and `dbgfilter` marks of an OBDb command.

Usage:

    python3 tools/analysis/open_sources.py --fetch <dir outside the repository>
    python3 tools/analysis/open_sources.py --sources <dir> --pids data/pids-29bit.csv \
        --ecus DB DC --out <dir outside the repository>
    python3 tools/analysis/open_sources.py --self-test

`--fetch` downloads the files listed in SOURCES, one folder per source, and
writes `manifest.csv` (address, size, SHA-256, day of the copy). The copies
are other people's work under their own licences: keep them out of the
repository. Before you ship a tool built on OBDb data, OBDb asks you to get
in touch (see AGENTS.md).
Standard library only.
"""
import argparse
import ast
import csv
import datetime
import hashlib
import json
import math
import operator
import pathlib
import re
import subprocess
import tempfile
import urllib.request

RAW = "https://raw.githubusercontent.com/"
# (source name, kind, address). The name is also the folder of the local copy.
SOURCES = [
    ("obdb-r5", "obdb", RAW + "OBDb/Renault-R-5-E-Tech/main/signalsets/v3/default.json"),
    ("obdb-zoe", "obdb", RAW + "OBDb/Renault-Zoe/main/signalsets/v3/default.json"),
    ("obdb-megane-e-tech", "obdb", RAW + "OBDb/Renault-Megane-E-Tech/main/signalsets/v3/default.json"),
    ("obdb-scenic", "obdb", RAW + "OBDb/Renault-Scenic/main/signalsets/v3/default.json"),
    ("obdb-captur", "obdb", RAW + "OBDb/Renault-Captur/main/signalsets/v3/default.json"),
    ("obdb-clio", "obdb", RAW + "OBDb/Renault-Clio/main/signalsets/v3/default.json"),
    ("obdb-symbioz", "obdb", RAW + "OBDb/Renault-Symbioz/main/signalsets/v3/default.json"),
    ("obdb-dacia-spring", "obdb", RAW + "OBDb/Dacia-Spring/main/signalsets/v3/default.json"),
    ("obdb-nissan-ariya", "obdb", RAW + "OBDb/Nissan-Ariya/main/signalsets/v3/default.json"),
    ("obdb-nissan-qashqai", "obdb", RAW + "OBDb/Nissan-Qashqai/main/signalsets/v3/default.json"),
    ("canze-zoe-ph2-lbc", "canze", RAW + "fesch/CanZE/master/app/src/main/assets/ZOE_Ph2/LBC_Fields.csv"),
    ("canze-zoe-ph2-lbc2", "canze", RAW + "fesch/CanZE/master/app/src/main/assets/ZOE_Ph2/LBC2_Fields.csv"),
    ("abrp-zoe2", "abrp", RAW + "iternio/ev-obd-pids/main/renault/zoe2.json"),
    ("abrp-zoe", "abrp", RAW + "iternio/ev-obd-pids/main/renault/zoe.json"),
    ("abrp-twingo-ze", "abrp", RAW + "iternio/ev-obd-pids/main/renault/twingo_ze.json"),
    ("wican", "wican", RAW + "meatpiHQ/wican-fw/main/vehicle_profiles.json"),
]
FIELDS = ["source", "ecu", "service", "did", "field", "name", "bit_start", "bit_length", "kind", "scale",
          "offset", "unit", "minimum", "maximum", "flags", "as_written"]
OPERATORS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def number(value):
    """Write a float without noise: 0.01, 1024, 0.0009765625."""
    if value is None or value == "":
        return ""
    value = float(value)
    return str(int(value)) if value == int(value) and abs(value) < 1e15 else repr(round(value, 12))


def target_of(header):
    """Name the ECU a request header addresses: `DADB`, `DADBF1`, `18DADBF1` -> `DB`; `743` stays."""
    header = (header or "").upper().strip()
    match = re.fullmatch(r"(?:18)?DA([0-9A-F]{2})(?:F1)?", header)
    return match.group(1) if match else header


def sender_of(header):
    """Name the ECU from the identifier of its answer: `18DAF1DB` -> `DB`."""
    header = (header or "").upper().strip()
    match = re.fullmatch(r"(?:18)?DAF1([0-9A-F]{2})", header)
    return match.group(1) if match else header


def evaluate(text, names):
    """Evaluate an arithmetic expression on the given names; anything else raises ValueError."""
    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.Name) and node.id in names:
            return names[node.id]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            return -walk(node.operand) if isinstance(node.op, ast.USub) else walk(node.operand)
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](walk(node.left), walk(node.right))
        raise ValueError(text)
    try:
        return walk(ast.parse(text.strip(), mode="eval").body)
    except (SyntaxError, ZeroDivisionError, RecursionError) as error:
        raise ValueError(text) from error


def straight_line(function, width):
    """Return (scale, offset) when function(raw) is a straight line on a field of `width` bytes, else None."""
    try:
        offset = function(0)
        scale = function(1) - offset
        for raw in (255, 256, 65535, 65536, 256 ** width - 1):
            if raw < 256 ** width and not math.isclose(function(raw), offset + scale * raw, rel_tol=1e-9, abs_tol=1e-9):
                return None
    except ValueError:
        return None
    return scale, offset


def read_obdb(source, path):
    """OBDb signalset: fmt gives bix (first bit), len (bits), mul, div, add, sign; map lists states."""
    for command in json.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("commands", []):
        for service, ident in command.get("cmd", {}).items():
            flags = []
            for key in ("dbg", "dbgfilter", "filter"):
                value = command.get(key)
                if isinstance(value, dict):
                    flags.append(key + "=" + ", ".join(f"{k} {value[k]}" for k in ("to", "from", "years") if k in value))
                elif value:
                    flags.append(key)
            for signal in command.get("signals", []):
                fmt = signal.get("fmt", {})
                scale = fmt.get("mul", 1) / fmt.get("div", 1)
                written = ", ".join(f"{key}={fmt[key]}" for key in
                                    ("bix", "len", "sign", "blsb", "mul", "div", "add", "nullmin", "nullmax", "map")
                                    if key in fmt)
                kind = "states" if "map" in fmt else "signed" if fmt.get("sign") else "unsigned"
                yield {"source": source, "ecu": target_of(command.get("hdr")), "service": service, "did": ident.upper(),
                       "field": signal.get("id", ""), "name": signal.get("name", ""),
                       "bit_start": fmt.get("bix", 0), "bit_length": fmt.get("len", 0), "kind": kind, "scale": scale,
                       "offset": fmt.get("add", 0), "unit": fmt.get("unit", ""), "minimum": fmt.get("min", ""),
                       "maximum": fmt.get("max", ""), "flags": "; ".join(flags), "as_written": written[:300]}


def read_canze(source, path):
    """CanZE field list: bits count from the service byte, value = (raw - offset) x resolution."""
    kinds = {0: "unsigned", 1: "signed", 2: "string", 4: "hex string"}
    with open(path, newline="", encoding="utf-8", errors="replace") as handle:
        for row in csv.reader(handle):
            if len(row) < 12 or row[0].startswith("#"):
                continue
            request = row[8].strip().upper()
            if not re.fullmatch(r"2[12][0-9A-F]{2,4}", request) or not row[2].strip().isdigit():
                continue
            service, ident = request[:2], request[2:]
            header = 8 * (1 + len(ident) // 2)
            start, end = int(row[2]), int(row[3])
            if start < header:
                continue  # the service and identifier bytes themselves
            resolution, offset = float(row[4] or 1), float(row[5] or 0)
            options = int(row[10] or "0", 16)
            yield {"source": source, "ecu": sender_of(row[1]), "service": service, "did": ident,
                   "field": f"{start}-{end}", "name": row[11].strip(), "bit_start": start - header,
                   "bit_length": end - start + 1, "kind": kinds.get((options >> 8) & 7, "unsigned"),
                   "scale": resolution, "offset": -offset * resolution, "unit": row[7].strip(), "minimum": "",
                   "maximum": "", "flags": "",
                   "as_written": f"bits {start}-{end}, resolution {row[4]}, offset {row[5]}, options {row[10]}"}


def letters(equation):
    """Return the data bytes an ABRP or Torque equation names, by name: A is byte 0, AA byte 26."""
    found = {}
    for word in re.findall(r"(?<![A-Za-z])([A-Z]{1,2})(?![A-Za-z(])", equation):
        index = 0
        for letter in word:
            index = index * 26 + ord(letter) - 64
        found[word] = index - 1
    return found


def read_abrp(source, path):
    """ABRP list: one equation per telemetry key, on the bytes A, B, C... of the data.

    The key names an ECU; the list of commands also sets a header before each request. When the two
    differ, the definition is given for both, and `flags` says which one it is.
    """
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    sent_to, header = {}, ""
    for step in (data.get("data_commands") or {}).get("command", []):
        step = step.upper().replace(" ", "")
        if step.startswith("ATSH"):
            header = target_of(step[4:])
        elif not step.startswith("AT"):
            sent_to.setdefault(step, header)
    for key, entry in data.items():
        if not isinstance(entry, dict) or "command" not in entry or "equation" not in entry:
            continue
        command, equation = entry["command"].upper(), entry["equation"]
        used = letters(equation)
        first = min(used.values()) if used else 0
        width = max(used.values()) - first + 1 if used else 0

        def value(raw):
            data_bytes = raw.to_bytes(width, "big")
            return evaluate(equation, {name: data_bytes[index - first] for name, index in used.items()})
        line = straight_line(value, width) if used else None
        named = target_of(entry.get("ecu", ""))
        targets = [(named, "")]
        if sent_to.get(command) and sent_to[command] != named:
            targets = [(named, f"ecu named by the key; the command list sends it to {sent_to[command]}"),
                       (sent_to[command], f"ecu of the command list; the key names {named}")]
        for ecu, flag in targets:
            yield {"source": source, "ecu": ecu, "service": command[:2], "did": command[2:], "field": key, "name": key,
                   "bit_start": 8 * first if used else "", "bit_length": 8 * width if used else "",
                   "kind": "unsigned" if line else "equation", "scale": line[0] if line else "",
                   "offset": line[1] if line else "", "unit": "", "minimum": entry.get("minValue", ""),
                   "maximum": entry.get("maxValue", ""), "flags": flag, "as_written": equation}


def read_wican(source, path):
    """WiCAN profiles: B0 is the first byte of the frame, so data starts at B4 in a single frame.

    A profile that sets no request header names no ECU: its definitions are given with an empty ECU.
    """
    token = re.compile(r"\[([BS])(\d+):[BS](\d+)\]|(?<![A-Za-z0-9])([BS])(\d+)(?![A-Za-z0-9])")
    for car in json.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("cars", []):
        model = car.get("car_model", "")
        for pid in car.get("pids", []):
            header = (re.search(r"ATSH([0-9A-F]+)", pid.get("pid_init") or "")
                      or re.search(r"ATSH([0-9A-F]+)", car.get("init") or ""))
            command = re.sub(r"\s", "", pid.get("pid", "")).upper()
            if command[:2] not in ("21", "22"):
                continue
            ident = command[2:6] if command[:2] == "22" else command[2:4]
            parameters = pid.get("parameters", [])
            if isinstance(parameters, dict):
                parameters = [{"name": name, "expression": text} for name, text in parameters.items()]
            for parameter in parameters:
                text = parameter.get("expression", "")
                found = list(token.finditer(text))
                used = sorted({int(n) for match in found for n in (match.group(2), match.group(3), match.group(5)) if n})
                line, kind = None, "equation"
                if len(found) == 1:
                    width = used[-1] - used[0] + 1
                    rest = text[:found[0].start()] + "x" + text[found[0].end():]
                    line = straight_line(lambda raw: evaluate(rest, {"x": raw}), width)
                    if line:
                        kind = "signed" if (found[0].group(1) or found[0].group(4)) == "S" else "unsigned"
                yield {"source": source, "ecu": target_of(header.group(1)) if header else "", "service": command[:2],
                       "did": ident, "field": model, "name": parameter.get("name", ""),
                       "bit_start": 8 * (used[0] - 4) if used else "",
                       "bit_length": 8 * (used[-1] - used[0] + 1) if used else "", "kind": kind,
                       "scale": line[0] if line else "", "offset": line[1] if line else "",
                       "unit": parameter.get("unit", ""), "minimum": parameter.get("min", ""),
                       "maximum": parameter.get("max", ""), "flags": "" if header else "no request header in the profile",
                       "as_written": f"{text} (request {pid.get('pid', '')})"}


READERS = {"obdb": read_obdb, "canze": read_canze, "abrp": read_abrp, "wican": read_wican}


def repo_formula(text):
    """Read `raw x 0.01`, `(raw - 300) x 0.01`, `raw/16-40`, `-(signed raw)/1000`... as (scale, offset), or None."""
    text = text or ""
    if "[bits " in text:
        return None  # a field inside the answer, not the whole answer
    text = re.sub(r"\[[^\]]*\]", "", text).replace("×", "x").replace(",", ".").replace("signed raw", "raw")
    text = re.sub(r"0x[0-9A-Fa-f]+", lambda match: str(int(match.group(0), 16)), text.replace(" ", ""))
    num = r"(-?\d+(?:\.\d+)?)"
    match = re.fullmatch(rf"(-?)\(raw([-+]){num}\)(?:([x*/]){num})?", text)
    if match:
        scale = -1.0 if match.group(1) else 1.0
        if match.group(4):
            scale *= float(match.group(5)) if match.group(4) in "x*" else 1 / float(match.group(5))
        return scale, scale * float(match.group(3)) * (1 if match.group(2) == "+" else -1)
    match = re.fullmatch(rf"(-?)\(?raw\)?(?:([x*/]){num})?(?:([-+]){num})?", text)
    if match:
        scale = -1.0 if match.group(1) else 1.0
        if match.group(2):
            scale *= float(match.group(3)) if match.group(2) in "x*" else 1 / float(match.group(3))
        offset = float(match.group(5)) * (1 if match.group(4) == "+" else -1) if match.group(4) else 0.0
        return scale, offset
    return None


def close(a, b):
    return math.isclose(a, b, rel_tol=2e-4, abs_tol=1e-9)


def describe(field):
    """One field as comparable text: bits, kind, and scale and offset rounded to four significant digits."""
    text = f"{field['bit_start']}+{field['bit_length']}"
    if field["kind"] != "equation":
        text += f" {field['kind']}"
        if field["kind"] in ("signed", "unsigned"):
            scale, offset = float(f"{float(field['scale']):.4g}"), float(f"{float(field['offset']):.4g}") + 0.0
            text += f" x{scale:g}{offset:+g}"
    return text


def layout(fields):
    """A comparable summary of the fields one source gives for one identifier, each distinct field once."""
    ordered = sorted(fields, key=lambda f: (f["bit_start"] if f["bit_start"] != "" else -1, f["bit_length"] or 0))
    return "; ".join(dict.fromkeys(describe(field) for field in ordered))


def bits_used(fields):
    ends = [f["bit_start"] + f["bit_length"] for f in fields if f["bit_start"] != "" and f["bit_length"] != ""]
    return max(ends) if ends else None


def run(sources_dir, pids_path, ecus, out_dir):
    sources_dir, out_dir = pathlib.Path(sources_dir), pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecus = [e.upper() for e in ecus]
    with open(pids_path, newline="", encoding="utf-8") as handle:
        inventory = [row for row in csv.DictReader(handle) if row["ecu"].upper() in ecus]
    known = {(row["ecu"].upper(), row["did"].upper()) for row in inventory}

    records, read = [], []
    for name, kind, address in SOURCES:
        folder = sources_dir / name
        files = sorted(p for p in folder.glob("*") if p.is_file()) if folder.is_dir() else []
        if not files:
            continue
        read.append(name)
        for record in READERS[kind](name, files[0]):
            if record["ecu"] in ecus and record["service"] == "22":
                records.append(record)
    by_key = {}
    for record in records:
        by_key.setdefault((record["ecu"], record["did"], record["source"]), []).append(record)

    stem = "sources-" + "-".join(e.lower() for e in ecus)
    with open(out_dir / f"{stem}-fields.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS + ["in_inventory"])
        writer.writeheader()
        for record in sorted(records, key=lambda r: (r["ecu"], r["did"], r["source"], str(r["bit_start"]).zfill(6))):
            row = dict(record, scale=number(record["scale"]), offset=number(record["offset"]),
                       in_inventory="yes" if (record["ecu"], record["did"]) in known else "no")
            writer.writerow(row)

    summary, per_did, evidence = [], [], []
    for row in inventory:
        ecu, did, length = row["ecu"].upper(), row["did"].upper(), int(row["length_bytes"])
        ours = repo_formula(row.get("decoding_en"))
        layouts = {}
        for name in read:
            fields = by_key.get((ecu, did, name))
            line = {"ecu": ecu, "did": did, "length_bytes": length, "repo_status": row["status"],
                    "repo_confidence": row["confidence"], "repo_meaning": row["meaning_en"],
                    "repo_decoding": row["decoding_en"], "source": name, "present": "absent", "fields": 0,
                    "names": "", "layout": "", "units": "", "bytes_read": "", "length_check": "", "formula_check": "",
                    "flags": ""}
            if fields:
                used = bits_used(fields)
                needed = math.ceil(used / 8) if used else ""
                check = "" if not used else "equal" if needed == length else "shorter" if needed < length else "longer"
                formula = ""
                distinct = {describe(f): f for f in fields}
                numeric = [f for f in distinct.values() if f["kind"] in ("signed", "unsigned")]
                if ours and len(distinct) == 1 and numeric:
                    same = close(numeric[0]["scale"], ours[0]) and close(numeric[0]["offset"], ours[1])
                    formula = "same as the repository" if same else "differs from the repository"
                line.update(present="yes", fields=len(fields),
                            names=" | ".join(dict.fromkeys(f["name"] for f in fields))[:400],
                            layout=layout(fields)[:400], units=" | ".join(sorted({str(f["unit"]) for f in fields if f["unit"]})),
                            bytes_read=needed, length_check=check, formula_check=formula,
                            flags=" | ".join(dict.fromkeys(f["flags"] for f in fields if f["flags"])))
                layouts.setdefault(layout(fields), []).append(name)
            summary.append(line)
        present = [name for names in layouts.values() for name in names]
        groups = []
        for text, names in sorted(layouts.items(), key=lambda item: -len(item[1])):
            fields = by_key[(ecu, did, names[0])]
            label = " / ".join(dict.fromkeys(f["name"].strip() for f in fields))[:90]
            unit = "/".join(sorted({str(f["unit"]) for f in fields if f["unit"]}))[:20]
            used = bits_used(fields)
            note = ""
            if used and math.ceil(used / 8) != length:
                note = f" (reads {math.ceil(used / 8)} bytes, the answer has {length})"
            groups.append(f"{' '.join(names)}: {label} [{unit}] {text[:110]}{note}")
        evidence.append({"ecu": ecu, "did": did, "source_evidence":
                         (" || ".join(groups)[:900] if groups else f"none of the {len(read)} sources read")})
        per_did.append({"ecu": ecu, "did": did, "length_bytes": length, "repo_status": row["status"],
                        "repo_confidence": row["confidence"], "repo_meaning": row["meaning_en"],
                        "repo_decoding": row["decoding_en"], "sources_present": len(present),
                        "sources": " ".join(sorted(present)), "distinct_layouts": len(layouts),
                        "layouts": " || ".join(f"{' '.join(names)}: {text}" for text, names in layouts.items())[:1500]})
    for name, rows in ((f"{stem}.csv", summary), (f"{stem}-by-did.csv", per_did), (f"{stem}-evidence.csv", evidence)):
        with open(out_dir / name, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else ["ecu"])
            writer.writeheader()
            writer.writerows(rows)

    outside = {}
    for (ecu, did, name), fields in by_key.items():
        if (ecu, did) not in known:
            outside[(ecu, did, name)] = fields
    with open(out_dir / f"{stem}-outside.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["ecu", "did", "source", "fields", "bytes_read", "names", "layout"])
        for (ecu, did, name), fields in sorted(outside.items()):
            used = bits_used(fields)
            writer.writerow([ecu, did, name, len(fields), math.ceil(used / 8) if used else "",
                             " | ".join(dict.fromkeys(f["name"] for f in fields))[:400], layout(fields)[:400]])

    defined = {}
    for (ecu, did, name), fields in by_key.items():
        defined.setdefault(name, {})[(ecu, did)] = (layout(fields), sorted({f["name"].strip().lower() for f in fields}))
    with open(out_dir / f"{stem}-pairs.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["source_a", "source_b", "identifiers_a", "identifiers_b", "in_common", "same_layout",
                         "same_names", "same_layout_and_names"])
        for index, first in enumerate(read):
            for second in read[index + 1:]:
                a, b = defined.get(first, {}), defined.get(second, {})
                common = sorted(set(a) & set(b))
                writer.writerow([first, second, len(a), len(b), len(common),
                                 sum(1 for key in common if a[key][0] == b[key][0]),
                                 sum(1 for key in common if a[key][1] == b[key][1]),
                                 sum(1 for key in common if a[key] == b[key])])
    return read, summary, per_did, outside


def fetch(folder):
    folder = pathlib.Path(folder)
    refuse_git_tree(folder)
    today = datetime.date.today().isoformat()
    lines = [["source", "kind", "address", "file", "bytes", "sha256", "copied"]]
    for name, kind, address in SOURCES:
        target = folder / name / address.rsplit("/", 1)[-1]
        try:
            with urllib.request.urlopen(address, timeout=60) as answer:
                data = answer.read()
        except OSError as error:
            lines.append([name, kind, address, "", "", f"not read: {error}", today])
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        lines.append([name, kind, address, str(target.relative_to(folder)), len(data), hashlib.sha256(data).hexdigest(), today])
    with open(folder / "manifest.csv", "w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerows(lines)
    for line in lines[1:]:
        print(line[0], line[4] or line[5])


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on made-up definition files; every value is fictitious."""
    assert target_of("DADB") == "DB" and target_of("18DADBF1") == "DB" and target_of("743") == "743"
    assert sender_of("18DAF1DC") == "DC" and letters("0.01*(A*256+B)") == {"A": 0, "B": 1}
    assert letters("Int16(C,D)") == {"C": 2, "D": 3}
    assert evaluate("0-((x/16)-40)", {"x": 32}) == 38 and straight_line(lambda raw: raw * raw, 2) is None
    for bad in ("__import__('os')", "x.real", "x**2", "A"):
        try:
            evaluate(bad, {"x": 1})
        except ValueError:
            continue
        raise AssertionError(bad)
    assert repo_formula("raw x 0.01 [%]") == (0.01, 0.0) and repo_formula("(raw - 300) x 0.01 [%]") == (0.01, -3.0)
    assert repo_formula("raw / 16 - 40 [°C]") == (0.0625, -40.0) and repo_formula("raw/10 [V]") == (0.1, 0.0)
    assert repo_formula("-(signed raw)/1000 [A]") == (-0.001, 0.0) and repo_formula("(raw-0x10)/32 [km]") == (0.03125, -0.5)
    assert repo_formula("raw x 0.5 [bits 4-15] [V]") is None and repo_formula("") is None and repo_formula("12AB") is None
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for name in ("obdb-r5", "obdb-zoe", "canze-zoe-ph2-lbc", "abrp-zoe2", "wican"):
            (tmp / "src" / name).mkdir(parents=True)
        signalset = {"commands": [
            {"hdr": "DADB", "rax": "DAF1DB", "cmd": {"22": "1111"}, "dbgfilter": {"to": 2001, "from": 2003}, "signals": [
                {"id": "A", "name": "Level", "fmt": {"len": 16, "max": 100, "div": 100, "unit": "percent"}}]},
            {"hdr": "DADB", "cmd": {"22": "2222"}, "dbg": True, "signals": [
                {"id": "B", "name": "Wrong", "fmt": {"len": 32, "max": 9, "unit": "volts"}}]},
            {"hdr": "DADB", "cmd": {"22": "9999"}, "signals": [{"id": "C", "name": "Gone", "fmt": {"len": 8, "max": 9}}]},
            {"hdr": "DADB", "cmd": {"22": "3333"}, "signals": [
                {"id": "E", "name": "State", "fmt": {"len": 8, "map": {"0": {"value": "off"}}}}]},
            {"hdr": "743", "cmd": {"22": "1111"}, "signals": [{"id": "D", "name": "Other", "fmt": {"len": 8, "max": 9}}]},
        ]}
        (tmp / "src" / "obdb-r5" / "default.json").write_text(json.dumps(signalset))
        signalset["commands"][0]["signals"][0]["fmt"]["div"] = 50
        (tmp / "src" / "obdb-zoe" / "default.json").write_text(json.dumps(signalset))
        (tmp / "src" / "canze-zoe-ph2-lbc" / "LBC_Fields.csv").write_text(
            ",18DAF1DB,0,7,1,0,0,,221111,621111,ff,Query\n"
            ",18DAF1DB,24,39,.01,300,2,%,221111,621111,ff,Level of charge\n"
            ",18DAF1DB,24,31,1,40,0,C,223333,623333,1ff,Temperature\n"
            ",18DAF1DB,32,39,1,0,0,,223333,623333,2ff,Text\n")
        (tmp / "src" / "abrp-zoe2" / "zoe2.json").write_text(json.dumps({
            "data_commands": {"command": ["ATSHDADAF1", "222222", "ATSHDADBF1", "221111", "224444"]},
            "soc": {"equation": "0.01*(A*256+B)", "command": "221111", "ecu": "DADBF1"},
            "soh": {"equation": "0.5*(A*256+B)-4", "command": "224444", "ecu": "DADAF1"},
            "odd": {"equation": "Int16(A,B)", "command": "222222", "ecu": "DADBF1"}, "obd_protocol": "7"}))
        (tmp / "src" / "wican" / "vehicle_profiles.json").write_text(json.dumps({"cars": [
            {"car_model": "Made-up", "init": "ATSP7;ATSHDADBF1;", "pids": [
                {"pid": "2211111", "parameters": [{"name": "SOC", "expression": "[B4:B5]/100", "unit": "%"}]},
                {"pid": "2233331", "parameters": [{"name": "TEMP", "expression": "0-(S4-40)", "unit": "C"},
                                                  {"name": "BOTH", "expression": "B4+B5"}]}]},
            {"car_model": "No header", "init": "ATSP7;", "pids": [
                {"pid": "221111", "parameters": [{"name": "SOC", "expression": "[B4:B5] * 0.01"}]}]}]}))
        (tmp / "pids.csv").write_text(
            "ecu,request_id,did,length_bytes,status,confidence,meaning_en,decoding_en\n"
            "DB,18DADBF1,1111,2,identified,5,Level,raw x 0.01 [%]\nDB,18DADBF1,2222,2,unknown,,,\n"
            "DB,18DADBF1,3333,3,unknown,,,\nDB,18DADBF1,4444,2,unknown,,,\nDC,18DADCF1,1111,2,unknown,,,\n")
        read, summary, per_did, outside = run(tmp / "src", tmp / "pids.csv", ["db", "dc"], tmp / "out")
        assert read == ["obdb-r5", "obdb-zoe", "canze-zoe-ph2-lbc", "abrp-zoe2", "wican"], read
        by = {(r["ecu"], r["did"], r["source"]): r for r in summary}
        assert len(summary) == 25 and by[("DC", "1111", "obdb-r5")]["present"] == "absent"
        first = by[("DB", "1111", "obdb-r5")]
        assert first["length_check"] == "equal" and first["formula_check"] == "same as the repository", first
        assert first["flags"] == "dbgfilter=to 2001, from 2003" and by[("DB", "2222", "obdb-r5")]["flags"] == "dbg"
        assert by[("DB", "1111", "obdb-zoe")]["formula_check"] == "differs from the repository"
        assert by[("DB", "1111", "canze-zoe-ph2-lbc")]["formula_check"] == "differs from the repository"
        assert by[("DB", "2222", "obdb-r5")]["length_check"] == "longer"
        assert by[("DB", "3333", "obdb-r5")]["layout"] == "0+8 states"
        assert by[("DB", "3333", "canze-zoe-ph2-lbc")]["length_check"] == "shorter"
        assert by[("DB", "3333", "canze-zoe-ph2-lbc")]["layout"] == "0+8 signed x1-40; 8+8 string"
        assert by[("DB", "3333", "wican")]["layout"] == "0+8 signed x-1+40; 0+16"
        assert by[("DB", "1111", "wican")]["formula_check"] == "same as the repository"
        assert by[("DB", "1111", "abrp-zoe2")]["layout"] == "0+16 unsigned x0.01+0"
        assert by[("DB", "4444", "abrp-zoe2")]["layout"] == "0+16 unsigned x0.5-4"
        assert by[("DB", "4444", "abrp-zoe2")]["flags"] == "ecu of the command list; the key names DA"
        assert by[("DB", "2222", "abrp-zoe2")]["layout"] == "0+16" and "sends it to DA" in by[("DB", "2222", "abrp-zoe2")]["flags"]
        did = {(r["ecu"], r["did"]): r for r in per_did}
        assert did[("DB", "1111")]["sources_present"] == 5 and did[("DB", "1111")]["distinct_layouts"] == 3
        assert list(outside) == [("DB", "9999", "obdb-r5"), ("DB", "9999", "obdb-zoe")]
        with open(tmp / "out" / "sources-db-dc-fields.csv", newline="", encoding="utf-8") as handle:
            assert len(list(csv.DictReader(handle))) == 17  # 4 + 4 signalset fields, 3 + 3 + 3 for the others
        with open(tmp / "out" / "sources-db-dc-pairs.csv", newline="", encoding="utf-8") as handle:
            pairs = {(r["source_a"], r["source_b"]): r for r in csv.DictReader(handle)}
        with open(tmp / "out" / "sources-db-dc-evidence.csv", newline="", encoding="utf-8") as handle:
            texts = {(r["ecu"], r["did"]): r["source_evidence"] for r in csv.DictReader(handle)}
        assert texts[("DC", "1111")] == "none of the 5 sources read"
        assert texts[("DB", "2222")].startswith("obdb-r5 obdb-zoe: Wrong [volts] 0+32 unsigned x1+0 (reads 4 bytes, the answer has 2)")
        both = pairs[("obdb-r5", "obdb-zoe")]
        assert (both["in_common"], both["same_layout"], both["same_names"]) == ("4", "3", "4"), both
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--fetch", metavar="DIR", help="download the public files to this folder and exit")
    parser.add_argument("--sources", metavar="DIR", help="folder written by --fetch")
    parser.add_argument("--pids", help="data/pids-29bit.csv")
    parser.add_argument("--ecus", nargs="+", default=[], help="ECUs to keep, for example DB DC")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up files and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.fetch:
        return fetch(args.fetch)
    if not (args.sources and args.pids and args.ecus and args.out):
        parser.error("--sources, --pids, --ecus and --out are required")
    read, summary, per_did, outside = run(args.sources, args.pids, args.ecus, args.out)
    present = sum(1 for row in summary if row["present"] == "yes")
    print(f"{len(read)} sources read, {len(per_did)} identifiers, {present} definitions found, "
          f"{len(outside)} definitions outside the inventory")


if __name__ == "__main__":
    main()
