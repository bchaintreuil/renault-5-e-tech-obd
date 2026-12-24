# Notes for AI coding assistants

This repository documents what the OBD socket of the Renault 5 E-Tech electric lets you read: ECUs, readable identifiers (DIDs) and their decoding. It is public and meant for car owners and developers. Read [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/en/01-method.md](docs/en/01-method.md) before changing anything.

## Hard rules

1. **Never publish data that identifies a car or was read on a specific car.** No VIN, serial number (or fragment of one), position, registration number, owner name, odometer reading, counter, charge history, fault code, measurement sample or raw response bytes. This applies to files, commit messages, issue and pull request text. If the person you work with gives you raw scans or app recordings, analyse them outside the repository and bring back only the conclusion.
   - Describe evidence in words ("matches the Mode 01 pack voltage", "follows the announced selector changes in two logs").
   - Examples use made-up values and only illustrate a formula. The `example` column of the CSV is fictitious by design.
   - Allowed, because they describe the model: part numbers, software and hardware references, supplier codes, ECU network names (`F011`), diagnostic versions, state encodings (`2` = R), and characteristics of the model (92 cells in series).
   - Known traps: `F190` and `F802` return the VIN, `F18C` a serial number, `DD` `F010` part of a serial number. On the BMS, `DB` `901B`, `901C` and `901D` return identification numbers of the battery, `9282` on `DB` and `DC` the traceability of its board, and `DB` `925E` a vehicle identifier. On the thermal ECU, `98` `FE08` is a record that embeds the VIN, and `FE0A` next to it is treated the same way. On the brake ECU, `2D` `4B3A` is the traceability record of a sensor according to the definitions published for the Zoe. On most of the ECUs swept, some of `FD00` to `FD04` return 256 bytes that look random (keys, signatures or certificates?): private by default. On the gateway, `D4` `0112` and `F1F0` hold mileages of the car. Pelican archives hold the VIN in table `ZSESSION` of the log and in the file `metadata.json`. Car Scanner recordings may hold latitude and longitude.
   - Never sweep the 11-bit ECUs `745`, `799` and `7CA`, and do not read `7AA` `0106`: according to lists written for the Zoe, they serve personal data (vehicle number, card and SIM identifiers, codes, position). The alignment values of the radar `723` belong to one car.
2. **Read only.** Tools, scripts and procedures may send only UDS `22`, `3E 00` and OBD-II modes `01` and `09`. Do not add anything that writes, clears faults, runs routines or actuators, opens a diagnostic session or attempts security access, and do not explain how to.
3. **Do not overstate.** Results come from one car and one software level. Keep the status and confidence of each claim, and say what was not tested.

## Single source of truth

- `data/pids-29bit.csv` holds the status of every DID of the eight 29-bit ECUs, and only those. The 11-bit ECUs are identified, one of them (`70C`) was swept in full and another (`723`) in part, but no inventory is published for them: never present this file, or the figure of 2 761 DIDs, as the complete PID inventory of the car. The sheets in `docs/en/pids/` and `docs/fr/pids/` are generated: edit the CSV, run `python3 tools/build_sheets.py`, and commit the CSV and the sheets together. Never edit the sheets by hand.
- `data/ecus.csv` is the machine-readable ECU inventory; keep it consistent with `docs/*/02-ecus.md`.
- If a narrative document and the CSV disagree, fix the document.
- Totals quoted in the README files and in `docs/*/04-findings.md` (per ECU and overall) must be recomputed from the CSV after any status change.

## Statuses and evidence

Use the definitions of [docs/en/01-method.md](docs/en/01-method.md) and nothing else.

- `identified`: matching open source for the same ECU family with the same response length, or a standard, or confirmed in live logs against an independent reading. Index 5 when measured and cross-checked, or for standard identification data and structures checked on the scan; index 4 when it rests on a source alone or on announced actions alone.
- When the meaning rests on a source or a standard alone and no live log has checked the value, the notes end with "source only, not measured" or "standard only, not measured" (identification data and maps of DIDs excepted). Keep these words exact, so that the rows can be found by a search.
- `probable` with a confidence index from 1 to 5: 5 or 4 for a concordant source or a cross-check, 3 when the value equals a known measurement or follows announced actions in one or two logs, 2 or 1 when it is only plausible.
- `unknown`: everything else.
- Every identified or probable DID has a value in the `evidence` column: `measured` only when live logs or a repeated survey followed it and it behaved as its meaning says, otherwise `source` or `hypothesis`. Leave it empty for an unknown DID.
- A single static read is never enough to promote a DID. When a guess is contradicted, withdraw it and keep the reason in the notes.
- Names from the Zoe Ph2 (CanZE) carry over to the BMS (`DB`, `DC`) and, one by one and with caution, to the brake ECU (`2D`), where several scales, signs and zeros had to be corrected. Do not reuse them for the supervisor (`DA`), the inverter (`DF`) or the charger (`DD`), which reuse the DID numbers with other contents.

## Formulas

A formula reflects the nature of the value: signed only for signed quantities (current, motor speed), unsigned for an odometer, a voltage or a counter, even when the result would be the same. When a quantity can be read in several places (Mode 01, the supervisor `DA`, the ECU that produces it), no source has priority by principle: compare the readings on precision, reliability and speed, keep the best overall choice, and record the measurements behind it.

Notation: "raw" is the number formed by the data bytes, most significant first; bytes are numbered from 1 after the DID; "[bits a-b]" counts from the most significant bit, which is bit 0. "bit n" without brackets counts from the least significant bit of the byte or word (bit 0 = 0x01), and the mask is given in the formula. In the notes, `22xxxx` is a DID of the same ECU and `DADB 22xxxx` a DID of `DB`.

Three states of charge exist and must not be mixed up: real (`DB` `9001`), user (`DB` `9002`) and displayed (computed, in no DID). In French: charge réelle, charge utilisateur, charge affichée.

## Languages

English is the reference. Every document in `docs/en/` has a mirror in `docs/fr/` with the same file name and the same structure (same headings, tables and list items, line for line). `README.md` and `CONTRIBUTING.md` have `.fr.md` mirrors. The CSV has `_en` and `_fr` columns. Change both languages in the same commit. In French text, write "le propriétaire" for the owner of the studied car, never a name.

## Before committing

- Regenerate the sheets if the CSV changed.
- Check that relative links resolve and that the English and French versions still have the same structure.
- Search your diff for anything covered by rule 1.
- Run `python3 tools/check_privacy.py --staged` before each commit and `python3 tools/check_privacy.py --range main..HEAD` before pushing: it must refuse nothing. Give it your private patterns file with `--patterns`; that file never enters the repository. The script is a net, not a proof: read your diff too.
- Scripts stay standard-library where possible, mask the VIN and serial numbers by default, and keep a simulation mode that runs without a car.

## Upstream

This work builds on OBDb data. OBDb asks everyone who builds an app, tool or service with its data to get in touch before shipping, by email at obdb@clutch.engineering and in the Pelican Discord (https://discord.gg/AdJNJqF5vC). If you are helping someone do that, tell them once. Do not contact anyone yourself.
