#!/usr/bin/env python3
"""Regenerate the per-ECU sheets (docs/en/pids, docs/fr/pids) from data/pids-29bit.csv.

The CSV is the single source of truth for statuses: edit the CSV, then run

    python3 tools/build_sheets.py

Standard library only.
"""
import argparse
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "pids-29bit.csv"

ECUS = [
    # address, file stem, English title, French title, network name
    ("DB", "ecu-db-bms", "Traction battery BMS (LBC)", "BMS de la batterie de traction (LBC)", "RE2CADBMS3"),
    ("DC", "ecu-dc-bms2", "Secondary BMS entity, insulation (LBC2)", "Seconde entité BMS, isolement (LBC2)", "RE2CADBMS3"),
    ("DA", "ecu-da-supervisor", "EV supervisor (HEVC, Bosch)", "Superviseur VE (HEVC, Bosch)", "RBOSCHEVC3"),
    ("DD", "ecu-dd-charger-dcdc", "On-board charger and DC/DC", "Chargeur embarqué et DC/DC", "RZJEVDCDC2"),
    ("DF", "ecu-df-inverter", "Traction inverter (Vitesco)", "Onduleur de traction (Vitesco)", "RVITESPEB2"),
    ("2D", "ecu-2d-brake", "Integrated brake system, ABS/ESC (Continental MK C2)", "Freinage intégré, ABS/ESC (Continental MK C2)", "RCONTIEBA2"),
    ("98", "ecu-98-hvac2", "HVAC2, second thermal ECU", "HVAC2, second calculateur thermique", "RDENSHVAC2"),
    ("D4", "ecu-d4-gateway", "Secure gateway (Bosch S-GW)", "Passerelle sécurisée (Bosch S-GW)", "RBOSCSGW02"),
]

TEXT = {
    "en": {
        "title": "ECU 0x{a}: {t}",
        "intro": "Request `18DA{a}F1`, response `18DAF1{a}`, UDS service `22`. Network name (`F011`): `{n}`.",
        "count": "{n} DIDs answer: {i} identified, {p} probable, {u} unknown. Evidence for the first two: "
                 "{m} measured, {s} from a source or a standard alone, {h} hypotheses.",
        "evidence": {"measured": "measured", "source": "source", "hypothesis": "hypothesis"},
        "gen": "Generated from [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) by `tools/build_sheets.py`. Do not edit by hand. "
               "No value read on the car is published: the *Example* column holds made-up raw values that only illustrate the formula.",
        "sections": [("identified", "Identified"), ("probable", "Probable"), ("unknown", "Unknown")],
        "head_known": "| DID | Bytes | Confidence | Evidence | Meaning | Decoding | Example | Remarks |",
        "head_unknown": "| DID | Bytes | Remarks |",
        "other": "French version: [{f}](../../fr/pids/{f})",
    },
    "fr": {
        "title": "ECU 0x{a} : {t}",
        "intro": "Requête `18DA{a}F1`, réponse `18DAF1{a}`, service UDS `22`. Nom réseau (`F011`) : `{n}`.",
        "count": "{n} DIDs répondent : {i} identifiés, {p} probables, {u} inconnus. Preuve des deux premiers : "
                 "{m} mesurés, {s} connus par une source ou une norme seule, {h} hypothèses.",
        "evidence": {"measured": "mesuré", "source": "source", "hypothesis": "hypothèse"},
        "gen": "Généré depuis [`data/pids-29bit.csv`](../../../data/pids-29bit.csv) par `tools/build_sheets.py`. Ne pas modifier à la main. "
               "Aucune valeur relevée sur la voiture n'est publiée : la colonne *Exemple* contient des valeurs brutes inventées, qui illustrent seulement la formule.",
        "sections": [("identified", "Identifiés"), ("probable", "Probables"), ("unknown", "Inconnus")],
        "head_known": "| DID | Octets | Indice | Preuve | Signification | Décodage | Exemple | Remarques |",
        "head_unknown": "| DID | Octets | Remarques |",
        "other": "Version anglaise : [{f}](../../en/pids/{f})",
    },
}


def cell(text):
    return text.replace("|", "\\|")


def build(lang, rows):
    t = TEXT[lang]
    out_dir = ROOT / "docs" / lang / "pids"
    out_dir.mkdir(parents=True, exist_ok=True)
    for addr, stem, title_en, title_fr, netname in ECUS:
        mine = [r for r in rows if r["ecu"] == addr]
        by = {s: [r for r in mine if r["status"] == s] for s in ("identified", "probable", "unknown")}
        lines = [
            "# " + t["title"].format(a=addr, t=title_en if lang == "en" else title_fr),
            "",
            t["intro"].format(a=addr, n=netname),
            "",
            t["count"].format(n=len(mine), i=len(by["identified"]), p=len(by["probable"]), u=len(by["unknown"]),
                              **{e[0]: sum(r["evidence"] == e for r in mine) for e in t["evidence"]}),
            "",
            t["gen"],
            "",
            t["other"].format(f=stem + ".md"),
        ]
        for status, label in t["sections"]:
            group = by[status]
            if not group:
                continue
            lines += ["", "## %s (%d)" % (label, len(group)), ""]
            if status == "unknown":
                lines += [t["head_unknown"], "|---|---|---|"]
                for r in sorted(group, key=lambda r: r["did"]):
                    lines.append("| %s | %s | %s |" % (r["did"], r["length_bytes"], cell(r["notes_" + lang])))
            else:
                lines += [t["head_known"], "|---|---|---|---|---|---|---|---|"]
                key = lambda r: (-int(r["confidence"] or 0), r["did"])
                for r in sorted(group, key=key):
                    lines.append("| %s | %s | %s/5 | %s | %s | %s | %s | %s |" % (
                        r["did"], r["length_bytes"], r["confidence"], t["evidence"][r["evidence"]], cell(r["meaning_" + lang]),
                        cell(r["decoding_" + lang]), cell(r["example"]), cell(r["notes_" + lang])))
        (out_dir / (stem + ".md")).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    argparse.ArgumentParser(description=__doc__.split("\n")[0]).parse_args()
    with open(CSV_PATH, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for lang in ("en", "fr"):
        build(lang, rows)
    print("%d DIDs, %d sheets written" % (len(rows), 2 * len(ECUS)))


if __name__ == "__main__":
    main()
