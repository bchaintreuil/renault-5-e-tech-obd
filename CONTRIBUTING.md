# Contributing

*Version française : [CONTRIBUTING.fr.md](CONTRIBUTING.fr.md)*

Thank you for helping. This repository documents what the OBD socket of the Renault 5 E-Tech electric lets you read. Useful contributions include:

- confirming or contradicting a decoding on your own car;
- decoding an identifier that is still unknown;
- reporting what differs on another trim, battery, market, model year or software level;
- answering one of the [open questions](docs/en/08-open-questions.md);
- fixing an error or an unclear sentence in the documents.

New to this? The [contributor guide](docs/en/11-contributor-guide.md) goes step by step from a question to a confirmed reading, with Pelican and Car Scanner as examples, and says where to begin. To talk about it first, open a [Discussion](https://github.com/bchaintreuil/renault-5-e-tech-obd/discussions).

## Three rules

1. **Read only.** Contributions must come from read requests only (UDS `22`, `3E 00`, OBD-II modes `01` and `09`). Nothing that writes to an ECU, clears faults, drives an actuator, opens a session or bypasses security access will be accepted, neither as a result nor as a tool.
2. **No data that identifies a car.** Never post a VIN, a serial number, a position, a registration number, an odometer reading, a charge history or a fault list, in a pull request, an issue or an attachment. Raw scan files and app recordings contain such data: do not attach them. Describe the evidence in words ("matches the Mode 01 pack voltage") and use made-up values in examples. Part numbers, software references, supplier codes and ECU network names are welcome. Do not sweep the ECUs `745`, `799` and `7CA`, and do not read `7AA` `0106`: they may serve personal data (see [the 11-bit bus](docs/en/03-11-bit-bus.md)).
3. **Say how you know.** A decoding without evidence is a guess, and it will be recorded as one.

## Reporting a result

Open an issue or a pull request with:

- the vehicle: model year, trim, battery (comfort range 52 kWh or urban range 40 kWh), market;
- the software level of the ECU concerned, if you can read it (`F188`, `F195`), since a DID may change between software levels;
- the ECU address and the DID;
- the vehicle state (ignition off, ready to drive, driving, AC charging, DC charging);
- the proposed meaning and decoding, with the unit;
- the evidence: what the value was compared with (dashboard, a standard Mode 01 PID, another ECU), over how many recordings, and which actions it followed;
- the tool and adapter used.

## Editing the inventory

- [`data/pids-29bit.csv`](data/pids-29bit.csv) is the single source of truth for the statuses of the 29-bit DIDs (no inventory is published for the 11-bit ECUs). Edit the CSV, then run `python3 tools/build_sheets.py` and commit the regenerated sheets with it. Never edit the files in `docs/en/pids/` and `docs/fr/pids/` by hand.
- The four named files of `data/carscanner/` (`r5-essential-*.csp`, `r5-full-*.csp`) are generated too: run `python3 tools/build_carscanner.py` after a change of the CSV or of the tables of `data/carscanner/tables/`, and commit the files with it.
- The figures of `docs/en/figures/` and `docs/fr/figures/` are generated as well: run `python3 tools/build_figures.py` after a change of the CSV or of `data/ecus.csv`, and commit them with it. The Mermaid diagrams of `docs/*/10-architecture.md` are written by hand: check them after a change of the ECU inventory.
- Statuses and the confidence index are defined in the [method](docs/en/01-method.md). Use `identified` only when the value was checked against an independent reading or comes from a matching open source with the same response length. When in doubt, use `probable` with a low index. When the meaning rests on a source or a standard alone, end the notes with "source only, not measured" or "standard only, not measured".
- A formula reflects the nature of the value: signed only for signed quantities.
- Keep the `example` column fictitious.
- If a result contradicts an existing entry, say so and keep the trace in the notes: wrong guesses are useful to others.

## Languages

English is the reference. Each document in `docs/en/` has a French mirror in `docs/fr/` with the same structure, and the CSV has `_en` and `_fr` columns. If you can only write one language, send it anyway and say so: the other one will be completed during review.

## Scripts

Scripts must stay read only, mask the VIN and serial numbers by default, and depend on as little as possible.

Before you commit, run `python3 tools/check_privacy.py --staged`: it refuses what looks like a VIN, a serial number, a plate or a position, and it can also look for your own values (see [docs/en/06-tools.md](docs/en/06-tools.md)). It does not replace reading your diff.

## Licence

By contributing you agree that your contribution is published under the licences of this repository: CC BY-SA 4.0 for documentation and data, MIT for scripts. See [LICENSE](LICENSE).

## Related projects

Decodings that are solid enough also belong upstream: the [OBDb](https://github.com/OBDb) signalset for this model and the [ABRP PID lists](https://github.com/iternio/ev-obd-pids). If you build an app, a tool or a service from OBDb data, OBDb asks you to get in touch before shipping.
