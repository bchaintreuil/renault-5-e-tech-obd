# A Better Routeplanner (ABRP)

French version: [../fr/07-abrp.md](../fr/07-abrp.md)

A working configuration of ABRP's "OBD PID editor" for the Renault 5 E-Tech (52 kWh, model year 2026), built from the decodings of this repository. Read only (UDS service `22`). Every key was read in the app with the car at standstill, first without charging, then at the start of an AC charge, `soc` with an equation that has changed since (see "Behaviour of the app"). What the app shows with this version while driving, during a DC charge and at the end of a charge has not been checked yet (see "Still to check").

## What the editor offers

- The OBD protocol version (`7`), a keep-alive command, initialisation commands sent once to the ELM327 adapter, and data commands sent in a loop, in order.
- Each data command has a telemetry key, an equation and a type. A `Number` also has a minimum and a maximum; a `Boolean` has neither, and its equation is a condition such as `A==1`. No field designates the ECU.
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

Protocol: `7`. Keep-alive command: left empty.

Initialisation: `ATZ`, `ATE0`, `ATAL`, `ATCP18`, `ATSP7`, `ATFCSD300000`, `ATFCSM1`.

Loop:

| Command | Key | Type | Equation | Min | Max |
|---|---|---|---|---|---|
| `ATSHDADBF1`, `ATCRA18DAF1DB`, `ATFCSH18DADBF1` | | | | | |
| `2291C8` | `soe` | `Number` | `INT24(A:B:C)` | 0 | 60000 |
| `229003` | `soh` | `Number` | `0.01*INT16(A:B)` | 50 | 105 |
| `229012` | `batt_temp` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229013` | `batt_temp_min` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229014` | `batt_temp_max` | `Number` | `INT16(A:B)/16-40` | -40 | 80 |
| `229006` | `voltage` | `Number` | `0.0009765625*INT32(A:B:C:D)` | 230 | 420 |
| `229284` | `current` | `Number` | `0.001*INT32(SIGNED(A):B:C:D)*-1` | -400 | 600 |
| `229002` | `soc` | `Number` | `0.01*INT16(A:B)` | -5 | 105 |
| `229243` | `kwh_charged` | `Number` | `0.001*INT32(A:B:C:D)` | 0 | 1000000 |
| `229001` | `soc_bms` | `Number` | `0.01*INT16(A:B)-3` | -5 | 105 |
| `ATSHDADAF1`, `ATCRA18DAF1DA`, `ATFCSH18DADAF1` | | | | | |
| `22F4A6` | `odometer` | `Number` | `0.1*INT32(A:B:C:D)` | 0 | 1000000 |
| `2201F0` | `vehicle_reported_speed` | `Number` | `0.01*INT16(A:B)` | 0 | 200 |
| `22F446` | `ext_temp` | `Number` | `A-40` | -40 | 80 |
| `223050` | `is_charging` | `Boolean` | `A==1` | | |
| `223088` | `is_dcfc` | `Boolean` | `A==1` | | |
| `220296` | `is_parked` | `Boolean` | `A==1` | | |

Notes:

- **`soe` in Wh.** The API documentation says kWh, but with an equation in kWh the app shows zero. Keep Wh.
- **Bounds** come from the published characteristics of the pack (92 NMC cells in series, 110 kW motor, 100 kW DC charging), with margins. They are not manufacturer thresholds. The upper bound of the voltage is wide on purpose: no full charge has been logged yet.
- **Signedness.** `SIGNED` is used only for the current. Voltage and odometer are unsigned.
- **`soc`** receives the user state of charge of the BMS (`9002`), without a correction. It is not the percentage of the dashboard, which ABRP asks for when possible: none of the DIDs read so far holds that one. On the studied car, `9002` reads about 3 points higher than the dashboard near empty, stays within about one point of it in the middle of the scale (roughly 45 to 70 %), and reads about 2 points lower near full, where the comparison is indirect. ABRP may therefore show a few percent left when the dashboard is close to 0: allow for it when choosing the state of charge at arrival. The value is sent as it is because the gap was measured on one car only, and may change with the version, the state of health, the temperature or the software.
- **Percentage of the dashboard, experimental.** It can be computed from `9002`, and an earlier version of this page did so. The formula was fitted on one car only and is being revised, so it is no longer recommended here. What is known of it is in [04-findings.md](04-findings.md), under "Displayed state of charge (experimental)".
- **`soc_bms`** receives the real state of charge (`9001`). The role of this key is not documented, and the app displays `soc`, not `soc_bms`. It can be left out.
- **`kwh_charged`** receives a total that only grows: the energy that enters the battery during its charges. Its increase was checked, not its absolute value. ABRP does not document whether it expects a total or the energy of the session; a comment in a third-party client, [saic-java-client](https://github.com/SAIC-iSmart-API/saic-java-client), says "typically a cumulative total, but also supports individual sessions". The energy added that the app shows for a charge did not seem to come from it in the one charge seen with this key (see "Behaviour of the app"), and no other use is known. It can be left out.
- **`is_charging`, `is_dcfc`** are useful. ABRP asks for the first to calibrate the consumption, although the app showed an AC charge without it; that it tells DC from AC without the second is only deduced. Fallbacks: `DA` `3185` for the first (1 or 2), `DA` `305A` equal to 2 for the second. Do not use `304B` or `3048`, which start before the charge, nor `DD` `5015`, blind to DC charging.
- **`is_parked`** is an approximation: the car has no P position, so the list reads the parking brake. It reads 0 at a short stop with the foot on the brake, and it once read 0 with the brake applied, during a long sleep before the ignition was switched on; it read 1 in the three other logs that caught the car asleep. The selector position is another possibility: `22020D`, equation `A==3` (N, the rest position of this car). It read N in every log with the car off, asleep or charging, and D or R while driving and at stops in gear. But it takes any passage through N for a parked car: in one log it read N for a few seconds in the middle of a manoeuvre, with the parking brake released. It has not been tried in the app, so the list keeps the parking brake. The key can also be left out.
- **`odometer`** is read on the supervisor. `DB` `925F` (raw / 100) gives the same value and is the fallback. Do not use `DB` `91CF`: it is the mileage stored by the battery, rewritten by steps and therefore behind the odometer by an amount that varies.
- **`vehicle_reported_speed` rather than `speed`:** this is the key that ABRP's Renault lists use for the speed read on the socket. `speed` is fed by the phone's GPS.

### Status of each key

What our logs say of each reading, whatever the app does with it.

| Key | DID | Status |
|---|---|---|
| `soe`, `batt_temp`, `batt_temp_min`, `batt_temp_max` | `DB` `91C8`, `9012` to `9014` | Confirmed: the energy follows what the battery exchanges, the temperatures equal the mean and the extremes of the twelve probes |
| `soh` | `DB` `9003` | Never changed in our logs, so its scale rests on the open sources |
| `voltage` | `DB` `9006` | Confirmed: equals the sum of the 92 cell voltages. `9005` gives the same voltage in two bytes |
| `current` | `DB` `9284` | Sign and scale confirmed by the energy counters, while driving and in both charge types |
| `soc` | `DB` `9002` | Confirmed as the user state of charge, which the supervisor and Mode 01 copy. The dashboard shows another scale |
| `kwh_charged` | `DB` `9243` | Its increase is confirmed: it counts the energy that enters the battery during a charge, and the supervisor counter `DA` `3061` rises with it. Its absolute value was not checked |
| `soc_bms` | `DB` `9001` | Confirmed as the real state of charge: the supervisor publishes the same value (`DA` `3011`) |
| `odometer` | `DA` `F4A6` | Confirmed: same value as `DB` `925F`, and the dashboard shows its whole part |
| `vehicle_reported_speed` | `DA` `01F0` | Confirmed: equal to the brake ECU speed, to 0.01 km/h. `F40D` is only its whole part, hence half a km/h too low on average, for the same request time |
| `ext_temp` | `DA` `F446` | Confirmed: equal to the dashboard within one degree |
| `is_charging` | `DA` `3050` | Confirmed: 1 during two DC and two AC charges, and in the first minutes of two other AC charges, 0 while plugged in waiting for a scheduled start. In the static scan, made with an AC charge at its limit and the plug still in, it was still at 1 (never logged live), so ABRP could believe that the charge goes on |
| `is_dcfc` | `DA` `3088` | Confirmed on two fast charges: 1 only while the fast charge is active. `305A` is 2 from plugging in until unplugging |
| `is_parked` | `DA` `0296` | Confirmed as the state of the parking brake, which is not quite "parked" |

## Behaviour of the app

Observed with the list above, unless a line says otherwise. The equation of `soc` then computed the percentage of the dashboard; the plain `9002` was used in the app with the first version of the list only:

- AT commands are accepted in the loop and the switch from `DB` to `DA` works.
- At standstill and not charging, the test button gets a value for each of the sixteen keys, and the three `Boolean` keys read as expected (parked, not charging).
- At the start of an AC charge, the test button gets a value for each key again: `is_charging` and `is_parked` read 1, `is_dcfc` reads 0, and `kwh_charged` had grown since the charge began. The app showed its charging screen, but that screen had begun before the adapter was connected to the app, from another source of data: what `is_charging` triggers is not known.
- The app displays `soc`, not `soc_bms`. The percentage computed by the formula then in the list, the one now being revised, was within one point of the dashboard in the two comparisons made: at a mid-range state of charge, where the plain `9002` would have been too, and near empty, on arrival from a long drive, where the plain `9002` would have read about 3 points too high.
- `soe` does not change the capacity that the app displays.
- `power` is displayed without being assigned: the app computes voltage times current.
- In the history of the app, where almost all the charges predate this list, the energy added by a charge is, for most of them, the rise of the state of charge that the app received multiplied by the capacity it holds for the car, not a metered energy. One charge was seen with `kwh_charged`, while it was still running: the value shown was well below the energy that had entered the battery, and fits a partial rise of the state of charge better than the counter. That is a clue, not a proof.
- With the first version of the list, which had no `is_charging`, a "charging" graph appeared during an AC charge, and not at standstill with a small consumption.
- With that same version, regeneration while driving was not counted as charging.

Deduced, not verified:

- ABRP detects charging from the sign of the power, probably crossed with speed.
- ABRP tells AC from DC charging by the power, compared with the limits of the vehicle model.
- `capacity` comes from the vehicle model, or from the ABRP app installed in the car.

## Keys left unassigned

| Key | Opinion |
|---|---|
| `power`, `speed`, `capacity` | Computed or provided by ABRP |
| `soc_factor` | Present in the editor, in no official list; role unknown |

## Sources compared in the logs

Each quantity was then compared on the supervisor, on the ECU that produces it and in Mode 01, on precision, reliability and speed (measurements in [04-findings.md](04-findings.md)). The configuration above follows the result. The only choice it changed is the speed, now read on `01F0`; the first version of this page used `F40D`.

- **Current, energy, state of health, battery temperatures:** the BMS is the only fine source. `F49A` on the supervisor and Mode 01 PID `9A` give a current refreshed once a second and late by about as much: a fallback, not an equivalent.
- **State of charge, pack voltage, odometer:** several readings give the same value. The one closest to its source is the finest, for the same request time.
- **Mode 01** is never the best choice: truncated values, more lag, and 150 to 300 ms per request when it alternates with service `22`.
- **Cost:** about 45 ms per read and as much again for each change of ECU. The list above needs one change per loop in each direction, and takes about two seconds in ABRP, according to the time stamps of a single loop: ABRP needs about twice as long per command as Car Scanner. That is within the 5 s it recommends.

## Still to check

1. In the app, a DC charge and the end of a charge: `is_charging`, `is_dcfc`, and whether ABRP uses `kwh_charged` at all.
2. In the app, the plain `9002` next to the dashboard near empty and near full, and what the gap does to the forecast at arrival.
3. In the app, the speed read on `01F0` and `is_parked` while driving, and the selector `020D` in place of the parking brake for `is_parked`. These DIDs were followed on the road, but in Car Scanner and Pelican.
4. The experimental formula of the displayed percentage: its revision, then a check near empty and near full, at other temperatures, with other software levels and on other cars.
5. A log of a full charge: the voltage bound of the configuration must leave room above the voltage of a full pack.
6. The role of `soc_bms` and `soc_factor` in the app.

## Sources

- ABRP help, "OBD PID editor": https://abrp.featurebase.app/en/help/articles/2478825-obd-pid-editor
- ABRP PID lists, `renault/zoe2.json` as a model: https://github.com/iternio/ev-obd-pids
- ABRP Telemetry API: https://documenter.getpostman.com/view/7396339/SWTK5a8w
