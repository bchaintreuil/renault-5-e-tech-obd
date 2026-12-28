# Renault 5 E-Tech: what the OBD socket tells

*Version française : [README.fr.md](README.fr.md)*

An open investigation of the diagnostic buses of the Renault 5 E-Tech electric (AmpR Small platform, model year 2026, 52 kWh): which ECUs answer on the OBD socket, which identifiers they let you read, and what those identifiers mean.

The aim is to help owners and developers understand the car and to give them an inventory of the readable parameters (PIDs) of the eight ECUs of the 29-bit bus, for uses such as trip planning, battery monitoring or dashboards. Everything here was obtained by reading only, with a phone and a Bluetooth adapter.

## Vehicle studied

| | |
|---|---|
| Model | Renault 5 E-Tech electric (AmpR Small platform) |
| Model year | 2026, before the update of the model range announced at the end of August 2026 (called "26a" here) |
| Trim | techno |
| Battery and motor | comfort range 52 kWh - 150 hp (110 kW) |
| Market | France |

The designation follows Renault's own naming (in French: « Renault 5 E-Tech électrique techno autonomie confort 52 kWh - 150 ch »). The software level of each ECU is given by the references in the [ECU inventory](docs/en/02-ecus.md). The mid-2026 update brought more range, which Renault attributes in part to an optimisation of the battery electronics: cars built after it may carry other software references and may answer differently. Other trims, the smaller batteries (urban range 40 kWh, and the 36.5 kWh one with LFP cells that came with that update), other markets and other software levels may differ too.

## What is in here

| | |
|---|---|
| **24 ECUs** | 8 on the 29-bit bus, 16 on the 11-bit bus, with function, supplier, part and software references. A seventeenth 11-bit address answers without naming itself |
| **2 761 readable identifiers, 29-bit bus only** | Every DID that answers UDS service `22` on the eight 29-bit ECUs. The 16 ECUs of the 11-bit bus are identified, but no PID inventory is published for them: one was swept in full and one in part, at standstill only |
| **805 identified, 518 probable** | Each with its decoding, a confidence index and the evidence. 1 438 are still unknown. "Identified" does not mean "measured": 532 DIDs were followed in live logs or in a repeated survey and behave as their meaning says, and the notes tell when a meaning rests on a source or a standard alone |
| **A method** | How to find ECUs, sweep identifiers, and confirm their meaning by logging while driving and charging |
| **Ready-to-use files** | Car Scanner sensor files (tried on the car studied, at standstill), an A Better Routeplanner configuration, a probe script for the 11-bit bus |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/en/figures/car-dark.svg">
  <img alt="Side view of a small car: ten numbered parts and the addresses of the related ECUs, listed in the ECU inventory." src="docs/en/figures/car-light.svg" width="400">
</picture>

## Where to start

- You want to see how the ECUs are organised: [the diagrams](docs/en/10-architecture.md).
- You want the battery, speed or charging values for an app: [findings](docs/en/04-findings.md), then the sheet of the ECU in [docs/en/pids/](docs/en/pids/).
- You use A Better Routeplanner: [the configuration, step by step](docs/en/07-abrp.md#step-by-step), and [a vehicle model to import](docs/en/07-abrp.md#vehicle-model), which needs no OBD adapter.
- You use Car Scanner: [the sensor files](docs/en/09-car-scanner.md).
- You want to help, or to decode a reading on your own car: [the contributor guide, step by step](docs/en/11-contributor-guide.md).
- You want to go further: [method](docs/en/01-method.md), [test protocol](docs/en/05-test-protocol.md), [tools](docs/en/06-tools.md), [open questions](docs/en/08-open-questions.md).

## Contents

| Path | Content |
|---|---|
| [docs/en/01-method.md](docs/en/01-method.md) | Scope, rules, statuses and confidence index, pitfalls |
| [docs/en/02-ecus.md](docs/en/02-ecus.md) | ECU inventory of both buses |
| [docs/en/03-11-bit-bus.md](docs/en/03-11-bit-bus.md) | How the 11-bit ECUs were found, addresses tried, ECUs not to sweep |
| [docs/en/04-findings.md](docs/en/04-findings.md) | What is understood, ECU by ECU |
| [docs/en/05-test-protocol.md](docs/en/05-test-protocol.md) | Standstill, charging and road tests |
| [docs/en/06-tools.md](docs/en/06-tools.md) | Pelican, Car Scanner, scripts: formats and traps |
| [docs/en/07-abrp.md](docs/en/07-abrp.md) | A Better Routeplanner: step-by-step setup with screenshots, configuration, behaviour of the app, vehicle model to import |
| [docs/en/08-open-questions.md](docs/en/08-open-questions.md) | What remains to be done |
| [docs/en/09-car-scanner.md](docs/en/09-car-scanner.md) | Sensor files for Car Scanner: names, marks, ABRP roles, what was not checked |
| [docs/en/10-architecture.md](docs/en/10-architecture.md) | The ECUs in drawings: by function, by question, around the supervisor, along the path of the energy |
| [docs/en/11-contributor-guide.md](docs/en/11-contributor-guide.md) | How to find, record, decode and confirm a reading on your own car, and where to begin |
| [docs/en/history.md](docs/en/history.md) | Order of events |
| [docs/en/pids/](docs/en/pids/) | One sheet per 29-bit ECU, generated from the CSV. No sheet for the 11-bit ECUs |
| [docs/en/figures/](docs/en/figures/) | The figures of these pages, generated from the CSV files |
| [docs/images/abrp/](docs/images/abrp/) | The screenshots of the ABRP page, the same for both languages |
| [docs/fr/](docs/fr/) | The same documents in French |
| [data/pids-29bit.csv](data/pids-29bit.csv) | The DID inventory of the eight 29-bit ECUs (nothing for the 11-bit ECUs), single source of truth for their statuses |
| [data/ecus.csv](data/ecus.csv) | The ECU inventory |
| [data/carscanner/](data/carscanner/) | Sensor files for Car Scanner: named sensors (generated) and raw values |
| [tools/](tools/) | 11-bit probe scripts, sheet, sensor file and figure generators, analysis scripts, privacy check |
| [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md) | How to contribute; instructions for AI coding assistants |

### Columns of `data/pids-29bit.csv`

`ecu` (target address), `request_id` (CAN identifier of the request), `did`, `length_bytes` (data length of the response; for the 90 truncated responses, the length the ECU announced), `status` (`identified`, `probable`, `unknown`), `confidence` (1 to 5), `evidence` (`measured`, `source` or `hypothesis`, empty when the meaning is unknown), `meaning_en`, `meaning_fr`, `decoding_en`, `decoding_fr`, `example`, `notes_en`, `notes_fr`. The notation of the decodings is explained in the [method](docs/en/01-method.md).

After editing the CSV, regenerate the sheets with `python3 tools/build_sheets.py`, the Car Scanner files with `python3 tools/build_carscanner.py` and the figures with `python3 tools/build_figures.py`.

## No data from the car

This repository describes a model, not a vehicle. Nothing read on the car that was studied is published, except the highest voltage of its pack, rounded, which describes the battery of the model:

- no VIN, no serial number, no position, no odometer reading, no counter, no charge history, no measurement sample, no fault code;
- the `example` column and the examples in the documents use **made-up values**, chosen only to illustrate a formula;
- part numbers, software references, supplier codes and network names of the ECUs are kept: they describe the model and its software level, and they help others check whether their car matches.

If you contribute, apply the same rule. Raw scan files and app recordings contain the VIN, serial numbers and sometimes GPS positions: never commit them.

## Read only, at your own risk

The method sends only read requests (UDS `22`, `3E 00`, OBD-II modes `01` and `09`). Even so, you plug a device into your own car under your own responsibility. Do not handle a phone while driving, and remove the adapter after each session. Nothing here is endorsed by Renault or by any supplier. Results come from a single car and a single software level, and many entries are hypotheses: check the status and the confidence index before relying on a value.

## Credits

This work stands on open projects:

- [OBDb](https://github.com/OBDb), in particular the Renault R 5 E-Tech signalset, and the Pelican app by Clutch Engineering. If you build an app, a tool or a service from OBDb data, OBDb asks you to get in touch before shipping (by email at obdb@clutch.engineering and in the Pelican Discord).
- [CanZE](https://github.com/fesch/CanZE), for the Zoe Ph2 definitions.
- [ddt4all](https://github.com/cedricp/ddt4all), for the Renault addressing table.
- [ABRP PID lists](https://github.com/iternio/ev-obd-pids).
- [OVMS](https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3) and [WiCAN](https://github.com/meatpiHQ/wican-fw), whose Renault definitions were compared with the answers of this car.
- Car Scanner, for its custom sensors and CSV recordings.

## Licence

Documentation and data: [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt). Scripts: [MIT](LICENSE-MIT.txt). See [LICENSE](LICENSE).

## Contributing

Corrections, confirmations on other cars (other trims, the 40 and 36.5 kWh batteries, other software levels) and new decodings are welcome through issues and pull requests. Read [CONTRIBUTING.md](CONTRIBUTING.md) first: it explains the privacy rule, the evidence expected and how to edit the inventory. The [contributor guide](docs/en/11-contributor-guide.md) then shows how to proceed, step by step.
