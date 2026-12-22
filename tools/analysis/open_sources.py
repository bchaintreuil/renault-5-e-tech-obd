#!/usr/bin/env python3
"""Collect what open sources say about the identifiers of an ECU.

Reads local copies of public definition files (OBDb signalsets, CanZE field
lists, ABRP PID lists, WiCAN vehicle profiles, the OVMS module for the Zoe
Ph2, the OBDb signalset of the SAE J1979 PIDs), keeps the definitions that
target the ECUs asked for, and compares them with `data/pids-29bit.csv`:

    sources-<ecus>.csv          one line per DID of the inventory and per
                                source: what the source defines, or `absent`
    sources-<ecus>-fields.csv   one line per field of each definition: bits,
                                sign, scale, offset, unit, name, and the list
                                of states when the source gives one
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
    sources-<ecus>-families.csv one line per source and ECU: identifiers the
                                source defines, how many the car answers, and
                                how many of those with the length the source
                                reads (how far a source is the same ECU family)
    sources-<ecus>-shared.csv   with `--shared`: for each DID of a range that
                                the car answers, what every source calls that
                                number on any ECU

A definition is reduced to `value = raw x scale + offset` on a bit range of
the data bytes (bit 0 = first bit after the service and identifier bytes).
An equation of an ABRP list or a WiCAN profile, or a statement of the OVMS
module, is reduced the same way when it is a straight line on one big-endian
field, and kept as written otherwise.
`length_check` says how the bits a source reads compare with the response
length measured on the car: `equal`, `shorter` (the source reads only the
first bytes) or `longer` (the source reads past the end: another layout).
`flags` keeps what a source says about its own definition, for example the
`dbg` and `dbgfilter` marks of an OBDb command.

The inventory given with `--pids` is `data/pids-29bit.csv`, or any table
with the columns `ecu`, `did` and `length_bytes` (the status and decoding
columns are optional): this is how the identifiers of an ECU that is not
in the published inventory are compared.

`--alias SOURCE=CAR` compares what a source defines for one ECU with another
ECU of the car, for example the response identifier of an 11-bit ECU with
its request identifier (`763=743`), or the address an older model uses for
the same function. An aliased definition says so in `flags`: it was written
for another address, so it is a lead and never a source of the same family
by itself.

`--obd-mirror SOURCE` is for a generic OBD signalset (`obdb-saej1979`, the
PIDs of SAE J1979): ISO 14229-1 keeps the DIDs `F400` to `F4FF` for those
PIDs read through service `22`, so each service `01` definition of the
source is read as the definition of the DID `F4xx` of every ECU asked for.
Such a definition says so in `flags`: it comes from a standard, not from a
file written for the ECU, and the car may serve a shorter or longer answer.
Without the option that source defines nothing for any ECU.

`--shared FIRST-LAST` is for the identifiers a manufacturer gives the same
meaning on all its ECUs, such as identification and the data kept with a
fault. For each DID of the range that one of the ECUs asked for answers, it
writes the names every source gives to that number, whatever the ECU the
source was written for, with the number of definitions behind each name. A
name found on twenty ECUs of another model is a convention worth testing; a
name found on one ECU is the content of that ECU.

Usage:

    python3 tools/analysis/open_sources.py --fetch <dir outside the repository>
    python3 tools/analysis/open_sources.py --sources <dir> --pids data/pids-29bit.csv \
        --ecus DB DC [--alias DE=DD ...] [--shared F000-F1FF] [--obd-mirror obdb-saej1979] \
        --out <dir outside the repository>
    python3 tools/analysis/open_sources.py --self-test

`--fetch` downloads the files listed in SOURCES, one folder per source, and
writes `manifest.csv` (address, size, SHA-256, day of the copy). A source
that already has a local copy is kept as it is, so that tables built from
it can be rebuilt; delete its folder to refresh it. The copies
are other people's work under their own licences: keep them out of the
repository. Before you ship a tool built on OBDb data, OBDb asks you to get
in touch (see AGENTS.md).
Standard library only.
"""
import argparse
import ast
import collections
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
OBDB_MODELS = [
    ("r5", "Renault-R-5-E-Tech"), ("zoe", "Renault-Zoe"), ("megane-e-tech", "Renault-Megane-E-Tech"),
    ("scenic", "Renault-Scenic"), ("captur", "Renault-Captur"), ("clio", "Renault-Clio"), ("symbioz", "Renault-Symbioz"),
    ("dacia-spring", "Dacia-Spring"), ("nissan-ariya", "Nissan-Ariya"), ("nissan-qashqai", "Nissan-Qashqai"),
    ("nissan-juke", "Nissan-Juke"), ("nissan-kicks", "Nissan-Kicks"), ("nissan-rogue", "Nissan-Rogue"),
    ("nissan-x-trail", "Nissan-X-Trail"), ("nissan-leaf", "Nissan-Leaf"), ("nissan-sentra", "Nissan-Sentra"),
    ("dacia-sandero", "Dacia-Sandero"), ("dacia-dokker", "Dacia-Dokker"), ("twingo", "Renault-Twingo"),
    ("kadjar", "Renault-Kadjar"), ("trafic", "Renault-Trafic"), ("smart-fortwo", "Smart-Fortwo"),
]
# CanZE publishes one field list per ECU of the Zoe Ph2: (source suffix, file stem).
CANZE_ZOE_PH2 = [
    ("lbc", "LBC"), ("lbc2", "LBC2"), ("evc", "EVC-HCM-VCM"), ("inv", "INV-ME"), ("abs", "ABS-VDC"),
    ("bcb", "BCB-OBC"), ("sgw", "S-GW3"), ("eact", "E-ACT-EBA"), ("idm", "IDM"), ("miu", "MIU"), ("frrad", "FRRAD"),
    ("vsp", "VSP"), ("eps", "EPS"), ("tdb", "TDB"), ("hvac", "HVAC"), ("uch", "UCH"), ("usm", "USM"),
    ("sonar", "Parking-Sonar"), ("hfm", "HFM"), ("wcgs", "WCGS"), ("dcm", "DCM"), ("plc", "PLC-PLGW"),
    ("fcam", "FCAM"), ("apb", "APB"), ("aau", "AAU"), ("nav", "Navigation-UCC-ITM"),
]
# The OVMS module for the Zoe Ph2 decodes each ECU in one file: (source suffix, file stem).
OVMS_ZOE_PH2 = [("evc", "EVC"), ("inv", "INV"), ("lbc", "LBC"), ("bcm", "BCM"), ("hvac", "HVAC"), ("ucm", "UCM")]
# The ECU each handler of that module serves, as its poll list (`vehicle_renaultzoe_ph2.cpp`) addresses it.
OVMS_ECUS = {"EVC": "DA", "INV": "DF", "LBC": "DB", "BCM": "745", "HVAC": "744", "UCM": "74D"}
OVMS_SRC = "openvehicles/Open-Vehicle-Monitoring-System-3/master/vehicle/OVMS.V3/components/vehicle_renaultzoe_ph2/src/"
# (source name, kind, address). The name is also the folder of the local copy.
SOURCES = (
    [(f"obdb-{name}", "obdb", RAW + f"OBDb/{repo}/main/signalsets/v3/default.json") for name, repo in OBDB_MODELS]
    + [(f"canze-zoe-ph2-{name}", "canze", RAW + f"fesch/CanZE/master/app/src/main/assets/ZOE_Ph2/{stem}_Fields.csv")
       for name, stem in CANZE_ZOE_PH2]
    + [("abrp-zoe2", "abrp", RAW + "iternio/ev-obd-pids/main/renault/zoe2.json"),
       ("abrp-zoe", "abrp", RAW + "iternio/ev-obd-pids/main/renault/zoe.json"),
       ("abrp-twingo-ze", "abrp", RAW + "iternio/ev-obd-pids/main/renault/twingo_ze.json"),
       ("wican", "wican", RAW + "meatpiHQ/wican-fw/main/vehicle_profiles.json")]
    + [(f"ovms-zoe-ph2-{name}", "ovms", RAW + OVMS_SRC + f"rz2_pids_{stem}.cpp") for name, stem in OVMS_ZOE_PH2]
    # Generic: the PIDs of service 01, written for no ECU in particular. Only read with --obd-mirror.
    + [("obdb-saej1979", "obdb", RAW + "OBDb/SAEJ1979/main/signalsets/v3/default.json")]
)
FIELDS = ["source", "ecu", "service", "did", "field", "name", "bit_start", "bit_length", "kind", "scale",
          "offset", "unit", "minimum", "maximum", "flags", "as_written", "states"]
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
                       "maximum": fmt.get("max", ""), "flags": "; ".join(flags), "as_written": written[:300],
                       "states": states_text((key, item.get("description") or item.get("value", "") if isinstance(item, dict)
                                              else item) for key, item in fmt.get("map", {}).items())}


def states_text(pairs):
    """'0:Released;1:Applied' from (raw value, label) pairs: the list of states a source gives for a field.

    A list too long for one cell is cut after a whole item and then ends with `...`.
    """
    text = ";".join(f"{str(key).strip()}:{' '.join(str(label).split())}" for key, label in pairs)
    return text if len(text) <= 600 else text[:600].rsplit(";", 1)[0] + ";..."


def read_canze(source, path):
    """CanZE field list: bits count from the service byte, value = (raw - offset) x resolution.

    A thirteenth column, when present, lists the states of the field (`0:Released;1:Applied`).
    """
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
                   "as_written": f"bits {start}-{end}, resolution {row[4]}, offset {row[5]}, options {row[10]}",
                   "states": states_text(item.split(":", 1) for item in ";".join(row[12:]).split(";") if ":" in item)}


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


def c_straight_line(statement, start, end, width):
    """(scale, offset) when a C statement is a straight line on the field written at [start, end), else None.

    Only the arithmetic that touches the field is read: numbers, + - * / and parentheses, behind a cast or
    not. Anything else next to it (another variable, a function such as an absolute value, a comparison, a
    bit mask) makes the answer None: the statement is then kept as written.
    """
    text = statement[:start] + "x" + statement[end:]

    def plain(index):
        return text[index] in "0123456789.+-*/() x" or (text[index] == "f" and index > 0 and text[index - 1].isdigit())
    left, right = start, start + 1
    while left > 0 and plain(left - 1):
        left -= 1
    while right < len(text) and plain(right):
        right += 1
    if text[right:right + 1] and text[right] in "&|%^<>=?!~":
        return None
    candidate = text[left:right]
    lead = len(candidate) - len(candidate.lstrip(" )"))  # what closes a cast: `(float)x`
    left, candidate = left + lead, candidate[lead:]
    depth, opened = 0, []
    for index, character in enumerate(candidate):
        if character == "(":
            opened.append(index)
        elif character == ")":
            if not opened:
                candidate = candidate[:index]  # the end of the argument list the field sits in
                break
            opened.pop()
    while opened:  # an opening parenthesis of the call the field sits in
        if opened[0] != 0 or candidate[1:].lstrip().startswith(("*", "/")):
            return None
        left, candidate, opened = left + 1, candidate[1:], [index - 1 for index in opened[1:]]
    candidate = re.sub(r"(?<=\d)f", "", candidate).strip()
    caller = re.search(r"([A-Za-z_]\w*)\s*$", text[:left])
    if not candidate or candidate[0] in "*/+-" or candidate[-1] in "*/+-.":
        return None
    if caller and caller.group(1) not in ("float", "double", "int", "bool", "return", "SetValue", "SetElemValue"):
        return None
    return straight_line(lambda raw: evaluate(candidate, {"x": raw}), width)


def read_ovms(source, path):
    """OVMS vehicle module (C++): one `case 0x....:` per identifier in the handler of each ECU.

    The data bytes are read through macros: `CAN_UINT(0)` is two bytes from byte 0, `CAN_NIBL(0)` the low
    half of byte 0. The first statement that is a straight line on a field gives its scale and offset; a
    field that is only compared is `states`; the statement is kept as written. This is application code: it
    may read two bytes where the answer holds one, so `longer` means less here than for a field list.
    """
    macros = {"BYTE": (8, 0, 8, "unsigned"), "UINT": (8, 0, 16, "unsigned"), "UINT24": (8, 0, 24, "unsigned"),
              "UINT32": (8, 0, 32, "unsigned"), "INT": (8, 0, 16, "signed"), "NIBH": (8, 0, 4, "unsigned"),
              "NIBL": (8, 4, 4, "unsigned"), "NIB": (4, 0, 4, "unsigned")}
    use = re.compile(r"CAN_(" + "|".join(sorted(macros, key=len, reverse=True)) + r")\(\s*(\d+)\s*\)")
    text = re.sub(r"/\*.*?\*/", "", pathlib.Path(path).read_text(encoding="utf-8", errors="replace"), flags=re.S)
    handlers = list(re.finditer(r"::Incoming(\w+)\s*\(", text))
    for number_, handler in enumerate(handlers):
        ecu = OVMS_ECUS.get(handler.group(1))
        if not ecu:
            continue
        section = text[handler.end():handlers[number_ + 1].start() if number_ + 1 < len(handlers) else len(text)]
        parts = re.split(r"\bcase\s+0x([0-9A-Fa-f]{4})\s*:", section)
        waiting = []
        for ident, body in zip(parts[1::2], parts[2::2]):
            waiting.append(ident.upper())
            body = body.split("default:")[0]
            code = [line.split("//")[0] for line in body.splitlines()]
            if not any(line.strip() for line in code):
                continue  # `case A:` directly followed by `case B:`: both use the next block
            title = re.search(r"//\s*(.+)", "\n".join(body.splitlines()[:2]))
            found = {}
            for line in code:
                for match in use.finditer(line):
                    found.setdefault((match.group(1), int(match.group(2))), []).append((line.strip(), match))
            for (macro, argument), uses in found.items():
                step, shift, length, kind = macros[macro]
                line, written = None, uses[0][0]
                for statement, match in uses:
                    first = statement.index(match.group(0))
                    line = c_straight_line(statement, first, first + len(match.group(0)), length // 8 or 1)
                    if line:
                        written = statement
                        break
                if not line:
                    compared = any(re.match(r"\s*[=!]=", statement[statement.index(m.group(0)) + len(m.group(0)):])
                                   for statement, m in uses)
                    kind = "states" if compared else "equation"
                name = title.group(1).strip() if title else written.split("CAN_")[0].strip(" (,=")[:60]
                for did in waiting:
                    yield {"source": source, "ecu": ecu, "service": "22", "did": did, "field": f"{macro}({argument})",
                           "name": name, "bit_start": step * argument + shift,
                           "bit_length": length, "kind": kind, "scale": line[0] if line else "",
                           "offset": line[1] if line else "", "unit": "", "minimum": "", "maximum": "", "flags": "",
                           "as_written": written[:300]}
            waiting = []


READERS = {"obdb": read_obdb, "canze": read_canze, "abrp": read_abrp, "wican": read_wican, "ovms": read_ovms}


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


def chance_of_equal(pairs):
    """Share of equal lengths expected if the lengths a source reads had nothing to do with those the car answers.

    `pairs` lists (bytes the source reads, bytes the car answers) for the identifiers they have in common. Most
    identifiers are one or two bytes long, so two unrelated ECUs agree often: compare the share observed with this one.
    """
    if not pairs:
        return ""
    ours, theirs = collections.Counter(a for a, b in pairs), collections.Counter(b for a, b in pairs)
    return f"{sum(ours[length] * theirs[length] for length in ours) / len(pairs) ** 2:.2f}"


def bits_used(fields):
    ends = [f["bit_start"] + f["bit_length"] for f in fields if f["bit_start"] != "" and f["bit_length"] != ""]
    return max(ends) if ends else None


def read_inventory(path, ecus):
    """The identifiers the car answers: `data/pids-29bit.csv`, a table with `ecu`, `did`, `length_bytes`,
    or an index written by `pelican_dids.py` (`ecu`, `service`, `id`, `declared_bytes`; one line per log)."""
    with open(path, newline="", encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["ecu"].upper() in ecus]
    if rows and "did" not in rows[0]:
        merged = {}
        for row in rows:
            if row.get("service") == "22" and (row.get("declared_bytes") or "").isdigit():
                merged.setdefault((row["ecu"].upper(), row["id"].upper()), row["declared_bytes"])
        rows = [{"ecu": ecu, "did": did, "length_bytes": length} for (ecu, did), length in sorted(merged.items())]
    for row in rows:
        for column in ("status", "confidence", "meaning_en", "decoding_en"):
            row.setdefault(column, "")
    return rows


def shared_names(everything, lengths, ecus, span):
    """For each DID of `span` that the car answers: the names all sources give to that number, on any ECU.

    `everything` holds every field of every source, with the ECU it was written for. Fields are first
    gathered into definitions (one source, one ECU, one DID); a definition is labelled by the name of its
    first field without a trailing index, and definitions with the same label and the same number of bytes
    make one line.
    """
    first, last = span
    definitions = collections.defaultdict(list)
    for source, written_for, record in everything:
        if first <= int(record["did"], 16) <= last:
            definitions[(record["did"], source, written_for)].append(record)
    lines = collections.defaultdict(lambda: {"definitions": 0, "sources": set(), "written_for": set(), "spellings": collections.Counter()})
    for (did, source, written_for), fields in definitions.items():
        fields.sort(key=lambda f: str(f["bit_start"]).zfill(6))
        label = re.sub(r"[\s._-]*\d+$", "", fields[0]["name"].strip())
        used = bits_used(fields)
        line = lines[(did, re.sub(r"[^a-z0-9]", "", label.lower()), math.ceil(used / 8) if used else "")]
        line["definitions"] += 1
        line["sources"].add(source)
        line["written_for"].add(written_for or "?")
        line["spellings"][label] += 1
    rows = []
    for (did, _, needed), line in sorted(lines.items(), key=lambda item: (item[0][0], -item[1]["definitions"], str(item[0][2]))):
        answered = [(ecu, lengths[(ecu, did)]) for ecu in ecus if (ecu, did) in lengths]
        if not answered:
            continue
        rows.append({"did": did, "answered_by": " ".join(f"{ecu}:{length}" for ecu, length in answered),
                     "name": line["spellings"].most_common(1)[0][0], "bytes_read": needed,
                     "definitions": line["definitions"], "sources": len(line["sources"]),
                     "written_for": " ".join(sorted(line["written_for"])),
                     "same_length_on": " ".join(ecu for ecu, length in answered if length == needed)})
    return rows


def run(sources_dir, pids_path, ecus, out_dir, aliases=None, stem=None, shared=None, mirrors=None):
    sources_dir, out_dir = pathlib.Path(sources_dir), pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ecus = [e.upper() for e in ecus]
    aliases = {source.upper(): car.upper() for source, car in (aliases or {}).items()}
    mirrors = set(mirrors or [])
    inventory = read_inventory(pids_path, ecus)
    known = {(row["ecu"].upper(), row["did"].upper()) for row in inventory}
    lengths = {(row["ecu"].upper(), row["did"].upper()): int(row["length_bytes"]) for row in inventory}

    records, read, everything = [], [], []
    for name, kind, address in SOURCES:
        folder = sources_dir / name
        files = sorted(p for p in folder.glob("*") if p.is_file()) if folder.is_dir() else []
        if not files:
            continue
        read.append(name)
        for record in READERS[kind](name, files[0]):
            if name in mirrors:
                if record["service"] == "01" and len(record["did"]) == 2:
                    note = f"service 01 PID {record['did']} of a generic signalset, read as DID F4{record['did']}"
                    for ecu in ecus:
                        records.append(dict(record, ecu=ecu, service="22", did="F4" + record["did"],
                                            flags="; ".join(part for part in (record["flags"], note) if part)))
                continue
            written_for = record["ecu"]
            if shared and record["service"] == "22":
                everything.append((name, written_for, record))
            if written_for in aliases:
                note = f"written for {written_for}, compared with {aliases[written_for]}"
                record["ecu"], record["flags"] = aliases[written_for], "; ".join(part for part in (record["flags"], note) if part)
            if record["ecu"] in ecus and record["service"] == "22":
                records.append(record)
    by_key = {}
    for record in records:
        by_key.setdefault((record["ecu"], record["did"], record["source"]), []).append(record)

    stem = stem or "sources-" + "-".join(e.lower() for e in ecus)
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

    families, paired_lengths = {}, {}
    for (ecu, did, name), fields in by_key.items():
        family = families.setdefault((name, ecu), collections.Counter())
        family["defined"] += 1
        family["aliased"] += any("written for" in f["flags"] for f in fields)
        used = bits_used(fields)
        if (ecu, did) not in known:
            family["outside"] += 1
        elif not used:
            family["answered"], family["no_length"] = family["answered"] + 1, family["no_length"] + 1
        else:
            needed = math.ceil(used / 8)
            family["answered"] += 1
            family["equal" if needed == lengths[(ecu, did)] else "shorter" if needed < lengths[(ecu, did)] else "longer"] += 1
            paired_lengths.setdefault((name, ecu), []).append((needed, lengths[(ecu, did)]))
    with open(out_dir / f"{stem}-families.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["source", "ecu", "aliased", "identifiers_defined", "answered_by_the_car", "outside_the_inventory",
                         "length_equal", "source_reads_less", "source_reads_more", "no_length", "share_answered",
                         "share_equal_among_answered", "share_equal_by_chance"])
        for (name, ecu), family in sorted(families.items(), key=lambda item: (item[0][1], item[0][0])):
            writer.writerow([name, ecu, "yes" if family["aliased"] else "", family["defined"], family["answered"],
                             family["outside"], family["equal"], family["shorter"], family["longer"], family["no_length"],
                             f"{family['answered'] / family['defined']:.2f}",
                             f"{family['equal'] / family['answered']:.2f}" if family["answered"] else "",
                             chance_of_equal(paired_lengths.get((name, ecu), []))])

    if shared:
        with open(out_dir / f"{stem}-shared.csv", "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["did", "answered_by", "name", "bytes_read", "definitions",
                                                        "sources", "written_for", "same_length_on"])
            writer.writeheader()
            writer.writerows(shared_names(everything, lengths, ecus, shared))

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


def fetch(folder, quiet=False):
    folder = pathlib.Path(folder)
    refuse_git_tree(folder)
    today = datetime.date.today().isoformat()
    copied = {}
    if (folder / "manifest.csv").is_file():
        with open(folder / "manifest.csv", newline="", encoding="utf-8") as handle:
            copied = {row["source"]: row["copied"] for row in csv.DictReader(handle) if row.get("file")}
    lines = [["source", "kind", "address", "file", "bytes", "sha256", "copied"]]
    for name, kind, address in SOURCES:
        target = folder / name / address.rsplit("/", 1)[-1]
        if target.is_file():  # an existing copy is kept: tables built from it stay reproducible
            data = target.read_bytes()
            lines.append([name, kind, address, str(target.relative_to(folder)), len(data), hashlib.sha256(data).hexdigest(),
                          copied.get(name, "kept, day of the copy unknown")])
            continue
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
        if not quiet:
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
    def c_line(statement):
        start = statement.index("CAN_UINT(0)")
        line = c_straight_line(statement, start, start + len("CAN_UINT(0)"), 2)
        return line and (round(line[0], 9), round(line[1], 9))
    assert c_line("m->SetValue((float)(CAN_UINT(0) * 0.5 - 40), Celcius);") == (0.5, -40)
    assert c_line("t = float((CAN_UINT(0) * 2) - 400) / 10;") == (0.2, -40) and c_line("m->SetValue(CAN_UINT(0));") == (1, 0)
    assert c_line("m->SetElemValue(IDX, (float)CAN_UINT(0) * 7.5 / 10, kPa);") == (0.75, 0)
    assert c_line("m->SetValue((float)((CAN_UINT(0) * 0.5 - 100) * -1.0f), Amps);") == (-0.5, 100)
    for other in ("m->SetValue(fabsf((CAN_UINT(0) * 0.5f) - 100.0f), Amps);", "if ((CAN_UINT(0) * 7.5) < 7000)",
                  "m->SetValue(capacity * CAN_UINT(0) * 0.0001);", "m->SetValue(float((CAN_UINT(0) & 0x0F) % 6));",
                  "m->SetValue(offset + (CAN_UINT(0) * 2));", "if (CAN_UINT(0) == 1)"):
        assert c_line(other) is None, other
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        module = tmp / "rz2_pids_LBC.cpp"
        module.write_text(
            "void Made::IncomingLBC(uint16_t type, uint16_t pid, const char *data, uint16_t len)\n{\n  switch (pid)\n  {\n"
            "  case 0x1111:\n  { // Level\n    m->SetValue((float)(CAN_UINT(0) * 0.01), Percentage);\n"
            "    // m->SetValue(CAN_UINT32(4));\n    break;\n  }\n"
            "  case 0x3333:\n  { // Mode\n    if (CAN_NIBL(0) == 1)\n    {\n      on = true;\n    }\n"
            "    /* if (CAN_BYTE(7) == 2) */\n    break;\n  }\n"
            "  case 0x4444:\n  case 0x5555:\n  {\n    SetCell(0, fabsf(CAN_INT(1) * 0.5f));\n    break;\n  }\n"
            "  default:\n    x = CAN_BYTE(9);\n  }\n}\n"
            "void Made::IncomingOther(uint16_t type, uint16_t pid, const char *data, uint16_t len)\n{\n"
            "  case 0x6666:\n  { // Not an ECU the module names\n    m->SetValue(CAN_UINT(0));\n  }\n}\n")
        ovms = {(r["ecu"], r["did"]): r for r in read_ovms("made-up", module)}
        assert sorted(ovms) == [("DB", "1111"), ("DB", "3333"), ("DB", "4444"), ("DB", "5555")], sorted(ovms)
        assert describe(ovms[("DB", "1111")]) == "0+16 unsigned x0.01+0" and ovms[("DB", "1111")]["name"] == "Level"
        assert describe(ovms[("DB", "3333")]) == "4+4 states" and describe(ovms[("DB", "4444")]) == "8+16"
        assert ovms[("DB", "5555")]["name"] == "SetCell(0, fabsf" and ovms[("DB", "5555")]["kind"] == "equation"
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
            ",18DAF1DB,32,39,1,0,0,,223333,623333,2ff,Text,0:Made up;1: Another  state\n")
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
            fields = list(csv.DictReader(handle))
        assert len(fields) == 17  # 4 + 4 signalset fields, 3 + 3 + 3 for the others
        listed = {(r["source"], r["did"], r["name"]): r["states"] for r in fields}
        assert listed[("canze-zoe-ph2-lbc", "3333", "Text")] == "0:Made up;1:Another state", listed
        assert listed[("obdb-r5", "3333", "State")] == "0:off" and listed[("canze-zoe-ph2-lbc", "3333", "Temperature")] == ""
        cut = states_text((key, "a made-up state with a long label") for key in range(40))
        assert cut.endswith(";...") and len(cut) <= 604 and states_text([(0, "Off"), (1, " On  now ")]) == "0:Off;1:On now", cut
        with open(tmp / "out" / "sources-db-dc-pairs.csv", newline="", encoding="utf-8") as handle:
            pairs = {(r["source_a"], r["source_b"]): r for r in csv.DictReader(handle)}
        with open(tmp / "out" / "sources-db-dc-evidence.csv", newline="", encoding="utf-8") as handle:
            texts = {(r["ecu"], r["did"]): r["source_evidence"] for r in csv.DictReader(handle)}
        assert texts[("DC", "1111")] == "none of the 5 sources read"
        assert texts[("DB", "2222")].startswith("obdb-r5 obdb-zoe: Wrong [volts] 0+32 unsigned x1+0 (reads 4 bytes, the answer has 2)")
        both = pairs[("obdb-r5", "obdb-zoe")]
        assert (both["in_common"], both["same_layout"], both["same_names"]) == ("4", "3", "4"), both
        with open(tmp / "out" / "sources-db-dc-families.csv", newline="", encoding="utf-8") as handle:
            families = {(r["source"], r["ecu"]): r for r in csv.DictReader(handle)}
        first = families[("obdb-r5", "DB")]
        assert (first["identifiers_defined"], first["answered_by_the_car"], first["outside_the_inventory"]) == ("4", "3", "1")
        assert (first["length_equal"], first["source_reads_less"], first["source_reads_more"]) == ("1", "1", "1"), first
        assert first["share_answered"] == "0.75" and first["share_equal_among_answered"] == "0.33" and first["aliased"] == ""
        assert first["share_equal_by_chance"] == "0.22" and chance_of_equal([]) == ""  # 2 of 9 pairs of lengths
        assert chance_of_equal([(1, 1), (1, 1)]) == "1.00" and chance_of_equal([(1, 2), (2, 1)]) == "0.50"

        # An ECU outside the published inventory, named by its request identifier by one source and by its
        # response identifier by another: a short inventory table and an alias.
        (tmp / "src" / "canze-zoe-ph2-tdb").mkdir()
        (tmp / "src" / "canze-zoe-ph2-tdb" / "TDB_Fields.csv").write_text(
            ",763,24,39,1,0,0,km,225555,625555,ff,Distance\n,763,24,31,1,0,0,,226666,626666,ff,Gone\n")
        (tmp / "short.csv").write_text("ecu,did,length_bytes\n743,5555,2\n743,1111,3\n")
        read, summary, per_did, outside = run(tmp / "src", tmp / "short.csv", ["743"], tmp / "out11", {"763": "743"})
        by = {(r["ecu"], r["did"], r["source"]): r for r in summary}
        aliased = by[("743", "5555", "canze-zoe-ph2-tdb")]
        assert aliased["length_check"] == "equal" and aliased["flags"] == "written for 763, compared with 743", aliased
        assert aliased["repo_status"] == "" and by[("743", "1111", "obdb-r5")]["length_check"] == "shorter"
        assert sorted(outside) == [("743", "6666", "canze-zoe-ph2-tdb")], sorted(outside)
        with open(tmp / "out11" / "sources-743-families.csv", newline="", encoding="utf-8") as handle:
            families = {(r["source"], r["ecu"]): r for r in csv.DictReader(handle)}
        other = families[("canze-zoe-ph2-tdb", "743")]
        assert (other["aliased"], other["identifiers_defined"], other["answered_by_the_car"], other["length_equal"]) == ("yes", "2", "1", "1")
        # The same inventory, given as an index of answers (one line per log, other services left out).
        (tmp / "index.csv").write_text("log,ecu,service,id,declared_bytes\none,763,22,5555,2\ntwo,763,22,5555,2\n"
                                       "one,763,22,1111,3\none,763,09,02,20\none,765,22,5555,2\n")
        index = read_inventory(tmp / "index.csv", ["763"])
        assert [(row["did"], row["length_bytes"]) for row in index] == [("1111", "3"), ("5555", "2")], index
        read, summary, per_did, outside = run(tmp / "src", tmp / "index.csv", ["763"], tmp / "out12", {"743": "763"}, "named")
        assert (tmp / "out12" / "named-families.csv").is_file() and len(per_did) == 2
        assert {(r["did"], r["source"]): r for r in summary}[("5555", "canze-zoe-ph2-tdb")]["flags"] == ""

        # Names shared across ECUs: what every source calls one number, whatever the ECU it was written for.
        run(tmp / "src", tmp / "pids.csv", ["db", "dc"], tmp / "out13", shared=(0x1111, 0x2222))
        with open(tmp / "out13" / "sources-db-dc-shared.csv", newline="", encoding="utf-8") as handle:
            shared = list(csv.DictReader(handle))
        assert [(r["did"], r["name"], r["bytes_read"], r["definitions"], r["sources"], r["written_for"]) for r in shared] == [
            ("1111", "SOC", "2", "3", "2", "? DB"), ("1111", "Other", "1", "2", "2", "743"),
            ("1111", "Level", "2", "2", "2", "DB"), ("1111", "Level of charge", "2", "1", "1", "DB"),
            ("2222", "odd", "2", "2", "1", "DA DB"), ("2222", "Wrong", "4", "2", "2", "DB")], shared
        assert shared[0]["answered_by"] == "DB:2 DC:2" and shared[0]["same_length_on"] == "DB DC"
        assert shared[1]["same_length_on"] == "" and shared[4]["answered_by"] == "DB:2"
        assert not (tmp / "out" / "sources-db-dc-shared.csv").exists()

        # A generic OBD signalset: its service 01 PIDs are read as the DIDs F4xx of the ECUs asked for.
        (tmp / "src" / "obdb-saej1979").mkdir()
        (tmp / "src" / "obdb-saej1979" / "default.json").write_text(json.dumps({"commands": [
            {"hdr": "7E0", "rax": "7E8", "cmd": {"01": "0D"}, "signals": [
                {"id": "VSS", "name": "Vehicle speed", "fmt": {"len": 8, "max": 255, "unit": "kilometersPerHour"}}]},
            {"hdr": "7E0", "cmd": {"01": "9A"}, "signals": [
                {"id": "V", "name": "Voltage", "fmt": {"bix": 16, "len": 16, "div": 64, "unit": "volts"}}]},
            {"hdr": "7E0", "cmd": {"09": "02"}, "signals": [{"id": "VIN", "name": "Number", "fmt": {"len": 136}}]}]}))
        (tmp / "mirror.csv").write_text("ecu,did,length_bytes\nDA,F40D,1\nDA,F49A,6\nDB,F49A,6\nDB,1111,2\n")
        read, summary, per_did, outside = run(tmp / "src", tmp / "mirror.csv", ["DA", "DB"], tmp / "out14",
                                              stem="mirrors", mirrors=["obdb-saej1979"])
        by = {(r["ecu"], r["did"], r["source"]): r for r in summary}
        speed = by[("DA", "F40D", "obdb-saej1979")]
        assert speed["length_check"] == "equal" and speed["names"] == "Vehicle speed", speed
        assert speed["flags"] == "service 01 PID 0D of a generic signalset, read as DID F40D", speed
        assert by[("DB", "F49A", "obdb-saej1979")]["length_check"] == "shorter"  # the made-up field stops at byte 4 of 6
        assert by[("DB", "1111", "obdb-saej1979")]["present"] == "absent"
        assert [key for key in sorted(outside) if key[2] == "obdb-saej1979"] == [("DB", "F40D", "obdb-saej1979")]
        # Without the option the same file defines nothing: it was written for no ECU of the car.
        read, summary, per_did, outside = run(tmp / "src", tmp / "mirror.csv", ["DA", "DB"], tmp / "out15", stem="plain")
        assert "obdb-saej1979" in read and not any(key[2] == "obdb-saej1979" for key in outside)
        assert all(r["present"] == "absent" for r in summary if r["source"] == "obdb-saej1979")

        # --fetch keeps the copies that exist: with every file in place, nothing is downloaded.
        for name, kind, address in SOURCES:
            target = tmp / "kept" / name / address.rsplit("/", 1)[-1]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("made-up")
        (tmp / "kept" / "manifest.csv").write_text("source,kind,address,file,bytes,sha256,copied\nobdb-r5,obdb,x,f,7,0,2001-02-03\n")
        fetch(tmp / "kept", quiet=True)
        with open(tmp / "kept" / "manifest.csv", newline="", encoding="utf-8") as handle:
            manifest = {r["source"]: r for r in csv.DictReader(handle)}
        assert len(manifest) == len(SOURCES) and manifest["obdb-r5"]["copied"] == "2001-02-03" and manifest["obdb-r5"]["bytes"] == "7"
        assert manifest["wican"]["copied"] == "kept, day of the copy unknown"
        assert len({name for name, kind, address in SOURCES}) == len(SOURCES)
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--fetch", metavar="DIR", help="download the public files to this folder and exit")
    parser.add_argument("--sources", metavar="DIR", help="folder written by --fetch")
    parser.add_argument("--pids", help="data/pids-29bit.csv")
    parser.add_argument("--ecus", nargs="+", default=[], help="ECUs to keep, for example DB DC")
    parser.add_argument("--alias", nargs="*", default=[], metavar="SOURCE=CAR",
                        help="compare what a source defines for one ECU with another ECU of the car, for example 763=743")
    parser.add_argument("--stem", help="start of the output file names (default: sources-<ecus>)")
    parser.add_argument("--shared", metavar="FIRST-LAST",
                        help="range of identifiers shared by all ECUs, for example F000-F1FF")
    parser.add_argument("--obd-mirror", nargs="*", default=[], metavar="SOURCE",
                        help="generic OBD signalset whose service 01 PIDs are read as the DIDs F4xx, for example obdb-saej1979")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up files and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.fetch:
        return fetch(args.fetch)
    if not (args.sources and args.pids and args.ecus and args.out):
        parser.error("--sources, --pids, --ecus and --out are required")
    aliases = dict(item.split("=", 1) for item in args.alias)
    shared = None
    if args.shared:
        if not re.fullmatch(r"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}", args.shared):
            parser.error("--shared takes a range such as F000-F1FF")
        shared = tuple(int(part, 16) for part in args.shared.split("-"))
    unknown = sorted(set(args.obd_mirror) - {name for name, kind, address in SOURCES})
    if unknown:
        parser.error("--obd-mirror takes the name of a source: " + ", ".join(unknown))
    read, summary, per_did, outside = run(args.sources, args.pids, args.ecus, args.out, aliases, args.stem, shared,
                                          args.obd_mirror)
    present = sum(1 for row in summary if row["present"] == "yes")
    print(f"{len(read)} sources read, {len(per_did)} identifiers, {present} definitions found, "
          f"{len(outside)} definitions outside the inventory")


if __name__ == "__main__":
    main()
