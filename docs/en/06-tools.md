# Tools

French version: [../fr/06-tools.md](../fr/06-tools.md)

Everything was done with a phone, a Bluetooth OBD adapter and a few scripts. No dealer tool, no CAN tap behind the gateway.

| Tool | Used for |
|---|---|
| vLinker adapter (ELM327 v2.3 command set, Bluetooth LE) | All access to the OBD socket |
| Pelican (iOS), PID Detector | Exhaustive sweep of service `22` on every ECU |
| Car Scanner (iOS) | First ECU inventory; live logging with custom sensors |
| Python scripts | 11-bit probe, analysis of logs, generation of sensor lists and of the per-ECU sheets |
| A Better Routeplanner (ABRP) | End use: live telemetry for trip planning, see [07-abrp.md](07-abrp.md) |

## Pelican PID Detector

- Sweeps a service over a DID range on the ECUs it discovers, or on the ones you select. The complete 29-bit sweep (discovery, services `21` and `22` from `0000` to `FFFF`, eight ECUs) took about seven hours.
- Export: a `.pidinvestigation` file, a zip that contains `configuration.json`, `metadata.json` (list of sweeps), `results.ecumap` (the digest) and `db.sqlite` (the raw log).
- **Count from `db.sqlite`, not from `results.ecumap`.** The digest omits DIDs whose long response was truncated. The ECU sends the rest of such a response all the same: its last frames are logged under the following request, so that only the middle is lost. `tools/analysis/pelican_dids.py --tails` joins the two ends. In the raw log, table `ZCOMMANDRESPONSE` has one line per exchange; sort by `ZTIMESTAMP`, not by primary key.
- Parsing traps: the logged command carries a trailing digit that is the expected frame count (`22F1901`), and a response may start with `7F 22 78` (response pending) before the real answer. Multi-frame responses must be reassembled (ISO-TP).
- **Privacy: table `ZSESSION` and the file `metadata.json` contain the VIN**, and several DIDs return serial numbers or other numbers that belong to one car. Besides the VIN (`F190`, `F802`) and the serial number (`F18C`), the BMS returns identification numbers of the battery (`DB` `901B`, `901C`, `901D`), the traceability of its board (`9282` on `DB` and `DC`) and a vehicle identifier (`DB` `925E`); the thermal ECU returns a record that embeds the VIN (`98` `FE08`, and `FE0A` next to it is treated the same way); the brake ECU has a record that the definitions published for the Zoe name as the traceability of a sensor (`2D` `4B3A`); the gateway keeps mileages of the car (`D4` `0112` and `F1F0`), a recorded network frame (`0901`), a number of unknown nature (`F1F3`) and thirteen more opaque blocks (`1215`, `1220`, `1230`, `1235`, `1240`, `FD10` to `FD16`, `FD20`); usage history sits in `DB` `91D1`, `91D2`, `91FF` and `926E` to `9278`, in `2D` `4BA0` to `4BA3` and in the charge tables of `DA`; `DD` `5070` to `5075` may be specific to one car; and on most of the ECUs swept, some of `FD00` to `FD04` return 256 bytes that look random (keys, signatures or certificates?). The tools mask all of these by default, except the charge tables of `DA`. Never publish a raw investigation file.
- Scan sessions export in the same schema (`sessions.scanlogs/db.sqlite`).
- Observed polling: commands under a debug filter for the vehicle's model year are read in bursts every 30 s whatever their requested frequency.

### Custom signalsets: loaded from a fork

Pelican can take its signal definitions from a fork of an OBDb repository (Parameters, Change source), from the fork's default branch. On 24 December 2026 it loaded ours: a new fork that keeps the name of the upstream repository, read by Pelican 5.3. What the exports of two scan sessions show:

- **Proof of loading:** table `ZSESSIONEVENT` of the export holds an event of type 16 that names the repository, the file and the commit in use. The `22` requests then follow the fork. A marker word in the name of a signal shows the same thing on the screen.
- The file held 298 commands, none under a debug filter for the year of the car. In the longer session, each of them got a positive answer at least once.
- Not everything is read all the time. The 96 commands of the cell voltages and most of the signals tied to a metric of the app were read in a loop, 108 commands in all, at three paces: a few of them every second (pack voltage and current, speed, selector), a few every five seconds, the cells in one block once a minute. The others were read only now and then, probably while they were on the screen. A metric is not a guarantee: tied to the state of charge, `DB` `9002` stayed out of the loop, and the app went on reading PID `5B` of Mode 01. To log a signal without interruption, keep it on the screen, and check in the export that it was read.
- Pace: about eight reads per second. While the block of cells is read, the voltage and the current of the pack are not: a gap of up to about ten seconds each minute, to be counted when energy is integrated from these logs.

An earlier attempt, on 19 December, failed with another fork: no loading event and no Renault `22` request, with the full list of provisional signals (about 1 000 commands), with a list of 23, with the upstream file plus a single signal, and with a branch identical to upstream. The cause was not found. That fork had another name than the upstream repository, and `raw.githubusercontent.com` may serve the previous version of a file for a minute to a few minutes after a push, which makes quick tests misleading. Look for the loading event before you rely on a log.

## Car Scanner

### ECU scan

Tries an internal list of addresses (37 in 29-bit and 68 in 11-bit on this profile) and names what answers. The names come from an internal table, often inherited from Nissan, and are wrong or misleading for five of the thirteen 11-bit ECUs. Trust the ECU's own identification instead. The scan sends session requests and fault-reading services in addition to reads.

### Custom sensors

The app imports and exports custom sensors as a `.csp` file, a JSON array with one object per sensor. Fields that matter:

| Field | Meaning |
|---|---|
| `NM`, `SNM` | Name and short name |
| `HDR` | Header: `DADAF1` addresses the supervisor in 29-bit (priority byte `18` implied) |
| `CMD` | Command, for example `22F449` |
| `FR` | Formula on the data bytes `A`, `B`, `C`, `D`... |
| `UN` | Unit code, from `0` (none) to `72`, read on the screen of the app with one sensor per code: `1` km/h, `3` km, `6` rpm, `7` °, `10` V, `13` Nm, `14` %, `15` °C, `17` s, `18` min, `19` mA, `20` m, `26` Ω, `27` kΩ, `28` MΩ, `30` Hz, `36` mm, `42` g (acceleration), `43` m/s² (shown in g), `44` ms, `46` kW, `48` bar, `49` mV, `53` W, `54` h, `57` days, `59` A, `60` kWh, `61` Wh, `62` Ah, `69` hPa, `71` °/s. The other codes are mostly units of fuel engines, imperial units and duplicates. There is none for mΩ, N or J |
| `MIN`, `MAX` | Display bounds |
| `SkipCycles` | N - 1 for the priority 1/N shown in the editor |
| `Id` | Identifier; the import renumbers them |
| `ABRPRole` | Role of the sensor for A Better Routeplanner, `0` for none: see [09-car-scanner.md](09-car-scanner.md) |

The other fields were copied unchanged from a sensor exported by the app.

Behaviour observed:

- 29-bit headers work. All imported sensors are read, not only those visible on screen, at 14 to 22 reads per second in our first logs, and at about 12 on average with the named files, the profile of the car being active.
- The base profile of the vehicle keeps being read alongside unless it is disabled; it took most of each cycle.
- Priorities: our lists used 1/1, 1/4, 1/10, 1/15, 1/25, 1/50, 1/75 and 1/100.
- The recording is a CSV with one line per read; the time column is in seconds since local midnight. The clock runs ahead of the true time by an amount fixed within a log, from zero to about a minute.
- A line holds the result of the sensor formula, not the response: only the bytes named in the formula are known.
- In our files, the answer to a sensor of the base profile also appears under every custom sensor that has the same command, whatever its header. A custom sensor `010D` sent to one ECU may therefore show the answer of another one. Sensors of service `22` are not concerned.
- PID `9A` is answered by two ECUs, `DA` and `DB`; the values the app keeps look like those of the BMS.
- `OBD Module Voltage` is measured by the adapter at the socket. It is not an answer of the car.
- Recordings may include latitude and longitude, sometimes in lines written long after the last OBD reading. Strip them before sharing.

Files with named sensors, in real units, are described in [09-car-scanner.md](09-car-scanner.md). They were tried in the app on 25 December 2026, at standstill.

Two lists of raw values, for decoding work, are also provided in [`data/carscanner/`](../../data/carscanner/): `r5-da-raw.csp` (1 028 supervisor DIDs, plus three brake references) and `r5-dd-raw.csp` (127 charger DIDs). Both return raw unsigned values, of the first four bytes at most: in a longer answer, a change further on does not appear (see question 12 of [08-open-questions.md](08-open-questions.md)). They leave out the VIN (`F190`, `F802`), the serial number (`F18C`), the programming fingerprint (`F010`, which holds part of a serial number on the charger) and the opaque blocks `FD00` to `FD04`. The supervisor list also lacks the speed `F40D`, the outside temperature `F446` and the odometer `F4A6`, which are in the full named file. Sensor names are `ECUDA <DID>` and `ECUDD <DID>`.

## 11-bit identification scripts

[`tools/identify_ecus_11bit/`](../../tools/identify_ecus_11bit/) holds two versions of the same read-only probe, described in [03-11-bit-bus.md](03-11-bit-bus.md):

- a desktop version (Python 3 with `bleak`, tested on macOS);
- an iPhone version for Pythonista.

Both find the adapter over Bluetooth LE, probe `700`-`7FF`, read the identification DIDs, then read the standard Mode 01 PIDs with the broadcast request (11-bit `7DF`, then 29-bit `18DB33F1`) and record which ECU answers each one. They write a summary, three CSV files and the raw ELM log. The Mode 01 pass was added after the first run on the car; the iPhone version has run it since, and the supervisor, the BMS and the charger answered on the 29-bit bus. The VIN and serial numbers are masked by default. Messages and option names are in French.

Notes from writing them:

- The vLinker exposes an ELM327 serial port over BLE on service `18F0` (notify `2AF0`, write `2AF1`). The scripts try the known ELM327 pairs first, then every other characteristic, until `ATI` answers.
- An adapter that is already connected to another app does not advertise: close the other apps first.
- In the Pythonista release we used, `cb.write_characteristic_value` fails (a known issue fixed only in the beta), so the iPhone version talks to CoreBluetooth directly through `objc_util`, with the `cb` module kept as a fallback.
- Only the iPhone version has run against the real car. The desktop version was tested in simulation only.

## Analysis scripts

[`tools/analysis/`](../../tools/analysis/) holds the scripts behind the cross-analysis: they index Car Scanner recordings and Pelican logs, try the layouts of open sources on the answers, compare ECUs with each other and grade what is known of each DID. They only read files already recorded, mask private answers, refuse to write inside the repository and run on made-up data with `--self-test`. Their [README](../../tools/analysis/README.md) says what each one does and what it taught us.

## Sheet generator

[`tools/build_sheets.py`](../../tools/build_sheets.py) reads `data/pids-29bit.csv` and writes the sixteen per-ECU pages (English and French). Standard library only. Edit the CSV, never the generated pages.

## Car Scanner file generator

[`tools/build_carscanner.py`](../../tools/build_carscanner.py) writes the four named sensor files of `data/carscanner/` from the same CSV and from the tables of `data/carscanner/tables/`. Standard library only. Run it after any change of the CSV or of the tables, see [09-car-scanner.md](09-car-scanner.md).

## Figure generator

[`tools/build_figures.py`](../../tools/build_figures.py) writes the SVG figures of `docs/en/figures/` and `docs/fr/figures/`, in a light and a dark version, from `data/pids-29bit.csv` and `data/ecus.csv`. Standard library only. Run it after any change of these two files, or of the section on the states of charge of [04-findings.md](04-findings.md). It stops when an address, a total or the example of the request no longer matches them, or when the law of the displayed state of charge changes in that section. The names of the ECUs, the grid on charging and, for the states of charge, the gap between real and user, its zones and the margins are written in the script: check them by hand.

## Privacy check

[`tools/check_privacy.py`](../../tools/check_privacy.py) reads files, staged changes or commits and refuses what looks like data from a car. Standard library only, with a `--self-test` that runs on made-up values.

- Without any private data, it recognises VIN-shaped words (also when they are written as bytes in hex), answers to the identifiers listed as private above, French registration plates, coordinates and e-mail addresses. A plate in lower case is recognised only when it is written with hyphens. Fault-code-shaped words and binary files are reported for review.
- With `--patterns`, it also looks for what you list in a private file kept outside the repository: your VIN, serial numbers, plate, names, places, and values read on your car. `--harvest` builds such a file from the tables written by the analysis scripts.
- `--staged` reads what you are about to commit, `--range main..HEAD` reads commit messages and added lines, `--rev` reads a whole revision. The text that matched is masked in the report unless `--show` is given.
- It is a net, not a proof. A short, rounded or reworded value passes through, and a made-up example can equal a real reading by chance. Read your diff as well.

## Open references used

- OBDb signalsets: https://github.com/OBDb (Renault R 5 E-Tech, Zoe, Megane E-Tech, Captur, Scenic, Nissan Ariya, Qashqai, Leaf)
- CanZE: https://github.com/fesch/CanZE
- ddt4all: https://github.com/cedricp/ddt4all
- ABRP PID lists: https://github.com/iternio/ev-obd-pids
- OVMS, module for the Zoe Ph2: https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3
- WiCAN vehicle profiles: https://github.com/meatpiHQ/wican-fw
- ISO 14229 (UDS), ISO 15765-2 (ISO-TP), SAE J1979 (OBD-II)
