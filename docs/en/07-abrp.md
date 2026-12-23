# A Better Routeplanner (ABRP)

French version: [../fr/07-abrp.md](../fr/07-abrp.md)

A working configuration of ABRP's "OBD PID editor" for the Renault 5 E-Tech (52 kWh, model year 2026), built from the decodings of this repository. Read only (UDS service `22`).

## What the editor offers

- The OBD protocol version (`7`), a keep-alive command, initialisation commands sent once to the ELM327 adapter, and data commands sent in a loop, in order.
- Each data command has a telemetry key, an equation, a type (`Number` or `Boolean`), a minimum and a maximum. No field designates the ECU.
- A test button and a "submit configuration" button.

### Telemetry keys

From the ABRP Telemetry API documentation:

| Key | Unit | ABRP description |
|---|---|---|
| `soc` | % | State of charge, preferably the dashboard one |
| `power` | kW | Instantaneous power, positive out of the battery, negative while charging |
| `speed` | km/h | Vehicle speed |
| `is_charging` | 0 or 1 | 1 while charging |
| `is_dcfc` | 0 or 1 | 1 for DC fast charging |
| `is_parked` | 0 or 1 | 1 if P is engaged or the driver has left |
| `capacity` | kWh | Estimated usable capacity |
| `soe` | kWh | Energy in the battery |
| `soh` | % | State of health |
| `ext_temp` | °C | Outside temperature |
| `batt_temp` | °C | Battery temperature |
| `voltage` | V | Pack voltage |
| `current` | A | Pack current, same sign as `power` |
| `odometer` | km | Odometer |

`kwh_charged`, `soc_bms`, `soc_factor`, `batt_temp_min`, `batt_temp_max` and `vehicle_reported_speed` are offered by the app's selector but absent from that documentation.

For its consumption calibration, ABRP asks for `speed`, `power` and `is_charging` at least every 10 s and recommends 5 s. The loop must stay short.

### Equations

`A`, `B`, `C`... are the data bytes, `A` being the first byte after the echo `62 xx xx`. An equation reads one command only. The app's syntax differs from the README of ABRP's PID repository: the app uses `INT16(A:B)`, `INT24(A:B:C)` and `INT32(SIGNED(A):B:C:D)` with colons.

### Several ECUs: AT commands inside the loop

The header is not a field of the command. ABRP's official Zoe Ph2 list nevertheless queries two ECUs by putting AT commands in the loop, and the editor accepts them there without key or equation. The header, the receive filter and the flow-control header must all be switched at each change.

Functional addressing with a wide receive filter was not retained: several DIDs exist on several ECUs, and nothing says ABRP sorts responses by sender.

## Configuration

Initialisation: `ATZ`, `ATE0`, `ATAL`, `ATCP18`, `ATSP7`, `ATFCSD300000`, `ATFCSM1`.

Loop:

| Command | Key | Equation | Min | Max |
|---|---|---|---|---|
| `ATSHDADBF1`, `ATCRA18DAF1DB`, `ATFCSH18DADBF1` | | | | |
| `2291C8` | `soe` | `INT24(A:B:C)` | 0 | 60000 |
| `229003` | `soh` | `0.01*INT16(A:B)` | 50 | 105 |
| `229012` | `batt_temp` | `INT16(A:B)/16-40` | -40 | 80 |
| `229013` | `batt_temp_min` | `INT16(A:B)/16-40` | -40 | 80 |
| `229014` | `batt_temp_max` | `INT16(A:B)/16-40` | -40 | 80 |
| `229006` | `voltage` | `0.0009765625*INT32(A:B:C:D)` | 230 | 400 |
| `229284` | `current` | `0.001*INT32(SIGNED(A):B:C:D)*-1` | -400 | 600 |
| `229002` | `soc` | `0.01*INT16(A:B)` | -5 | 105 |
| `ATSHDADAF1`, `ATCRA18DAF1DA`, `ATFCSH18DADAF1` | | | | |
| `22F4A6` | `odometer` | `0.1*INT32(A:B:C:D)` | 0 | 1000000 |
| `22F40D` | `vehicle_reported_speed` | `A` | 0 | 255 |
| `22F446` | `ext_temp` | `A-40` | -40 | 80 |

Notes:

- **`soe` in Wh.** The API documentation says kWh, but with an equation in kWh the app shows zero. Keep Wh.
- **Bounds** come from the published characteristics of the pack (92 NMC cells in series, 110 kW motor, 100 kW DC charging), with margins. They are not manufacturer thresholds.
- **Signedness.** `SIGNED` is used only for the current. Voltage and odometer are unsigned.
- **`soc`** uses the user state of charge (`9002`), not the real one (`9001`). It is not the percentage of the dashboard either: the car keeps a safety margin on both sides, about 3 points at the bottom and 2 at the top, so the dashboard shows a little less near empty and a little more near full. ABRP asks for the dashboard figure when possible. No DID gives it, but it can be computed: displayed = (user - 2.9) / 0.95, checked down to about 10 % displayed (see [04-findings.md](04-findings.md)). An equation built on that law has not been tried in the app yet.
- **`odometer`** is read on the supervisor. `DB` `925F` (raw / 100) gives the same value and is the fallback. Do not use `DB` `91CF`: it is the mileage stored by the battery, rewritten by steps and therefore behind the odometer by an amount that varies.
- **`vehicle_reported_speed` rather than `speed`:** this is the key that ABRP's Renault lists use for the speed read on the socket. `speed` is fed by the phone's GPS.

### Status of each key

| Key | DID | Status |
|---|---|---|
| `soe`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9012` to `9014` | Confirmed: the energy follows what the battery exchanges, the temperatures equal the mean and the extremes of the twelve probes |
| `soh` | `DB` `9003` | Never changed in our logs, so its scale rests on the open sources |
| `voltage` | `DB` `9006` | Confirmed: equals the sum of the 92 cell voltages. `9005` gives the same voltage in two bytes |
| `current` | `DB` `9284` | Sign and scale confirmed by the energy counters, while driving and in both charge types |
| `soc` | `DB` `9002` | Confirmed as the user state of charge, which the supervisor and Mode 01 copy; the displayed percentage is computed from it |
| `odometer` | `DA` `F4A6` | Confirmed: same value as `DB` `925F`, and the dashboard shows its whole part |
| `vehicle_reported_speed` | `DA` `F40D` | Confirmed as the whole part of the brake ECU speed, hence half a km/h too low on average. `DA` `01F0` gives the same speed to 0.01 km/h for the same request time |
| `ext_temp` | `DA` `F446` | Confirmed: equal to the dashboard within one degree |

## Behaviour of the app

Observed:

- AT commands are accepted in the loop and the switch from `DB` to `DA` works.
- `power` is displayed without being assigned: the app computes voltage times current.
- A "charging" graph appears during an AC charge without any `is_charging` key, and does not appear at standstill with a small consumption.
- Regeneration while driving is not counted as charging.

Deduced, not verified:

- ABRP detects charging from the sign of the power, probably crossed with speed.
- ABRP tells AC from DC charging by the power, compared with the limits of the vehicle model.
- `capacity` comes from the vehicle model.

## Keys left unassigned

| Key | Candidate | Opinion |
|---|---|---|
| `is_charging` | `DA` `3050`, equation `A` ; otherwise `DA` `3185` (1 or 2) | Confirmed: 1 during two DC and two AC charges, 0 while plugged in waiting for a scheduled start. It stays at 1 when the battery has reached its limit with the plug still in, so ABRP could believe that the charge goes on. Not `304B` or `3048`, which start before the charge, nor `DD` `5015`, blind to DC charging. Useful but not needed, the app already detects charging |
| `is_dcfc` | `DA` `3088`, equation `A` ; otherwise `305A` equal to 2 | Confirmed on two fast charges: `3088` is 1 only while the fast charge is active, `305A` is 2 from plugging in until unplugging |
| `is_parked` | `DA` `0296` (parking brake) | The car has no P position: the parking brake is only an approximation of "parked", and reads 0 at a short stop with the foot on the brake. Use only as an explicit workaround |
| `kwh_charged` | `DB` `9243` | Cumulative energy charged, cross-checked with the supervisor counter `DA` `3061`: it counts the energy that enters the battery during a charge. What ABRP expects is not documented, a total or the energy of the session: left empty |
| `power`, `speed`, `capacity` | none | Computed or provided by ABRP |
| `soc_bms`, `soc_factor` | none | Present in the editor, in no official list; role unknown |

## Sources compared in the logs

Each quantity was then compared on the supervisor, on the ECU that produces it and in Mode 01, on precision, reliability and speed (measurements in [04-findings.md](04-findings.md)). The choices of the configuration above hold, with one exception: for the speed, `01F0` with the equation `0.01*INT16(A:B)` is better than `F40D`. The configuration has not been changed, because the new line has not been tried in the app.

- **Current, energy, state of health, battery temperatures:** the BMS is the only fine source. `F49A` on the supervisor and Mode 01 PID `9A` give a current refreshed once a second and late by about as much: a fallback, not an equivalent.
- **State of charge, pack voltage, odometer:** several readings give the same value. The one closest to its source is the finest, for the same request time.
- **Mode 01** is never the best choice: truncated values, more lag, and 150 to 300 ms per request when it alternates with service `22`.
- **Cost:** about 45 ms per read and as much again for each change of ECU. The list above needs one change per loop in each direction, and should take well under a second: an estimate from Car Scanner logs, not a measurement in ABRP.

## Still to check

1. In the app, the speed read on `01F0` and the displayed percentage computed from `9002`.
2. The law of the displayed percentage below about 10 %.
3. A log of a full charge: the voltage bound of the configuration must leave room above the voltage of a full pack.
4. The role of `soc_bms`, `soc_factor` and `kwh_charged` in the app.

## Sources

- ABRP help, "OBD PID editor": https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- ABRP PID lists, `renault/zoe2.json` as a model: https://github.com/iternio/ev-obd-pids
- ABRP Telemetry API: https://documenter.getpostman.com/view/7396339/SWTK5a8w
