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
- **`soc`** uses the user state of charge (`9002`), close to the dashboard, not the real SOC (`9001`), which reads a few points higher.
- **`odometer`** is read on the supervisor. `DB` `925F` (raw / 100) gives the same value and is the fallback. Do not use `DB` `91CF`: it is the pack mileage, which lags the odometer by a constant offset.
- **`vehicle_reported_speed` rather than `speed`:** this is the key that ABRP's Renault lists use for the speed read on the socket. `speed` is fed by the phone's GPS.

### Status of each key

| Key | DID | Status |
|---|---|---|
| `soe`, `soh`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9003`, `9012` to `9014` | Answer on the 2026 car, values consistent with the display and with other apps |
| `voltage` | `DB` `9006` | Consistent with the Mode 01 pack voltage and with the supervisor |
| `current` | `DB` `9284` | Sign confirmed while driving; in AC and DC charging it is confirmed indirectly through the Mode 01 current |
| `soc` | `DB` `9002` | Consistent with the displayed state of charge |
| `odometer` | `DA` `F4A6` | Confirmed on three trips |
| `vehicle_reported_speed` | `DA` `F40D` | Confirmed against the brake ECU speed, resolution 1 km/h; comparison with the dashboard speedometer still to do |
| `ext_temp` | `DA` `F446` | Plausible; not yet compared with the dashboard at the same moment |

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
| `is_charging` | `DA` `3050`, equation `A` | Probable: 1 while the charge current flows in two DC and two AC charges, 0 while plugged in waiting for a scheduled start. Not `304B`, which is already 1 while waiting. Useful but not needed, the app already detects charging |
| `is_dcfc` | `DA` `305A`, bit 1 | Hypothesis: one fast charge observed |
| `is_parked` | `DA` `0296` (parking brake) | The car has no P position: the parking brake is only an approximation of "parked". Use only as an explicit workaround |
| `kwh_charged` | `DB` `9243` | Cumulative energy charged, cross-checked with the supervisor counter `DA` `3061`. What exactly is counted (energy drawn while plugged outside a session?) is open |
| `power`, `speed`, `capacity` | none | Computed or provided by ABRP |
| `soc_bms`, `soc_factor` | none | Present in the editor, in no official list; role unknown |

## Sources compared on the road

The configuration above predates a road log that compared each quantity on the supervisor, on the ECU that produces it and in Mode 01 ([04-findings.md](04-findings.md)). It has not been revised yet. In short: speed, pack voltage, state of charge, odometer and battery temperature read the same on the supervisor as on the BMS, so the BMS is needed only for the current, the energy and the state of health; `01F0` gives the speed to 0.01 km/h where `F40D` gives whole km/h. A DC fast charge log and an AC charge log then settled the candidates below for `is_charging` (`3050` is 1 while the current flows and 0 while waiting for a scheduled start), `is_dcfc` (`305A` equals 2 from plugging in until unplugging) and `kwh_charged` (`9243` counts the energy entering the battery).

## Still to check

1. `vehicle_reported_speed` against the speedometer at a steady speed.
2. `ext_temp` against the dashboard, at two moments of a day.
3. A full charge: pack voltage at 100 %, charge counters before and after.
4. The app's behaviour during a DC fast charge.

## Sources

- ABRP help, "OBD PID editor": https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- ABRP PID lists, `renault/zoe2.json` as a model: https://github.com/iternio/ev-obd-pids
- ABRP Telemetry API: https://documenter.getpostman.com/view/7396339/SWTK5a8w
