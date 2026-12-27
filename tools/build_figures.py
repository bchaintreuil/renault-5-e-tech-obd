#!/usr/bin/env python3
"""Regenerate the figures (docs/en/figures, docs/fr/figures) from the CSV files.

Six drawings, each in two languages and two themes (light, dark), as SVG:

    car        the parts of the car and the ECUs related to them
    coverage   identified, probable and unknown DIDs of each 29-bit ECU
    request    one UDS request and its answer, with a made-up value
    method     the four steps of the method, with their totals
    charging   five states of the supervisor in five charging situations
    levels     the real, user and displayed states of charge at the same moment

Totals, statuses and addresses come from data/pids-29bit.csv and data/ecus.csv, and
the script stops when one of them no longer fits a figure. The names of the ECUs and
the grid on charging are written below: check them by hand. After a change of the
CSV files, run

    python3 tools/build_figures.py

A figure is 360 units wide, about the width of a phone screen. Standard library only.
"""
import csv
import html
import pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
WIDTH = 360
SCALE = 1.5
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
NBSP = "\u00a0"

THEMES = {
    "light": dict(bg="#ffffff", edge="#d0d7de", ink="#1f2328", ink2="#59636e", soft="#f6f8fa", line="#8c959f",
                  bus29="#1f6feb", bus11="#007d5f", did="#bf3989", value="#bc4c00", on="#1f6feb",
                  hv="#bc4c00", hvsoft="#fff1e5", body="#eef1f4", bodyline="#6e7781", glass="#dbe4ec",
                  identified="#1757ac", probable="#6aabf1", unknown="#d8dee4"),
    "dark": dict(bg="#0d1117", edge="#30363d", ink="#f0f6fc", ink2="#9198a1", soft="#161b22", line="#6e7681",
                 bus29="#1f6feb", bus11="#007d5f", did="#bf3989", value="#b04a06", on="#1f6feb",
                 hv="#f0883e", hvsoft="#3a2413", body="#1c232c", bodyline="#8b949e", glass="#2b3643",
                 identified="#84b9f3", probable="#2370cd", unknown="#30363d"),
}

# Advance widths of Helvetica-like fonts, in thousandths of the size: enough to
# wrap and place text without a font file.
CHARS = "".join(chr(c) for c in range(32, 127)) + NBSP + "àâçéèêîôûÀÉ«»×→"
REGULAR = """278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556
278 278 584 584 584 556 1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667
944 667 667 611 278 278 278 469 556 333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500
278 556 500 722 500 500 500 334 260 334 584 278 556 556 500 556 556 556 278 556 556 667 667 556 556 584 1000"""
BOLD = """278 333 474 556 556 889 722 238 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556
333 333 584 584 584 611 975 722 722 722 722 667 611 778 722 278 556 722 611 833 722 778 667 778 722 667 611 722 667
944 667 667 611 333 278 333 584 556 333 556 611 556 611 556 333 611 611 278 278 556 278 889 611 611 611 611 389 556
333 611 556 778 556 556 500 389 280 389 584 278 556 556 556 556 556 556 278 611 611 722 667 556 556 584 1000"""
WIDTHS = {False: dict(zip(CHARS, map(int, REGULAR.split()))), True: dict(zip(CHARS, map(int, BOLD.split())))}


def text_width(text, size, bold=False, mono=False):
    if mono:
        return len(text) * size * 0.6
    return sum(WIDTHS[bold][c] for c in text) * size / 1000


def whole(x):
    """Coordinates are written as whole units: shorter files, and no decimals that the privacy check takes for readings."""
    return str(int(x + 0.5))


def number(n):
    return f"{n:,}".replace(",", NBSP)


class Figure:
    """A column of SVG elements; colours are names, replaced when a theme is written."""

    def __init__(self, title, description):
        self.title, self.description, self.items, self.height = title, description, [], 0

    @staticmethod
    def paint(fill, stroke, width):
        out = ' fill="none"' if fill is None else f' fill="{{{fill}}}"'
        return out + (f' stroke="{{{stroke}}}" stroke-width="{width}"' if stroke else "")

    def raw(self, element):
        self.items.append(element)

    def rect(self, x, y, w, h, fill=None, stroke=None, r=0, width=1):
        x, y, right, bottom = (int(v + 0.5) for v in (x, y, x + w, y + h))
        self.raw(f'<rect x="{x}" y="{y}" width="{max(right - x, 1)}" height="{bottom - y}" rx="{r:g}"{self.paint(fill, stroke, width)}/>')

    def circle(self, x, y, r, fill=None, stroke=None, width=1):
        self.raw(f'<circle cx="{whole(x)}" cy="{whole(y)}" r="{r:g}"{self.paint(fill, stroke, width)}/>')

    def path(self, d, fill=None, stroke=None, width=1, opacity=None):
        extra = f' opacity="{opacity}"' if opacity else ""
        self.raw(f'<path d="{d}"{self.paint(fill, stroke, width)} stroke-linecap="round" stroke-linejoin="round"{extra}/>')

    def text(self, x, y, text, size=12, colour="ink", bold=False, mono=False, anchor=None, white=False):
        fill = "#ffffff" if white else f"{{{colour}}}"
        extra = (f' text-anchor="{anchor}"' if anchor else "") + (' font-weight="600"' if bold else "") + (' class="m"' if mono else "")
        self.raw(f'<text x="{whole(x)}" y="{whole(y)}" font-size="{size:g}" fill="{fill}"{extra}>{html.escape(text, quote=False)}</text>')

    def paragraph(self, x, y, text, width, size=12, colour="ink", leading=None, bold=False):
        leading, line = leading or round(size * 1.4, 1), ""
        for word in text.split(" "):
            longer = f"{line} {word}".strip()
            if line and text_width(longer, size, bold) > width * 0.92:   # margin: fonts differ from one device to another
                self.text(x, y, line, size, colour, bold)
                y, line = y + leading, word
            else:
                line = longer
        self.text(x, y, line, size, colour, bold)
        return y + leading

    def chip(self, x, y, address, height=16):
        x, w = int(x + 0.5), 2 * round(text_width(address, 11, mono=True) / 2 + 4.5)
        self.rect(x, y, w, height, "bus29" if len(address) == 2 else "bus11", r=4)
        self.text(x + w / 2, y + height - 4.4, address, 11, mono=True, bold=True, anchor="middle", white=True)
        return x + w + 4

    def badge(self, x, y, n):
        self.circle(x, y, 9, "ink", "bg", 1.5)
        self.text(x, y + 4, str(n), 11, "bg", bold=True, anchor="middle")

    def legend(self, x, y, entries):
        for colour, label in entries:
            self.rect(x, y - 8, 10, 10, colour, r=2)
            self.text(x + 14, y + 1, label, 11.5)
            x += text_width(label, 11.5) + 28

    def arrow_down(self, y):
        self.path(f"M180 {whole(y)}v16m-5 -5l5 5l5 -5", stroke="line", width=1.6)

    def head(self, subtitle):
        y = self.paragraph(16, 28, self.title, WIDTH - 32, 17, bold=True, leading=21)
        return self.paragraph(16, y - 1, subtitle, WIDTH - 32, 12, "ink2") + 2

    def foot(self, y, notes):
        self.path(f"M16 {whole(y)}H{WIDTH - 16}", stroke="edge")
        y += 17
        for note in notes:
            y = self.paragraph(16, y, note, WIDTH - 32, 11, "ink2", leading=15) + 3
        self.height = int(y - 2)

    def svg(self, theme):
        body = "\n".join(self.items)
        for name, value in theme.items():
            body = body.replace(f"{{{name}}}", value)
        assert "{" not in body
        w, h = WIDTH, self.height
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:g}" width="{w * SCALE:g}" height="{whole(h * SCALE)}" '
                f'role="img" aria-labelledby="t d" font-family="{SANS}">\n'
                "<!-- Generated by tools/build_figures.py. Do not edit by hand. -->\n"
                f'<title id="t">{html.escape(self.title)}</title>\n<desc id="d">{html.escape(self.description)}</desc>\n'
                f"<style>.m{{font-family:{MONO}}}</style>\n"
                f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1:g}" rx="8" fill="{theme["bg"]}" stroke="{theme["edge"]}"/>\n'
                f"{body}\n</svg>\n")


# ------------------------------------------------------------------ data

with open(ROOT / "data" / "pids-29bit.csv", encoding="utf-8", newline="") as handle:
    DIDS = list(csv.DictReader(handle))
with open(ROOT / "data" / "ecus.csv", encoding="utf-8", newline="") as handle:
    ADDRESSES = sorted(r["renault_address"] if r["bus"] == "29-bit" else r["request_id"] for r in csv.DictReader(handle))
BY_ECU = Counter((r["ecu"], r["status"]) for r in DIDS)
TOTAL = Counter(r["status"] for r in DIDS)
MEASURED = [r for r in DIDS if r["evidence"] == "measured"]
KNOWN = TOTAL["identified"] + TOTAL["probable"]


# ------------------------------------------------------------------ figures
# In each figure, _(english, french) picks the text of the language being written.

def car(_):
    f = Figure(_("Parts of the car and their ECUs", "Les organes et leurs calculateurs"),
               _("Side view of a small car with ten numbered marks. For each mark, the addresses of the related ECUs.",
                 "Petite voiture vue de côté, avec dix repères numérotés. Pour chacun, les adresses des calculateurs liés."))
    top = f.head(_("A mark shows a part of the car. The list then gives the related ECUs, not where they sit.",
                   "Un repère montre un organe. La liste donne ensuite les calculateurs liés, pas leur emplacement."))
    f.raw(f'<g transform="translate(2 {whole(top - 6)})">')
    # body, windows, lines, lights
    f.path("M27 143 Q19 141 19 131 L20 107 Q21 92 36 89 Q66 82 100 80 L141 47 Q148 41 162 40.5 L262 41 Q285 41.5 293 50 "
           "L317 82 Q331 85 333 95 L336 129 Q336 142 327 143 L319 143 A30.5 30.5 0 0 0 259 143 L114 143 "
           "A30.5 30.5 0 0 0 54 143 Z", "body", "bodyline", 1.8)
    f.path("M114 80 L146 54 Q150 50.5 158 50.5 L203 50 L203 80 Z", "glass", "bodyline")
    f.path("M210 80 L210 50 L262 50.5 Q276 50.5 282 58 L298 80 Z", "glass", "bodyline")
    f.path("M206.5 84V130 M116 85 Q117 108 124 126", stroke="bodyline", width=0.9)
    f.path("M22 98 L36 96 L34 103 L21 105 Z", "glass", "bodyline")
    f.path("M327 92 L333 94 L334 106 L329 106 Z", "glass", "bodyline")
    # high voltage: traction battery, motor, charging socket; then the 12 V battery
    f.rect(130, 129, 122, 16, "hvsoft", "hv", 3, 2)
    f.rect(44, 94, 42, 17, "hvsoft", "hv", 4, 2)
    f.rect(102, 97, 12, 12, "hvsoft", "hv", 3, 2)
    f.rect(90, 86, 13, 8, "bg", "bodyline", 2, 1.4)
    # radar, camera, dashboard, steering wheel, seats, rear sensor
    f.rect(19.5, 118, 5, 12, "bodyline", r=1.5)
    f.rect(144, 55, 7, 6, "bodyline", r=1.5)
    f.path("M118 87 H131 Q136 87 134 92 L129 99 H121", "glass", "bodyline", 1.4)
    f.path("M139 80 L148 94", stroke="bodyline", width=2.6)
    f.path("M166 108 L184 108 L192 74 M225 108 L243 108 L251 74", stroke="bodyline", width=4, opacity=0.55)
    f.circle(333, 122, 3.4, "bodyline")
    for x in (84, 289):
        f.circle(x, 142, 26.5, "bg", "bodyline", 1.6)
        f.circle(x, 142, 17, "body", "bodyline", 1.2)
        f.circle(x, 142, 3, "bodyline")
    f.path("M8 169H350", stroke="line")
    marks = [("22 12", "V116", None), ("58 12", "V97", (58, 97)), ("96 12", "V85", (96, 85)), ("123 12", "V92", (123, 92)),
             ("147 12", "V56", None), ("176 12", "V74L145 88", (145, 88)), ("84 190", "V158", (84, 158)),
             ("120 190", "V126L109 104", (109, 104)), ("191 190", "V145", (191, 145)), ("333 190", "V126", None)]
    for start, line, dot in marks:
        f.path(f"M{start}{line}", stroke="ink")
        if dot:
            f.circle(*dot, 2.2, "ink", "bg", 0.8)
    for n, (start, line, dot) in enumerate(marks, 1):
        f.badge(*map(float, start.split()), n)
    f.raw("</g>")
    y = top + 216
    label = _("Addresses:", "Adresses :")
    f.text(16, y + 1, label, 11.5)
    f.legend(28 + text_width(label, 11.5), y, [("bus29", _("29-bit bus", "bus 29 bits")), ("bus11", _("11-bit bus", "bus 11 bits"))])
    y += 18
    parts = [
        (_("Front radar", "Radar avant"), [("", "723")]),
        (_("Motor", "Moteur"), [(_("inverter", "onduleur"), "DF")]),
        (_("12 V battery", "Batterie 12 V"), [("distribution", "74D")]),
        (_("Dashboard", "Planche de bord"), [(_("screen", "écran"), "714"), (_("cluster", "combiné"), "743"), (_("climate", "climatisation"), "744")]),
        (_("Front camera", "Caméra avant"), [("", "7DC")]),
        (_("Steering wheel", "Volant"), [(_("power steering", "direction assistée"), "742")]),
        (_("Wheels", "Roues"), [(_("brakes, ABS, ESC", "freins, ABS, ESC"), "2D")]),
        (_("Charging socket", "Prise de charge"), [(_("charger", "chargeur"), "DD"), ("modem", "7D8")]),
        (_("Traction battery", "Batterie de traction"), [(_("management", "gestion"), "DB"), (_("insulation", "isolement"), "DC")]),
        (_("Bumpers", "Pare-chocs"), [(_("parking aid", "stationnement"), "74E")]),
    ]
    for n, (part, ecus) in enumerate(parts, 1):
        f.badge(25, y + 4, n)
        f.text(42, y + 8, part, 12.5, bold=True)
        x = 51 + text_width(part, 12.5, True) * 1.05
        for role, address in ecus:
            w = text_width(role, 12) * 1.07
            if x + w + 40 > WIDTH - 14:
                x, y = 42, y + 20
            if role:
                f.text(x, y + 8, role, 12, "ink2")
                x += w + 5
            x = f.chip(x, y - 4.5, address) + 5
        y += 23
    f.rect(16, y, WIDTH - 32, 143, "soft", "edge", 6)
    f.text(26, y + 19, _("No mark on this drawing", "Sans repère sur ce dessin"), 12.5, bold=True)
    others = [("DA", _("supervisor", "superviseur")), ("D4", _("gateway", "passerelle")), ("98", _("thermal?", "thermique ?")),
              ("70C", _("chassis?", "châssis ?")), ("745", _("body", "habitacle")), ("752", "airbags"),
              ("799", _("hands-free access", "accès mains libres")), ("7CA", _("telematics", "télématique")),
              ("73F", _("pedestrian sounder", "bruiteur piétons")), ("7AA", _("phone charger", "recharge téléphone")),
              ("7F1", _("unidentified", "non identifié"))]
    for i, (address, role) in enumerate(others):
        row = y + 29 + (i % 6) * 18.5
        x = f.chip(26 + (i // 6) * 150, row, address, 15)
        f.text(x + 2, row + 11.6, role, 12)
    assert sorted([a for _part, ecus in parts for _role, a in ecus] + [a for a, _role in others]) == ADDRESSES
    f.foot(y + 157, [_("Orange: high voltage. Positions are schematic. Wiring and ECU locations were not surveyed.",
                       "Orange : haute tension. Organes placés pour le principe. Câblage et emplacement des calculateurs non relevés."),
                     _("Recorded on one car, at one software level.", "Relevé sur une seule voiture, à un seul niveau de logiciel.")])
    return f


def coverage(_):
    f = Figure(_("What the eight 29-bit ECUs let you read", "Ce que les huit calculateurs 29 bits laissent lire"),
               _("Stacked bars: identified, probable and unknown DIDs of each 29-bit ECU.",
                 "Barres empilées : DIDs identifiés, probables et inconnus de chaque calculateur 29 bits."))
    y = f.head(_(f"{number(len(DIDS))} identifiers (DIDs) answer. {number(KNOWN)} have an identified or probable meaning.",
                 f"{number(len(DIDS))} numéros de lecture (DIDs) répondent. {number(KNOWN)} ont un sens identifié ou probable."))
    f.legend(16, y + 8, [("identified", _("identified ", "identifiés ") + number(TOTAL["identified"])),
                         ("probable", _("probable ", "probables ") + number(TOTAL["probable"])),
                         ("unknown", _("unknown ", "inconnus ") + number(TOTAL["unknown"]))])
    y += 34
    names = {"DA": _("Supervisor", "Superviseur"), "DF": _("Motor inverter", "Onduleur du moteur"), "DB": _("Battery (BMS)", "Batterie (BMS)"),
             "2D": _("Brakes", "Freins"), "DD": _("Charger", "Chargeur"), "D4": _("Gateway", "Passerelle"),
             "DC": _("Battery, insulation", "Batterie, isolement"), "98": _("Thermal?", "Thermique ?")}
    counts = {ecu: [BY_ECU[ecu, s] for s in ("identified", "probable", "unknown")] for ecu in names}
    assert sum(map(sum, counts.values())) == len(DIDS)
    longest = max(map(sum, counts.values()))
    for ecu in sorted(names, key=lambda e: -sum(counts[e])):
        total = sum(counts[ecu])
        x = f.chip(16, y - 12, ecu)
        f.text(x + 2, y, names[ecu], 12.5, bold=True)
        f.text(WIDTH - 16, y, _(f"{sum(counts[ecu][:2])} of {number(total)}", f"{sum(counts[ecu][:2])} sur {number(total)}"), 12, "ink2", anchor="end")
        bar = (WIDTH - 32) * total / longest
        f.raw(f'<clipPath id="c{ecu}"><path d="M16 {whole(y + 8)}h{whole(bar - 4)}a4 4 0 0 1 4 4v4a4 4 0 0 1 -4 4h-{whole(bar - 4)}z"/></clipPath><g clip-path="url(#c{ecu})">')
        x = 16
        for n, status in zip(counts[ecu], ("identified", "probable", "unknown")):
            w = bar * n / total
            f.rect(x, y + 8, w if status == "unknown" else max(w - 1.5, 1), 12, status)
            x += w
        f.raw("</g>")
        y += 42
    f.foot(y - 8, [_("On the right, those with a meaning, out of the total. A probable meaning may be only a lead, and identified does not mean measured.",
                     "À droite, ceux qui ont un sens, sur le total. Un sens probable peut n'être qu'une piste, et identifié ne veut pas dire mesuré."),
                   _("The 11-bit bus is not counted, its inventory is not published. One car, one software level.",
                     "Le bus 11 bits n'est pas compté, son inventaire n'est pas publié. Une seule voiture, un seul niveau de logiciel.")])
    return f


def request(_):
    row, = [r for r in DIDS if (r["ecu"], r["did"]) == ("DB", "9002")]
    assert row["request_id"] == "18DADBF1" and row["length_bytes"] == "2"
    assert row["example"] == "0x1388 -> 50 %" and row["decoding_en"].startswith("raw x 0.01") and 0x1388 == 5000
    f = Figure(_("Reading a value, step by step", "Lire une valeur, pas à pas"),
               _("A request sent to the BMS, its answer, then the calculation of the value. The data bytes are made up.",
                 "Une question envoyée au BMS, sa réponse, puis le calcul de la valeur. Les octets de données sont inventés."))
    y = f.head(_("Asking the battery for its user state of charge. The value is made up for the example.",
                 "Demander à la batterie sa charge utilisateur. La valeur est inventée pour l'exemple."))

    def strip(y, name, cells):
        f.text(16, y, name, 12.5, bold=True)
        y += 18
        split = 16 + sum(c[3] for c in cells[:3]) + 10
        for start, end, label in ((16, split, _("address", "adresse")), (split + 5, WIDTH - 16, "message")):
            middle, half = (start + end) / 2, text_width(label, 11) / 2 + 7
            f.path(f"M{whole(start + 1)} {whole(y)}v5m0 -5H{whole(middle - half)}M{whole(middle + half)} {whole(y)}H{whole(end - 1)}v5", stroke="line")
            f.text(middle, y + 3.5, label, 11, "ink2", anchor="middle")
        y, x = y + 9, 16
        for code, line1, line2, w, colour in cells:
            f.rect(x, y, w, 32, colour or "soft", None if colour else "edge", 5)
            f.text(x + w / 2, y + 21.5, code, 15, mono=True, bold=True, anchor="middle", white=bool(colour))
            f.text(x + w / 2, y + 47, line1, 11.5, anchor="middle")
            if line2:
                f.text(x + w / 2, y + 61, line2, 11.5, anchor="middle")
            x += w + 5
        assert x == WIDTH - 11
        return y + 61

    prefix = _("prefix", "préfixe")
    y = strip(y + 8, _("The request", "La question"), [
        ("18DA", prefix, "", 66, None), ("DB", _("to:", "à qui :"), _("the battery", "la batterie"), 64, "bus29"),
        ("F1", _("from:", "de qui :"), _("the tool", "l'outil"), 52, None), ("22", _("read one", "lire une"), _("item", "donnée"), 54, None),
        ("9002", _("which one:", "laquelle :"), _("the charge", "la charge"), 72, "did")])
    f.arrow_down(y + 10)
    y = strip(y + 44, _("The answer", "La réponse"), [
        ("18DA", prefix, "", 57, None), ("F1", _("to:", "à qui :"), _("the tool", "l'outil"), 44, None),
        ("DB", _("from:", "de qui :"), _("the battery", "la batterie"), 61, "bus29"), ("62", _("answer", "réponse"), _("to 22", "à 22"), 45, None),
        ("9002", _("same", "même"), _("item", "donnée"), 48, "did"), ("1388", _("raw", "valeur"), _("value", "brute"), 48, "value")])
    f.arrow_down(y + 10)
    y += 44
    f.text(16, y, _("The calculation", "Le calcul"), 12.5, bold=True)
    y += 9
    f.rect(16, y, WIDTH - 32, 50, "soft", "edge", 6)
    f.rect(25, y + 7, 62, 21, "value", r=4)
    f.text(56, y + 22, "0x1388", 15, mono=True, bold=True, anchor="middle", white=True)
    for x, text, size in ((136, number(5000), 15), (218, _("× 0.01", "× 0,01"), 15), (302, "50 %", 17)):
        f.text(x, y + 22, text, size, bold=True, anchor="middle")
    for x, label in ((56, _("hexadecimal", "hexadécimal")), (136, _("decimal", "décimal")), (218, _("formula", "formule")), (302, _("user", "utilisateur"))):
        f.text(x, y + 40, label, 11.5, "ink2", anchor="middle")
    for x in (102, 259):
        f.text(x, y + 22, "→", 15, "ink2", anchor="middle")
    f.foot(y + 68, [_("The formula comes from the sheet of the ECU DB. This is the user state of charge, not the one of the dashboard.",
                      "La formule vient de la fiche du calculateur DB. C'est la charge utilisateur, pas celle du tableau de bord."),
                    _("In this repository, this address is written 18DADBF1 and this message 229002. Service 22 reads and changes nothing.",
                      "Dans ce dépôt, cette adresse s'écrit 18DADBF1 et ce message 229002. Le service 22 lit et ne modifie rien.")])
    return f


def method(_):
    f = Figure(_("From a raw number to its meaning", "D'un nombre brut à son sens"),
               _("The four steps of the method, and what each one gives.",
                 "Les quatre étapes de la méthode, et ce que chacune donne."))
    y = f.head(_("The four steps of the method, and what each one gives.",
                 "Les quatre étapes de la méthode, et ce que chacune donne."))
    on29 = sum(len(a) == 2 for a in ADDRESSES)
    ecus = len(ADDRESSES) - 1   # 7F1 answers without naming itself
    assert "7F1" in ADDRESSES and on29 == len({r["ecu"] for r in DIDS}) == 8
    assert all(r["status"] != "unknown" for r in MEASURED)
    steps = [
        (_("Find the ECUs", "Trouver les calculateurs"), _(f"{ecus}, of which {on29} on 29 bits", f"{ecus}, dont {on29} en 29 bits"), 0,
         _("Query each address, note which ones answer.", "Interroger chaque adresse, noter qui répond.")),
        (_("List what can be read", "Lister ce qui se lit"), number(len(DIDS)) + _(" identifiers", " identifiants"), len(DIDS),
         _(f"Try the {number(65536)} possible numbers on these eight. Keep the ones that answer.",
           f"Essayer les {number(65536)} numéros possibles sur ces huit-là. Garder ceux qui répondent.")),
        (_("Propose a meaning", "Proposer un sens"), number(KNOWN) + _(" with a meaning", " avec un sens"), KNOWN,
         _("Start from open sources, standards or logs. Each meaning gets a confidence index.",
           "Partir des sources ouvertes, des normes ou des relevés. Chaque sens reçoit un indice de certitude.")),
        (_("Check on the car", "Vérifier sur la voiture"), number(len(MEASURED)) + _(" measured", " mesurés"), len(MEASURED),
         _("Drive, charge, work one control at a time, and compare with what the car displays.",
           "Rouler, charger, actionner une commande à la fois, et comparer à ce que la voiture affiche.")),
    ]
    heights, bar = (52, 92, 92, 90), WIDTH - 60
    f.path(f"M25 {whole(y + 14)}V{whole(y + 14 + sum(heights[:3]))}", stroke="edge", width=2)
    for n, ((name, result, count, how), height) in enumerate(zip(steps, heights), 1):
        f.circle(25, y + 10, 10, "ink", "bg", 2)
        f.text(25, y + 14.2, str(n), 12, "bg", bold=True, anchor="middle")
        f.text(44, y + 14, name, 13.5, bold=True)
        f.text(WIDTH - 16, y + 14, result, 12.5, bold=True, anchor="end")
        if count:
            f.rect(44, y + 22, bar, 9, "unknown", r=4)
            f.rect(44, y + 22, bar * count / len(DIDS), 9, "ink2", r=4)
        f.paragraph(44, y + (46 if count else 32), how, bar, 12, "ink2", leading=16)
        y += height
    y -= 4
    f.rect(16, y, WIDTH - 32, 46, "soft", "edge", 6)
    f.text(26, y + 18, _("When a measurement contradicts the meaning", "Quand la mesure contredit le sens"), 12.5, bold=True)
    f.text(26, y + 35, _("The meaning is withdrawn, and the reason is kept.", "Il est retiré, et la raison reste notée."), 12, "ink2")
    probable = sum(r["status"] == "probable" for r in MEASURED)
    f.foot(y + 60, [_(f"{probable} of the {len(MEASURED)} measured are still classed as probable.", f"{probable} des {len(MEASURED)} mesurés restent classés probables."),
                    _("Steps 2 to 4: 29-bit bus only. One car, one software level.", "Étapes 2 à 4 : bus 29 bits seul. Une seule voiture, un seul niveau de logiciel.")])
    return f


def charging(_):
    f = Figure(_("Charging, seen by the supervisor", "La charge, vue par le superviseur"),
               _("Grid: five identifiers of the supervisor DA and their value in five charging situations.",
                 "Grille : cinq identifiants du superviseur DA et leur valeur dans cinq situations de charge."))
    y = f.head(_("Five identifiers of the ECU DA, logged over several charges. Filled cell: the state is true.",
                 "Cinq numéros de lecture du calculateur DA, relevés sur plusieurs charges. Case pleine : état vrai."))
    left, cell = 125, 43.8
    y += 10
    for first, span, label in ((0, 1, _("Flap", "Trappe")), (1, 2, _("AC plug", "Prise AC")), (3, 2, _("DC plug", "Prise rapide"))):
        f.text(left + cell * (first + span / 2), y, label, 11, bold=True, anchor="middle")
        if span > 1:
            f.path(f"M{whole(left + cell * first + 3)} {whole(y + 5)}H{whole(left + cell * (first + span) - 3)}", stroke="line")
    for i, label in enumerate((_("open", "ouverte"), _("waiting", "attente"), _("active", "charge"), _("active", "charge"), _("ended", "finie"))):
        f.text(left + cell * (i + 0.5), y + 18, label, 11, "ink2", anchor="middle")
    y += 27
    # states as described in the notes of data/pids-29bit.csv
    grid = [("3058", _("Flap open", "Trappe ouverte"), "11111"), ("305A", _("Plug inserted", "Prise branchée"), "01122"),
            ("304B", _("Charge requested", "Charge demandée"), "01110"), ("3050", _("Charge active", "Charge active"), "00110"),
            ("30A2", _("Phase code", "Code de phase"), "61332")]
    for did, name, values in grid:
        f.text(16, y + 15, name, 11.5, bold=True)
        f.text(16, y + 30, did, 12, "ink2", mono=True)
        for i, value in enumerate(values):
            code, x = did == "30A2", left + cell * i
            on = value != "0" and not code
            f.rect(x + 1.5, y, cell - 3, 34, "on" if on else "soft", None if on else "edge", 5)
            f.text(x + cell / 2, y + 22, value, 15, "ink" if code else "ink2", bold=value != "0", anchor="middle", white=on)
        y += 41
    y += 8
    f.rect(16, y, WIDTH - 32, 106, "soft", "edge", 6)
    f.text(26, y + 18, _("Which one to read?", "Lequel lire ?"), 12.5, bold=True)
    row = y + 36
    for did, advice in (("3050", _("Charge in progress, AC or DC. Back to 0 when the current stops.", "Charge en cours, AC ou rapide. Retour à 0 quand le courant s'arrête.")),
                        ("305A", _("Plug type: 1 AC, 2 DC.", "Type de prise : 1 AC, 2 rapide.")),
                        ("304B", _("Best avoided: goes to 1 before the charge.", "À éviter : passe à 1 avant la charge."))):
        f.text(26, row, did, 12, bold=True, mono=True)
        row = f.paragraph(64, row, advice, WIDTH - 100, 12, leading=15) + 3
    status = {r["did"]: r["status"] for r in DIDS if r["ecu"] == "DA"}
    probable = [did for did, _name, _values in grid if status[did] == "probable"]
    assert len(probable) > 1, "figure charging: rewrite the last note"
    listed = ", ".join(probable[:-1]) + _(" and ", " et ") + probable[-1]
    f.foot(y + 120, [_("AC charge over, plug still in (one log): 304B stays at 1, 3050 reads 0. One static scan read 3050 at 1.",
                       "Charge AC finie, prise branchée (un relevé) : 304B reste à 1, 3050 lit 0. Un balayage a lu 3050 à 1."),
                     _(f"First column read twice, meaning of the 6 uncertain. {listed} are still classed as probable. One car.",
                       f"Première colonne lue deux fois, sens du 6 incertain. {listed} restent classés probables. Une seule voiture.")])
    return f


def levels(_):
    law = "> displayed = (user - 3.45) / 0.94, rounded"
    assert law in (ROOT / "docs" / "en" / "04-findings.md").read_text(encoding="utf-8"), "figure levels: the law has changed"
    f = Figure(_("One battery, three percentages", "Une batterie, trois pourcentages"),
               _("Two gauges side by side, user and displayed, with example values on the same line. On the left, the gap of the real one.",
                 "Deux jauges côte à côte, utilisateur et affichée, avec des valeurs d'exemple sur une même ligne. À gauche, l'écart de la réelle."))
    y = f.head(_("Three states of charge. Computed examples: on one line, the same moment.",
                 "Trois niveaux de charge. Exemples calculés : sur une même ligne, le même instant."))
    real, user, shown = 75, 180, 281   # centres of the columns
    y += 10
    for x, name, scope in ((real, _("Real", "Réelle"), _("whole battery", "toute la batterie")),
                           (user, _("User", "Utilisateur"), _("part you can use", "part utilisable")),
                           (shown, _("Displayed", "Affichée"), _("dashboard", "tableau de bord"))):
        f.text(x, y, name, 13.5, bold=True, anchor="middle")
        f.text(x, y + 15, scope, 11, "ink2", anchor="middle")
    for x, did in ((real, "9001"), (user, "9002")):
        f.text(f.chip(x - 28, y + 22, "DB") + 1, y + 34, did, 12, "ink2", mono=True)
    f.text(real, y + 53, _("gap from the user", "écart avec l'utilisateur"), 11, "ink2", anchor="middle")
    f.rect(shown - 40, y + 22, 80, 16, None, "ink2", 8)
    f.text(shown, y + 34, _("experimental", "expérimental"), 11, "ink2", anchor="middle")
    top, unit, half = y + 65, 2.8, 17

    def at(percent):
        return top + (100 - percent) * unit

    def hollow(x, y, w, h, fill, stroke):   # computed, never logged
        f.path(f"M{whole(x)} {whole(y)}h{whole(w)}v{whole(h)}h-{whole(w)}z", fill, stroke)
        f.items[-1] = f.items[-1].replace("/>", ' stroke-dasharray="3 2"/>')

    # user gauge, with the two ends that the dashboard does not show
    low, high = 3, 97
    f.path(f"M{user - half} {whole(at(high))}V{whole(at(100) + 5)}a5 5 0 0 1 5 -5h{2 * half - 10}a5 5 0 0 1 5 5V{whole(at(high))}z", "hv")
    f.rect(user - half, at(high), 2 * half, at(low) - at(high), "on")
    hollow(user - half, at(low), 2 * half, at(0) - at(low), "hvsoft", "hv")
    # displayed gauge: read from 4 to 100 %, extended below
    read = 4 * 0.94 + 3.45
    f.rect(shown - half, at(high), 2 * half, at(read) - at(high), "ink2", r=5)
    f.rect(shown - half, at(read) - 6, 2 * half, 6, "ink2")
    hollow(shown - half, at(read), 2 * half, at(low) - at(read), "soft", "ink2")
    for percent in (97, 75, 57, 30, 10, 3):
        figure = min(100, max(0, int((percent - 3.45) / 0.94 + 0.5)))
        known, line = percent > read, at(percent)
        for x, value in ((user, percent), (shown, figure)):
            f.text(x + half + 6, line + 4.5, f"{value}{NBSP}%", 13, "ink" if known else "ink2", bold=known)
        f.path(f"M{user + half + 42} {whole(line)}H{shown - half - 4}", stroke="line")
    # real: no fixed scale, only a gap with the user one
    for start, end, lines in ((100, 88, (_("1 to 2 points", "1 à 2 points"), _("lower", "de moins"))),
                              (88, 80, (_("sign change: 80-88 %?", "inversion : 80-88 % ?"),)),
                              (80, read, (_("0 to 5 points", "0 à 5 points"), _("higher", "de plus"))),
                              (read, 0, (_("not logged", "non relevé"),))):
        a, b, seen = at(start) + 1.5, at(end) - 1.5, len(lines) > 1
        f.path(f"M{user - half - 14} {whole(a)}h6V{whole(b)}h-6", stroke="ink" if seen else "line")
        for i, text in enumerate(lines):
            f.text(user - half - 20, (a + b) / 2 + 4 + (i - (len(lines) - 1) / 2) * 15, text, 12 if seen else 11,
                   "ink" if seen else "ink2", bold=seen and not i, anchor="end")
    y = at(0) + 24
    f.rect(16, y - 9, 10, 10, "hv", r=2)
    y = f.paragraph(32, y, _("Margin of about 3 points that the dashboard does not show. Charging went on after 100 % displayed (one charge logged).",
                             "Marge d'environ 3 points que le tableau de bord ne montre pas. La recharge a continué après 100 % affichés (une charge relevée)."), WIDTH - 48, 12, leading=16)
    hollow(16, y - 6, 10, 10, "soft", "ink2")
    y = f.paragraph(32, y + 3, _("Dashes, below 4 % displayed: computed, never logged.",
                                 "Tirets, sous 4 % affichés : calculé, jamais relevé."), WIDTH - 48, 12, leading=16) + 2
    f.rect(16, y, WIDTH - 32, 104, "soft", "edge", 6)
    f.text(26, y + 18, _("Which one to read?", "Laquelle lire ?"), 12.5, bold=True)
    row = f.paragraph(26, y + 35, _("The user one: read directly, in very fine steps. This is the recommended value.",
                                    "La charge utilisateur : lue directement, par pas très fins. C'est la valeur recommandée."), WIDTH - 52, 12, leading=15)
    f.text(26, row + 5, _("On the car studied, the displayed one is computed:", "Sur la voiture étudiée, l'affichée se calcule :"), 12)
    f.text(26, row + 22, _("(user - 3.45) / 0.94, rounded, 100 at most", "(utilisateur - 3,45) / 0,94, arrondie, 100 au plus"), 12, bold=True)
    f.foot(y + 118, [_("Experimental law, fitted and checked on a single car. Do not use it on another one without checking it.",
                       "Loi expérimentale, ajustée et contrôlée sur une seule voiture. Ne pas l'employer sur une autre sans la contrôler."),
                     _("The gap between real and user depends on the level, and probably on the temperature. Close to full: a single charge logged.",
                       "L'écart entre réelle et utilisateur dépend du niveau et sans doute de la température. Près du plein : une seule charge relevée.")])
    return f


def main():
    files = {}   # drawn first, written last: a failed check leaves the folders as they were
    for n, language in enumerate(("en", "fr")):
        folder = ROOT / "docs" / language / "figures"
        for draw in (car, coverage, request, method, charging, levels):
            figure = draw(lambda *texts: texts[n])
            for name, theme in THEMES.items():
                files[folder / f"{draw.__name__}-{name}.svg"] = figure.svg(theme)
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print("12 figures written, each in a light and a dark version")


if __name__ == "__main__":
    main()
