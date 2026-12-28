# Car Scanner sensor files

French version: [../fr/09-car-scanner.md](../fr/09-car-scanner.md)

Four sensor files for the [Car Scanner](https://www.carscanner.info/) app, built from the decodings of this repository. Read only: each sensor sends one UDS `22` request, and nothing before or after it.

The decodings come from one car: model year 2026, built before the update of the model range announced at the end of August 2026, with the 52 kWh battery of 92 cells. With another battery (40 kWh, or 36.5 kWh with LFP cells) or on a car of another year, some sensors may stay empty or show wrong values.

**These files were tried in the app on 25 December 2026**, on the car studied, at standstill, with one iPhone: every sensor answered. On Android, a contributor reports that the essential file with French names imports; nothing has been reported yet about what its sensors read there. The files have not been tried while driving, nor their readings on another car, see "What was checked, and what was not". If you try them on your car, tell us in words what you see, without any value read on it. The files show the odometer, the last charges and fault counters, and a recording of the app may also hold positions: do not post recordings, nor screenshots that show such data (see [CONTRIBUTING.md](../../CONTRIBUTING.md)).

## Which file

| File | Content | For |
|---|---|---|
| [`r5-essential-en.csp`](../../data/carscanner/r5-essential-en.csp) | 201 sensors: 97 quantities, one reading for each, plus the 92 cells and the 12 module temperatures | Dashboards, everyday use |
| [`r5-full-en.csp`](../../data/carscanner/r5-full-en.csp) | 938 sensors from 842 DIDs: nearly every known reading that the app can show as a number, copies included | Looking at the whole car |
| [`r5-essential-fr.csp`](../../data/carscanner/r5-essential-fr.csp), [`r5-full-fr.csp`](../../data/carscanner/r5-full-fr.csp) | The same sensors, names in French | |

The older lists `r5-da-raw.csp` and `r5-dd-raw.csp` give raw values without a name, for decoding work (see [06-tools.md](06-tools.md)).

## Importing a file

1. Make a backup of the app's settings first.
2. Download the file: open its link above, then use the "Download raw file" button of GitHub. Saving the page itself gives a web page, not the sensors. If your phone adds `.txt` to its name, remove it: the name must end with `.csp`.
3. If you already send data to ABRP from Car Scanner, turn that integration off for now (see "ABRP roles").
4. Import it from the custom sensors screen of the app. Import one file only: the full file holds all the sensors of the essential one, and the two languages hold the same sensors.
5. Disable the profile of the car if you want a faster pace than the one measured below: in our logs, the app went on reading it as well, and with the essential file it took nearly half of the reading time.
6. Filter the list on a prefix (`BAT`, `CHG`...) to read only part of the sensors. In our logs, the app read every sensor that passed the filter, whether on screen or not. The filter may also keep names that hold the same letters elsewhere, such as "battery" for `BAT`.

Do not rename or delete `CEL Highest cell voltage` (`CEL Highest cell voltage [DB 9007]` in the full file): the sensor of the spread between cells calls it by its exact name.

To replace a file with a newer version, delete the sensors of the old one first, otherwise they are doubled. The dustbin of the custom sensors screen is said to delete all of them, yours included.

## Reading a name

`BAT ? Health, variant 1 [DB 9363]` reads: theme, mark, meaning, ECU and DID. The essential file leaves out the ECU and the DID. A DID is the number of a reading. The ECUs are `DA` supervisor (powertrain), `DB` battery (BMS), `DC` second entity of the BMS, `DD` charger and 12 V converter, `DF` motor inverter, `2D` brakes, `98` second thermal ECU and `D4` gateway.

| Prefix | Theme |
|---|---|
| `BAT` | Traction battery: charge, health, voltage, current, temperature |
| `CEL` | Cells and modules |
| `CHG` | Charging, V2L |
| `MOT` | Motor, accelerator, torque and power limits |
| `DRV` | Driving: speed, selector, driving aids, doors, states of the car |
| `BRK` | Brakes and wheel speeds |
| `THM` | Outside air, climate system, temperatures of the electronics |
| `12V` | 12 V network and its converter |
| `TYR` | Tyre pressure monitoring |
| `HIS` | The last ten charges, `01` being the latest finished one. In the full file, entry `01` of `01C5`, `01C7`, `01CE`, `01D0`, `01D5`, `01DB` and `5009` is written when a charge starts: during a charge, it describes the one under way. Eight tables give the ten entries, the others only the latest |
| `CNT` | Odometers, energy and time counters |
| `DIA` | Diagnosis and configuration |

- **No mark:** the value was followed in live logs on the car, or in two surveys several days apart, and behaves as its name says (198 sensors of the essential file, 594 of the full one).
- **`(source)`:** known from an open project or a standard, never checked here, or on too few readings (2 and 242 sensors).
- **`?`:** the meaning is an assumption, even when the value itself was followed (1 and 102 sensors).
- **A unit in brackets,** such as `(mΩ)`: the app does not have that unit, so the name carries it. This concerns mΩ, N and a slope in % of g only. The app shows accelerations in g, and converts them itself.
- **Numbers in brackets,** such as `(2 R, 3 N, 4 D)`: the states of the value. "0 = none, otherwise sum of the bytes" means that a number other than 0 does not say which item is concerned.

The marks summarise the inventory. The status and the remarks of each DID are in [its sheet](pids/).

## Choices worth knowing

- **State of charge.** The user state of charge (`DB` `9002`) is the recommended value. It is not the percentage of the dashboard, which no DID gives. On the car studied it reads higher than the dashboard when the battery is low, by about three points near empty, and lower when it is nearly full, by up to three points: trust the dashboard at the end of a trip. The files do not compute the percentage of the dashboard, because the law described in [04-findings.md](04-findings.md) comes from a single car.
- **Limits set by the driver** (charge, V2L) are marked `(displayed)`: they are on the scale of the dashboard.
- **Battery power** comes from a single reading of the supervisor (`DA` `F49A`), a little less than a second behind the BMS: right on steady phases, off by several kW in sharp changes. The energy of a drive summed from it was right in one log and a quarter too low in another. Voltage times current of the BMS is better, but takes two readings.
- **Left out:** 481 known DIDs. Most are support masks, part numbers, software references, tables and lists of bits, which the app cannot show as one number. The others are private identifiers, slots that this battery does not use, such as cells 93 to 96, and a few counters of the supervisor whose answers hold several numbers (`DA` `F816` to `F81D`, `F88B`, `F896`).

## Reading pace

`SkipCycles` sets how often a sensor is read. The values were chosen from the nature of each quantity, to keep the loop short while driving, and were not tuned in the app.

| Priority | Essential | Full | What is read at that pace |
|---|---|---|---|
| 1/1 | 11 | 122 | What moves while driving: speed, current, voltage, power, torque, pedals |
| 1/4 | 36 | 36 | User state of charge, highest and lowest cell, states of the charge, limits, 12 V network, wheel speeds |
| 1/10 | 20 | 169 | Temperatures, energy left, slower states |
| 1/25 | 19 | 19 | Module temperatures, internal resistance, energy counters |
| 1/50 | 7 | 484 | Settings, odometer. In the full file, also everything that was not measured, the history, the counters, the tyre calibrations and the diagnosis |
| 1/100 | 108 | 108 | The 92 cells, state of health, last charge |

The app reads all the sensors of one priority in the same cycle. At 12 to 22 reads per second, the pace measured in our logs, the 108 sensors of the last priority, cells included, take 5 to 9 seconds, during which nothing else is read.

Measured at standstill with the profile of the car still active: the essential file was read once in full in 17 seconds, then its fastest sensors came back every 2.3 seconds, those at 1/4 every 11 seconds and those at 1/10 every 25 seconds. At that pace, the cells should come back every 4 minutes or so. The first full turn of the full file took between one and two minutes; its next cycles, which read the fastest sensors only, took 7 to 15 seconds each, speed and current included (four cycles only): filter it, or use the essential file while driving and to feed ABRP.

## ABRP roles

Ten sensors carry an "ABRP role override", for those who send live data from Car Scanner to A Better Routeplanner. Nothing is sent unless you turn that integration on in the app.

| Role | Code | Sensor | Expected by ABRP |
|---|---|---|---|
| `soc` | 15 | `DB` `9002`, user state of charge | %, preferably the one of the dashboard |
| `soe` | 16 | `DB` `91C8`, available energy | kWh |
| `soh` | 17 | `DB` `9003`, state of health | % |
| `voltage` | 19 | `DB` `9005` | V |
| `current` | 21 | `DB` `9284` | A, positive out of the battery, negative while charging |
| `power` | 14 | `DA` `F49A` | kW, same sign as the current |
| `batteryTemperature` | 2 | `DB` `9012`, average | °C |
| `externalTemperature` | 9 | `DA` `F446` | °C |
| `speed` | 18 | `DA` `01F0` | km/h |
| `odometer` | 13 | `DA` `F4A6` | km |

- **The codes are partly deduced.** A code is the rank of the role in the menu of the app. Codes 0 (none) and 12 (`location`) were read in an export, and a sensor imported with 21 shows `current`: the codes between them follow the order of the menu. The menu of your version of the app may differ. Before you turn the integration on, open the sensor `BAT Pack current (+ out of the battery)` (followed by `[DB 9284]` in the full file) and check that its role reads `current`. If it reads anything else, the other codes are wrong too: leave the integration off.
- **Units and signs** follow the [documentation of ABRP's telemetry API](https://documenter.getpostman.com/view/7396339/SWTK5a8w). What Car Scanner sends for each role is not documented: compare with the live data that ABRP shows, `soe` and `power` first. In ABRP's own PID editor, `soe` showed zero in kWh and had to be given in Wh (see [07-abrp.md](07-abrp.md)). If it shows zero here too, set the role of that sensor back to `None`.
- **State of charge sent.** ABRP prefers the percentage of the dashboard and receives the user state of charge, about three points higher near empty on the car studied: keep a margin in mind for the charge planned at arrival, and compare with your own dashboard.
- **Without a role, on purpose:** `batteryCapacity`, because ABRP expects the usable capacity there, no sensor gives it safely (`DA` `0324` changes with the temperature of the battery), and a wrong value would distort its plans; the roles that say whether a charge is running (`chargingState` and its variants), because the values they expect are not documented (`DA` `3050` and `3088` are candidates); the energy added by a charge, because nothing says whether a total or the energy of the session is expected.
- **Duplicates.** The sensors of the profile of the car may have roles of their own. If ABRP receives another state of charge than the user one, try the role `UNDEFINED` on the sensor that sends it: its name suggests that nothing is sent then, but we have not tried it.

The configuration of [07-abrp.md](07-abrp.md) is another way, without Car Scanner: ABRP reads the car itself.

## What was checked, and what was not

Checked by script:

- each formula, computed on the answers recorded on the car, gives a value within the bounds of its gauge;
- no command other than `22`, no private identifier, no name used twice, no byte beyond the length of the answer;
- names, marks and formulas follow the inventory.

Checked in the app, on 25 December 2026, on one iPhone and at standstill (ignition off, car awake):

- the two files with French names import, and every one of their sensors answered. The full file had 940 sensors then: two were withdrawn since, because their value was absurd (`DF` `FD21` and `1009`), a few names and paces changed, and one sensor of the essential file (power state) now reads another DID;
- each sensor of the full file shows the unit written in it (the essential file, which uses the same codes, was tried just before they were added);
- the parts of the formula syntax that the app documents and that we had not used before give the right results: bit masks (`@&`), `FLOAT32`, bytes beyond the tenth, and the value of another sensor called by its name;
- a sensor imported with the role code 21 shows the role `current`.

Not checked:

- these files while driving: their pace, and the sensors that read zero at standstill;
- the files with English names, which differ by the names only;
- on Android, anything but the import: a contributor reports that `r5-essential-fr.csp` imports there, and nothing yet about its readings;
- what the app sends to ABRP for each role;
- another car, another battery, another software level.

## Rebuilding the files

[`tools/build_carscanner.py`](../../tools/build_carscanner.py) writes the four files from `data/pids-29bit.csv` and from the tables of [`data/carscanner/tables/`](../../data/carscanner/tables/): names, states, themes, gauge bounds, essential sensors with their pace, history of the charges, readings left out, ABRP roles. Standard library only. Edit the CSV or the tables, never the `.csp` files:

```
python3 tools/build_carscanner.py
```

The script stops when an entry of a table no longer matches a sensor, and it refuses private identifiers. With `--left-out`, it lists the known DIDs that are not in the files, with the reason.

Many names, marked `(source)` or not, come from CanZE and OBDb, whose definitions remain under their own licences (see [LICENSE](../../LICENSE)).
