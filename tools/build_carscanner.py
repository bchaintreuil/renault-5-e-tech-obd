#!/usr/bin/env python3
"""Build the Car Scanner sensor files of data/carscanner/ from data/pids-29bit.csv.

    python3 tools/build_carscanner.py [--out FOLDER]

writes r5-essential-{en,fr}.csp and r5-full-{en,fr}.csp. The decodings and the
nature of the evidence come from the CSV; the names, states, gauge bounds, reading
pace and ABRP roles come from the tables of data/carscanner/tables/. Edit the CSV
or the tables, never the .csp files. An entry of a table that matches no sensor
stops the script.

Read only: a sensor sends one command 22xxxx and nothing before or after it. The
identifiers that return private data are refused even when the CSV knows them.
Standard library only.
"""
import argparse
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "pids-29bit.csv"
OUT = ROOT / "data" / "carscanner"
TABLES = OUT / "tables"

# Never written (rule 1 of AGENTS.md): on every ECU, then on one ECU.
PRIVATE = {"F190", "F802", "F18C", "F010", "FE0A", "FD00", "FD01", "FD02", "FD03", "FD04"}
PRIVATE_ON_ECU = {("DB", "901B"), ("DB", "901C"), ("DB", "901D"), ("DB", "925E"), ("DB", "9282"), ("DC", "9282"),
                  ("98", "FE08"), ("2D", "4B3A"), ("D4", "0112"), ("D4", "F1F0")}

ECU_ORDER = ["DA", "DB", "DC", "DD", "DF", "2D", "98", "D4"]
# Theme: the code used in the tables, and the prefix of the name in each language.
THEMES = {"BAT": "BAT", "CEL": "CEL", "CHG": "CHG", "MOT": "MOT", "DRV": "CND", "BRK": "FRN", "THM": "THM",
          "12V": "12V", "TYR": "PNE", "HIS": "HIS", "CNT": "CPT", "DIA": "DIA"}

# Unit codes, read on the screen of the app with one constant per code (25 December 2026). The units that the app does
# not have (mΩ, N, J, %g) go in the name of the sensor. With 43, the app converts m/s² to g.
UNIT_CODES = {"km/h": 1, "km": 3, "rpm": 6, "°": 7, "V": 10, "Nm": 13, "%": 14, "°C": 15, "s": 17, "min": 18, "Ω": 26,
              "kΩ": 27, "Hz": 30, "g": 42, "m/s²": 43, "kW": 46, "bar": 48, "mV": 49, "W": 53, "h": 54, "d": 57,
              "A": 59, "kWh": 60, "Wh": 61, "Ah": 62, "hPa": 69, "°/s": 71}
UNIT_SPELLING = {"mOhm": "mΩ", "Ohm": "Ω", "N·m": "Nm", "m/s2": "m/s²"}
UNITS_FR = {"rpm": "tr/min", "d": "j"}
# Gauge bounds by unit, when no table gives closer ones.
BOUNDS = {"km/h": (0, 160), "km": (0, 500000), "rpm": (-15000, 15000), "°": (-600, 600), "V": (0, 450),
          "Nm": (-300, 300), "%": (0, 100), "°C": (-40, 150), "s": (0, 100000), "min": (0, 100000),
          "bar": (0, 200), "A": (-400, 400), "kW": (0, 130), "kWh": (0, 1000), "W": (0, 15000), "mV": (0, 5000),
          "mΩ": (0, 500), "Ω": (0, 13000000), "kΩ": (0, 13000), "hPa": (800, 1100), "Hz": (0, 100), "Ah": (0, 1000),
          "h": (0, 10000), "d": (0, 5000), "g": (-2, 2), "m/s²": (-15, 15), "°/s": (-1000, 1000), "N": (0, 30000),
          "J": (0, 4294967295), "Wh": (0, 100000), "%g": (-100, 100)}
# Multipliers written as divisors, which the app computes exactly.
DIVISORS = {"0.000976563": "/1024", "0.000976562": "/1024", "0.00195312": "/512", "0.0625": "/16", "0.025": "/40",
            "0.001": "/1000", "0.01": "/100", "0.02": "/50", "0.05": "/20", "0.1": "/10", "0.2": "/5", "0.25": "/4",
            "0.5": "/2"}

# ABRP roles in the order of the menu of the app: the code is the rank. 0 and 12 were read in an export, and a sensor
# imported with 21 shows "current" in the app, which settles 1 to 20 if the menu follows the codes; 22 to 25 are only
# deduced.
ROLES = ("None batteryCapacity batteryTemperature cabinSetPoint cabinTemperature chargingState drivingState elevation "
         "estimatedBatteryRange externalTemperature hvacPower chargingEnergyAdded location odometer power soc soe soh "
         "speed voltage heading current UNDEFINED chargingState_AC chargingState_DC chargingState_Plugged_IN").split()
# Unit expected by the telemetry API of ABRP. A role absent from this list is refused: its coding is not documented.
ROLE_UNITS = {"soc": "%", "soe": "kWh", "soh": "%", "voltage": "V", "current": "A", "power": "kW", "speed": "km/h",
              "batteryTemperature": "°C", "externalTemperature": "°C", "odometer": "km"}

# Sensors whose evidence differs from that of their row in the CSV: 9130 is read at another scale than the one of the
# source, and only the first band of 30BD was followed on the road.
EVIDENCE = {"DB 9130": "hypothesis", "DA 30BD/2": "hypothesis", "DA 30BD/3": "hypothesis", "DA 30BD/4": "hypothesis"}
# The value was followed live but its meaning is an assumption, besides the meanings that end with "?" in the CSV.
ASSUMED = {"DA 5028"}


def letter(n):
    """1 -> A, 26 -> Z, 27 -> AA"""
    text = ""
    while n:
        n, rest = divmod(n - 1, 26)
        text = chr(65 + rest) + text
    return text


def number(first, size, signed=False, mask=None):
    """The number formed by `size` bytes, most significant first."""
    terms = []
    for i in range(size):
        name = letter(first + i)
        if i == 0 and signed:
            name = f"SIGNED({name})"
        if i == 0 and mask is not None:
            name = f"({name}@&{mask})"
        weight = 256 ** (size - 1 - i)
        terms.append(f"{name}*{weight}" if weight > 1 else name)
    return "+".join(terms)


def bit_field(a, b, size):
    """[bits a-b] of the CSV, where bit 0 is the most significant: (formula, more than one byte)."""
    first, last = a // 8, b // 8
    if first == last:
        low = 7 - b % 8
        mask = sum(1 << k for k in range(low, 8 - a % 8))
        return f"({letter(first + 1)}@&{mask})" + (f"/{1 << low}" if low else ""), False
    if b != size * 8 - 1:
        raise ValueError("bit field across bytes")
    return number(first + 1, last - first + 1, mask=(1 << (8 - a % 8)) - 1), True


def translate(decoding, size):
    """Column decoding_en -> (Car Scanner formula, unit), or None when the text is not a formula."""
    text = decoding.replace("?", "").strip()
    field = re.search(r"\[bits (\d+)-(\d+)\]", text)
    text = re.sub(r"\s*\[bits \d+-\d+\]", "", text)
    unit = re.search(r"\[([^\]]+)\]", text)
    unit = unit[1] if unit else ""
    unit = UNIT_SPELLING.get(unit, unit)
    head = re.split(r"\s\[|,| ; ", text)[0].strip()
    head = re.sub(r"^(about|Zoe formula)\s+", "", head)
    if head == "float32 big-endian":
        return "FLOAT32(A,B,C,D)", unit
    match = re.fullmatch(r"-\(int32\)/(\d+)", head)
    if match:
        return f"0-({number(1, 4, True)})/{match[1]}", unit
    if re.search(r"\bbytes?\b|\bwords?\b", text.split("[")[0]):
        return None
    if re.search(r"\d,\d", head) or not size:
        raise ValueError("decoding to be written by hand in names.txt")
    signed = "signed" in text and "unsigned" not in text
    match = re.search(r"\b(int8|int16|int32|raw)\b", head)
    if not match:
        return None
    if match[1] != "raw":
        signed = True
        if size != int(match[1][3:]) // 8:
            raise ValueError("length")
    if field and signed:
        raise ValueError("signed bit field")
    if field:
        word, wide = bit_field(int(field[1]), int(field[2]), size)
    else:
        word, wide = number(1, size, signed, 63 if "two top bits masked" in text else None), size > 1
    rest = head[:match.start()] + "\0" + head[match.end():]
    rest = rest.replace(" x ", "*").replace(" ", "")
    rest = re.sub(r"0x([0-9A-Fa-f]+)", lambda m: str(int(m[1], 16)), rest)
    if not re.fullmatch(r"[\0()*/+\-.0-9]+", rest):
        return None
    for factor, divisor in DIVISORS.items():
        rest = re.sub(r"\*%s(?![0-9])" % re.escape(factor), divisor, rest)
    if rest == "\0":
        return word, unit
    if wide and re.search(r"\0[*/]|[-*/]\0", rest):
        word = f"({word})"
    formula = rest.replace("\0", word)
    return re.sub(r"^\(\(([^()]*(?:\([^()]*\))?[^()]*)\)\)$", r"\1", formula), unit


def largest(formula):
    """Largest value of an unsigned raw number."""
    match = re.fullmatch(r"\([A-Z]{1,2}@&(\d+)\)(?:/(\d+))?", formula)
    if match:
        return int(match[1]) // int(match[2] or 1)
    count = len(set(re.findall(r"\b[A-Z]{1,2}\b", formula)))
    return 255 * count if "*" not in formula else 256 ** min(count, 4) - 1


def table(name, width):
    for n, line in enumerate((TABLES / name).read_text(encoding="utf-8").splitlines(), 1):
        if line.strip() and not line.startswith("#"):
            cells = line.split("|")
            if len(cells) > width:
                sys.exit(f"{name} line {n}: too many fields")
            yield cells + [""] * (width - len(cells))


def short(meaning):
    """A meaning of the CSV without the name of the source, the unit and the question mark."""
    text = re.sub(r"\s*\((?:CanZE|champ CanZE|CanZE field)\s?:.*$", "", meaning).strip()
    text = re.sub(r"\s*\?\s*$", "", re.sub(r"\s*\?\s*(\([^()]*\))$", r" \1", text)).strip()
    text = re.sub(r",? ?\((?:brut|raw), (?:unité non établie|unit not established)\)$", "", text)
    text = re.sub(r"\s*\((?:unité non établie|unit not established)\)$", "", text)
    text = re.sub(r"\s*\((?:nature|rôle|codage) non établie?\)$", ", nature inconnue", text)
    text = re.sub(r"\s*\((?:nature|role|coding) not established\)$", ", nature unknown", text)
    return re.sub(r"\s*\((?:%|V|A|kW|kWh|W|J|Nm|km/h|km|min|s|h|hPa|m/s2|°C|tr/min|rpm)\)(?=$|, )", "", text)


class Builder:
    def __init__(self, lang):
        self.lang, self.english = lang, lang == "en"
        pick = 1 if self.english else 0
        with open(CSV_PATH, encoding="utf-8", newline="") as handle:
            self.rows = {(r["ecu"], r["did"]): r for r in csv.DictReader(handle)}
        self.names, self.parts = {}, {}
        for key, theme, *names, formula, unit in table("names.txt", 6):
            if key in self.names:
                sys.exit(f"names.txt: {key} twice")
            self.names[key] = (theme, names[pick], formula, UNIT_SPELLING.get(unit, unit))
            base, _, part = key.partition("/")
            self.parts.setdefault(tuple(base.split(" ")), []).append(part)
        self.legends = {tuple(c[0].split(" ")): (c[1 + pick], c[3]) for c in table("legends.txt", 4)}
        self.themes = {did: theme for theme, dids in table("themes.txt", 2) for did in dids.split(",")}
        self.history = {c[0]: c[1:3] + [c[3 + pick]] + c[5:] for c in table("history.txt", 7)}
        self.excluded = {tuple(c[0].split(" ")): c[1] for c in table("excluded.txt", 2)}
        self.essential = {c[0]: (c[1 + pick], float(c[3]), float(c[4]), int(c[5])) for c in table("essential.txt", 6)}
        self.bounds = {c[0]: (float(c[1]), float(c[2])) for c in table("bounds.txt", 3)}
        self.bounds.update((f"DB {n:04X}", (-1.0, 1.0)) for n in range(0x9221, 0x922D))  # bus bars
        self.roles = {}
        for key, role in table("roles.txt", 2):
            if role not in ROLE_UNITS:
                sys.exit(f"roles.txt: {role} refused, its unit or coding is not documented")
            if key in self.roles or role in self.roles.values():
                sys.exit(f"roles.txt: {key} or {role} twice")
            self.roles[key] = role
        self.sensors, self.left_out, self.errors = [], [], []
        self.collect()

    def add(self, key, theme, name, formula, unit, row, legend=""):
        evidence = EVIDENCE.get(key, row["evidence"])
        if evidence not in ("measured", "source", "hypothesis"):
            self.errors.append(f"no evidence: {key}")
        doubt = evidence == "hypothesis" or key in ASSUMED or (evidence == "measured" and "?" in row["meaning_fr"])
        if self.english:
            name = re.sub(r"\b([Cc])harge active\b", r"\1harging active", name)
        code = UNIT_CODES.get(unit, 0)
        if unit and not code:
            name += f" ({unit if self.english else UNITS_FR.get(unit, unit)})"
        if evidence == "source":
            name += " (source)"
        name = f"{theme if self.english else THEMES[theme]} {'? ' if doubt else ''}{name}"
        if unit and unit not in BOUNDS:
            self.errors.append(f"unknown unit: {key}: {unit!r}")
        low, high = BOUNDS.get(unit, (0, 0))
        if low < 0 and "SIGNED" not in formula and "-" not in formula:
            low = 0
        if not unit:
            low, high = (-32768, 32767) if "SIGNED" in formula else (0, largest(formula))
            states = [int(x) for x in re.findall(r"\b\d+\b", legend)]
            if states:
                low, high = 0, max(states + [1])
        elif (theme, unit) in (("12V", "V"), ("DIA", "V"), ("BRK", "V")):
            low, high = 0, 16
        elif (theme, unit) == ("CEL", "V"):
            low, high = 0, 5
        elif theme in ("CNT", "HIS") and unit in ("s", "min", "kWh"):
            low, high = 0, 100000 if unit == "kWh" else largest(formula)
            if theme == "CNT" and unit != "kWh":
                high = min(high, {"s": 500000000, "min": 16777215}[unit])  # about fifteen years at least
        low, high = self.bounds.get(key, (low, high))
        # Reading pace, as the number of cycles skipped: what moves while driving at every cycle, the other measured
        # values one cycle in ten, the rest (unchecked, history, counters, diagnosis, tyre
        # calibrations) one in fifty.
        if evidence == "measured" and theme in ("DRV", "MOT", "BRK"):
            skip = 0
        elif evidence == "measured" and theme not in ("HIS", "CNT", "DIA", "TYR"):
            skip = 9
        else:
            skip = 49
        short_name = row["did"]
        if key in self.essential:
            short_name, low, high, skip = self.essential[key]
        role = self.roles.get(key, "None")
        if role != "None" and (unit != ROLE_UNITS[role] or key not in self.essential):
            self.errors.append(f"role {role}: unit {unit!r}, or not an essential sensor: {key}")
        self.sensors.append({"key": key, "ecu": row["ecu"], "did": row["did"], "theme": theme, "name": name,
                             "short": short_name, "formula": formula, "code": code, "low": low, "high": high,
                             "skip": skip, "essential": key in self.essential, "role": ROLES.index(role)})

    def collect(self):
        for (ecu, did), row in self.rows.items():
            if row["status"] == "unknown":
                continue
            if did in PRIVATE or (ecu, did) in PRIVATE_ON_ECU:
                self.left_out.append((ecu, did, "private"))
            elif (ecu, did) in self.excluded:
                self.left_out.append((ecu, did, self.excluded[ecu, did]))
            elif ecu == "DA" and did in self.history:
                self.add_history(did, row)
            else:
                self.add_row(ecu, did, row)
        if self.errors:
            sys.exit("\n".join(self.errors))
        order = {theme: i for i, theme in enumerate(THEMES)}

        def rank(sensor):
            if sensor["theme"] == "HIS":
                entry = re.match(r"HIS (?:\? )?(\d\d) ", sensor["name"])
                return order["HIS"], int(entry[1]) if entry else 1, sensor["did"], ""
            return order[sensor["theme"]], ECU_ORDER.index(sensor["ecu"]), sensor["did"], sensor["key"]

        self.sensors.sort(key=rank)
        self.check_tables()

    def add_history(self, did, row):
        size, count, name, formula, unit = self.history[did]
        for i in range(int(count)):
            word = number(1 + i * int(size), int(size), signed=bool(re.search(r"\bs\b", formula)))
            wrap = "+" in word and re.search(r"[ws][*/]|-w", formula)
            value = word if formula == "w" else re.sub(r"\b[ws]\b", f"({word})" if wrap else word, formula)
            self.add(f"DA {did}/{i + 1}", "HIS", f"{i + 1:02d} {name}", value, unit, row)

    def add_row(self, ecu, did, row):
        key, decoding, size = f"{ecu} {did}", row["decoding_en"].strip(), int(row["length_bytes"] or 0)
        legend, legend_formula = self.legends.get((ecu, did), ("", ""))
        suffix = f" ({legend})" if legend else ""
        parts = [key + ("/" + p if p else "") for p in self.parts.get((ecu, did), [])]
        auto = None
        if decoding and not legend_formula:
            try:
                auto = translate(decoding, size)
            except ValueError as error:
                if not any(self.names[k][2] for k in parts):
                    self.errors.append(f"{error}: {key}: {decoding!r}")
        if auto is None and legend:
            auto = (legend_formula or number(1, size), "")
        if parts:
            for k in parts:
                theme, name, formula, unit = self.names[k]
                if not formula:
                    if auto is None:
                        self.errors.append(f"no formula: {k}: {decoding!r}")
                        continue
                    formula, unit = auto[0], unit or auto[1]
                self.add(k, theme, name + suffix, formula, unit, row, legend)
            return
        if auto is None:
            self.left_out.append((ecu, did, "mask, table or text" if not decoding else f"not a formula: {decoding}"))
            return
        n = int(did, 16)
        if ecu == "DB" and 0x9021 <= n <= 0x907E:
            cell = n - 0x9020 - (n > 0x9040) - (n > 0x9060)
            assert re.search(rf"no\. {cell}\b", row["meaning_en"]), (did, cell)
            theme, name = "CEL", ("Cell %02d" if self.english else "Cellule %02d") % cell
            self.essential[key] = (f"C{cell:02d}", 2.5, 4.5, 99)
        elif ecu == "DB" and 0x9131 <= n <= 0x913C:
            module = n - 0x9130
            theme, name = "CEL", ("Module %02d, temperature" if self.english else "Module %02d, température") % module
            self.essential[key] = (f"M{module:02d}", -30, 60, 24)
        elif ecu == "DB" and 0x9175 <= n <= 0x9181:
            module = int(re.search(r"n°(\d+)", row["meaning_en"])[1])
            theme = "DIA"
            name = ("Module %02d, sensor, raw voltage" if self.english else "Module %02d, sonde, tension brute") % module
        elif ecu == "DB" and 0x9221 <= n <= 0x922C:
            theme = "DIA"
            name = ("Bus bar %02d, voltage" if self.english else "Barre de liaison %02d, tension") % (n - 0x9220)
        elif ecu == "DA" and did in self.themes:
            theme, name = self.themes[did], short(row[f"meaning_{self.lang}"]) + suffix
        else:
            self.errors.append(f"no name: {key}: {row['meaning_en'][:80]}")
            return
        self.add(key, theme, name, *auto, row, legend)

    def check_tables(self):
        keys = {s["key"] for s in self.sensors}
        read = {k.partition("/")[0] for k in keys}
        for name, unused in (("essential.txt", set(self.essential) - keys), ("names.txt", set(self.names) - keys),
                             ("legends.txt", {" ".join(k) for k in self.legends} - read),
                             ("bounds.txt", set(self.bounds) - keys), ("roles.txt", set(self.roles) - keys),
                             ("history.txt", {"DA " + d for d in self.history} - read),
                             ("themes.txt", {"DA " + d for d in self.themes} - read),
                             ("excluded.txt", set(self.excluded) - {x[:2] for x in self.left_out})):
            if unused:
                sys.exit(f"{name}: entries without a sensor: {sorted(unused)}")

    def write(self, path, full):
        chosen = [s for s in self.sensors if full or s["essential"]]

        def title(sensor):
            if full:
                return f"{sensor['name']} [{sensor['ecu']} {sensor['did']}]"
            last = "Last charge:" if self.english else "Dernière charge :"
            return re.sub(r"^HIS (\? )?01 (.)", lambda m: f"HIS {m[1] or ''}{last} {m[2].lower()}", sensor["name"])

        titles = {s["key"]: title(s) for s in chosen}
        if len(set(titles.values())) != len(chosen):
            sys.exit(f"{path.name}: two sensors have the same name")
        sensors = []
        for i, s in enumerate(chosen, 1):
            formula = re.sub(r"\{=([^}]*)\}", lambda m: "{%s}" % titles[m[1]], s["formula"])
            sensors.append({"CMD": "22" + s["did"], "SBI": 0, "DL": 1, "MUL": 1.0, "DIV": 1.0, "OFS": 0.0, "SIG": False,
                            "TP": 0, "BIT": 0, "FHID": False, "RBS": False, "ORD": -1, "TVV": None, "FR": formula,
                            "UN": s["code"], "BCM": "", "ACM": "", "ACT": False, "TRNS": [], "NM": titles[s["key"]],
                            "SNM": s["short"], "HDR": f"DA{s['ecu']}F1", "RL": 0, "MAX": float(s["high"]),
                            "MIN": float(s["low"]), "Id": 900000 + i, "VIS": True, "SkipCycles": s["skip"],
                            "ABRPRole": s["role"]})
        with open(path, "w", encoding="utf-8-sig", newline="") as handle:  # the app writes a byte order mark too
            json.dump(sensors, handle, ensure_ascii=False, separators=(",", ":"))
        print(f"{path.name}: {len(sensors)} sensors, {len({(s['HDR'], s['CMD']) for s in sensors})} DIDs")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", type=pathlib.Path, default=OUT, help="folder of the .csp files (default: data/carscanner)")
    parser.add_argument("--left-out", action="store_true", help="also list the known DIDs left out, with the reason")
    args = parser.parse_args()
    for lang in ("en", "fr"):
        builder = Builder(lang)
        builder.write(args.out / f"r5-essential-{lang}.csp", full=False)
        builder.write(args.out / f"r5-full-{lang}.csp", full=True)
    print(f"{len(builder.left_out)} known DIDs left out")
    if args.left_out:
        for ecu, did, reason in builder.left_out:
            print(f"  {ecu} {did}: {reason}")


if __name__ == "__main__":
    main()
