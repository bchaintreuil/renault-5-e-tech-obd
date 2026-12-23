# Findings

French version: [../fr/04-findings.md](../fr/04-findings.md)

This page summarises what is understood so far, ECU by ECU. The DID inventory covers the eight ECUs of the 29-bit bus only; on the 11-bit bus, only identification was read. For the 29-bit ECUs, the reference is [`data/pids-29bit.csv`](../../data/pids-29bit.csv) and the generated sheets in [pids/](pids/): if this page and the CSV disagree, the CSV wins.

No reading from the studied car appears here. Evidence is described in words ("matches the Mode 01 pack voltage"), and encodings of states (`2` = R) are kept because they are part of the decoding.

## Overview

| ECU | Function | DIDs | Identified | Probable | Unknown | Live-logged |
|---|---|---|---|---|---|---|
| `DB` | BMS | 428 | 305 | 34 | 89 | partly (through apps) |
| `DC` | BMS, second entity | 93 | 56 | 14 | 23 | no |
| `DA` | Supervisor (HEVC) | 1 040 | 97 | 139 | 804 | yes, thirteen logs |
| `DD` | Charger and DC/DC | 133 | 30 | 53 | 50 | yes, one log (AC charge) |
| `DF` | Inverter | 663 | 170 | 44 | 449 | no |
| `2D` | Brake system | 204 | 10 | 154 | 40 | three DIDs used as references |
| `98` | Second thermal ECU | 82 | 15 | 24 | 43 | no |
| `D4` | Gateway | 118 | 15 | 14 | 89 | no |
| Total, 29-bit bus | | 2 761 | 698 | 476 | 1 587 | |

Most "identified" DIDs outside `DA`, `DB` and `DD` are identification data, DID tables or standard mirrors, not measurements. Most "probable" DIDs of `2D` come from a CanZE match with the same length and have not been seen moving.

## General rules that held

- **`F4xx` mirrors Mode 01.** On the supervisor, DID `F4nn` returns the SAE J1979 PID `nn` with the standard encoding. Verified while driving for speed (`F40D`), odometer (`F4A6`), pedal position (`F449`, `F44A`), state of charge (`F45B`) and module voltage (`F442`). Two mirrors exist but are not fed: demanded torque (`F461`) and actual gear (`F4A4`) stay constant in every situation.
- **`F8xx` mirrors Mode 09** (InfoTypes). `F802` is the VIN: do not publish it.
- **Zoe Ph2 names carry over to the BMS only.** `DB` and `DC` use the same `9xxx` DID family as the Zoe Ph2 LBC and LBC2, with the same lengths. `DA` and `DF` reuse Zoe DID numbers with other contents.
- **Offsets.** Several 32-bit counters carry an offset of `0x80000000` (or `0xFF800000` for minutes).
- **The pack has 92 cells in series.** The BMS exposes 96 cell-voltage slots; the last four read zero.

## BMS `DB`

Already covered by the OBDb signalset; the work here was to check it against a 2026 car.

| DID | Quantity | Decoding | Status | Evidence |
|---|---|---|---|---|
| `9002` | User state of charge | u16 / 100, % | identified | Tracks the displayed state of charge; the real SOC (`9001`) reads a few points higher |
| `9001` | Real state of charge | (u16 - 300) / 100, % | identified | Same DID as the Zoe Ph2 |
| `91C8` | Available energy | u24, Wh | identified | Consistent with user SOC times usable capacity |
| `9003` | State of health | u16 / 100, % | identified by source | No independent reference |
| `9005` | Pack voltage | u16 / 10, V | identified | Equals the sum of cell voltages. The original signalset used / 100, which is wrong for this pack |
| `9006` | Sum of cell voltages | u32 / 1024, V | identified | Equals the sum of the 92 cell DIDs. The original signalset called it an average with another divisor |
| `9284` | Pack current | s32 / 1000, A, positive while charging in the raw value | identified | After inversion: positive in traction, negative when lifting off, confirmed on a trip; sign in charge confirmed indirectly through the Mode 01 current |
| `9012` | Average pack temperature | u16 / 16 - 40, °C | identified | Equals the truncated mean of the 12 probes (`9131` to `913C`) |
| `9013`, `9014` | Minimum and maximum temperature | u16 / 16 - 40, °C | identified by source | They bracket the mean; not demonstrated, the probes being too close to each other |
| `925F` | Odometer seen by the BMS | u32 / 100, km | identified | Equals the supervisor odometer |
| `91CF` | Pack mileage | (u32 - 0x80000000) / 32, km | probable 4 | Lags the odometer by a constant offset on several paired points. Do not use it as an odometer |
| `9243` | Cumulative energy charged | u32 / 1000, kWh | identified, scope open | Higher than the total shown by the manufacturer's app; the supervisor keeps a close counter (`DA` `3061`) |
| `9210`, `9215` | Complete and partial charge counters | counters | identified by source | Their sum is well above the number of sessions in the manufacturer's app: top-ups while plugged in are probably counted one by one |
| `9245`, `9247` | Energy discharged, energy regenerated | u32 / 1000, kWh | identified | Consistent with each other and with the average consumption over the mileage |

Commands of the original signalset that do not answer on the 2026 car (`7F 22 31`): `912E`, `91C9`, `91EF`, `91F0`, `925A`. Four others answer with a shorter response than the signalset expects: `9129`, `91CC`, `9256`, `927A`.

## BMS second entity `DC`

Same physical unit as `DB` under a second address, with its own software reference. It corresponds to the Zoe Ph2 LBC2: high-voltage insulation measurement and a subset of the `9xxx` family. Which DIDs merely duplicate `DB` has not been sorted out.

## Supervisor `DA`

The most useful ECU and the largest: 1 040 DIDs, about 850 of which stay constant on a trip.

### Confirmed in live logs

| Group | DIDs | Decoding |
|---|---|---|
| Speed | `F40D` (km/h), `01F0`, `30CE` (/ 100), `11C8` (/ 10) | Match the brake ECU speed |
| Odometer | `F4A6` (/ 10 km), `F0D0` (whole km) | Follow the distance on three trips |
| Distance | `017D` | Counter in 10 m steps; `F817` holds distances in 0.1 km |
| Motor speed | `019D` (raw - 32 768), `30DC` (signed) | Proportional to speed, about 84 rpm per km/h, negative in reverse |
| Wheel speed | `30C7`, `30C8` | rpm |
| Accelerator | `F449`, `F44A` (% x 2.55), tracks `01EB`, `01EC` | Follow the Mode 01 pedal PID |
| Brake pedal | `01F3`, `026B`, `E10B`, `026A`, `03F5`, `03F7`, `0390` | Pressed / released |
| Selector | `020D` (2 R, 3 N, 4 D), `020F` (1 R, 2 N, 3 D) | |
| Reverse | `0215`, `E175` | |
| Gear engaged | `309B`, `309C`, `5001` | Engaged in R or D, not in N |
| Parking brake | `0296`, bit value 16 of `0330` | |
| Ignition | `E16A`, `01E8`, `31A7`, `02C5` (and `0106`, `033E` inverted) | |
| Wake state | `012C` | 0 asleep, 1 awake, 3 ready to drive |
| Ready to drive | `0193`, `01BA`, `0219`, `0256`, `0319`, `0349` | |
| State of charge | `F45B` (% x 2.55), `026F` (raw x 100 / 65 535), `01B9` (whole %) | |
| Pack voltage | `02C1` (/ 10 V) | Matches Mode 01 |
| Cell voltage min, max | `02BE`, `02BF` (/ 100 V) | Equal to pack voltage / 92 |
| 12 V network | `F442`, `0129`, `0159` | Follow the voltage measured by the adapter |
| Charge power | `3048` | Whole kW, AC and DC |
| Time | `015B` (s), `015A` (min), `F0D3`, `0430`, `30DF`, `30E2`, `318A`, `318B` | Counters |

### Same quantity on the supervisor, on the source ECU and in Mode 01

One road log read the same quantities on several ECUs in the same polling cycle. The reference is the ECU that produces the value; the other reading is compared with the reference interpolated at the same instant, on stretches where the reference is steady. The lag is the time shift that gives the best agreement, to a quarter of a second.

| Quantity | Reference | Other reading | Agreement on steady stretches | Lag |
|---|---|---|---|---|
| Speed | `2D` `4B04` | `DA` `01F0` | within the resolution of 0.01 km/h | none |
| | | `DA` `F40D`, Mode 01 `0D` | whole km/h, truncated: reads low by a third of a km/h on average | none |
| | | `DA` `30CE`, `11C8`, `DF` `F40D`, wheel speeds `2D` `4B00` to `4B03` | within half a km/h | not measurable at their polling rate |
| Pack voltage | `DB` `9005` | `DA` `02C1` | within 0.1 V | none |
| | | `DA` `F49A`, Mode 01 `9A` | within 0.1 V | 0.5 to 0.75 s |
| Pack current | `DB` `9284` | `DA` `F49A` (bytes 5-6, signed, / 10), Mode 01 `9A` | within about 1 A, resolution 0.1 A against 0.005 A | 0.5 to 0.75 s |
| User state of charge | `DB` `9002` | `DA` `026F` | within 0.01 point | |
| | | `DA` `F45B` | within 0.2 point, steps of 1/255 | |
| | | Mode 01 `5B` (answered by the BMS), `DB` `F45B` | truncated to 1/255: reads low by half a point on average | |
| Real state of charge | `DB` `9001` | `DA` `3011` | within half a point | |
| Odometer | `DB` `925F` | `DA` `F4A6` | within 0.05 km | |
| Battery temperature | `DB` `9012`, `9013`, `9014` | `DA` `3093`, `30B4`, `30B3` | whole degree against 1/16 degree | |
| Battery coolant | `DB` `91CD` | `DA` `30B6`, `3145` | whole degree | |
| Accelerator | `DA` `F449` | Mode 01 `49` | identical | none |
| Parking brake | `DA` `0296` | `2D` `4D11`, `4D12` | change within one read of each other | |

What follows from it:

- Speed, pack voltage, user state of charge, odometer and battery temperature can be read on the supervisor with no loss against the ECU that produces them.
- Pack current is the exception: the only reading without lag is the BMS one. No other supervisor DID was found to carry the pack current.
- The Mode 01 state of charge is not a rounding of the BMS value but a truncation, hence the constant low reading.
- Energy over the trip, integrated from voltage times current, agrees within 3 % between the BMS, the supervisor mirror and Mode 01, and with the trip computer. The polling period of 2 s does not allow a finer ranking. The BMS energy counters (`9245` minus `9247`) count about 7 % more; the cause is not established.
- In a DC fast charge the same holds: the supervisor voltage equals the BMS one, the supervisor charge power `3048` equals BMS voltage times current to the kW, and the supervisor charge currents `3049` and `5023` equal the magnitude of the BMS current. The charging station displays a few kW and about 2 V more.
- Energy in a DC fast charge: the BMS counter `9243` rises by about 98 % of the energy metered by the station, so it counts what enters the battery; in a single-phase AC charge it rises by about 90 % of the energy metered by the charging unit. The available energy `91C8` rises more than that while the battery warms up, and it stays within 0.1 kWh of the energy level the car reports to Android Automotive apps.
- State of health: only the BMS `9003` carries a value; the supervisor mirror `F4B2` is not fed.

### Probable

- Charge current flowing: `3050` (1), `3185` (2 in AC, 1 in DC), and `3088` in DC fast charge only (weak). They stay at 0 while the car is plugged in and waits for a scheduled start.
- Charge requested or in progress: `304B`, `3076`, already 1 while waiting for a scheduled start, back to 0 when the charge ends. Charge session, 1 from plugging in until unplugging, waiting included: `3083`, `3089`. Charge flap open or charging system awake, first to rise (before the cable is plugged in) and last to fall: `3058`, `E177`. These distinctions rest on one DC fast charge and one AC charge with a scheduled start, read every 20 s.
- Charge type: `305A` (0 none, 1 AC, 2 DC), known as soon as the cable is plugged in and kept until unplugging. Two AC charges and two DC fast charges observed.
- DC fast charge only: current `3049`, `5023`. `5029` steps down during the charge but the actual current stays above it: not the setpoint being followed.
- AC side: mains voltage `304E` (agrees with the charger's own reading).
- End-of-charge target `502E`; cumulative energy charged `3061`; real SOC `3011` (/ 2).
- Charge history: `3063` to `3070` hold the last ten charges (start time, duration, odometer in `306E`, and fields not decoded).
- Converter voltage or setpoint: `012B`, `012D`, `012E`, `0138`.
- Hazard lights `02D2`; accelerator released `0295`.
- Accelerator: pedal travel `02A8`, `02A9`, driver demand `029F`, end of travel `01FA` and bit 10 of `0393`.
- Cruise control state `0338`: 0 off, 3 armed, 6 regulating, 4 suspended with a stored speed (two road logs); speed limiter armed `02C6`, `032C` and bit 11 of `0393`; bit 0 of `032F` for either.
- Power state (off, ignition on without ready, ready): `01EF`, `0272`, `1086`, each with its own coding. `01C2` and `02D3` moved to identified after agreeing with the wake and ignition states in a road log and two charge logs; `30EE` is withdrawn, as it also changes while driving.
- Powertrain response setting `0299`, `0442`: they follow the response chosen in the custom drive mode, not the drive mode itself.
- Driver door `034C`, driver seat belt `031E`, central locking `30A4`.
- Air conditioning system running `0186`, `018F`, `0401`, `3072`, `E157` (weak): the five change together, with the same values for cold air and hot air. `3072` and `E157` also come on for a few minutes at the start of a DC fast charge, while the battery coolant warms up.
- 12 V network load `013C` (weak).
- Battery temperatures read as raw - 40: mean `3093`, maximum `30B3`, minimum `30B4`, coolant `30B6` and `3145`; each equals the BMS value to the whole degree over one road log.
- Other temperatures read as raw - 40 (`304C`, `501E`, `5025` to `5027`, `0324`): plausible, neither confirmed nor contradicted.

### Earlier guesses that live logs contradicted

Kept here because the same traps will catch others:

- `01B9` looked like a temperature in a single static read, then was named "displayed state of charge"; it is the BMS user state of charge rounded to the unit. The dashboard value differs from it by up to a point, below at low charge and above at high charge, and no DID read so far carries it.
- `304B` was read as "1 while the charge current flows" after a DC fast charge; an AC charge with a scheduled start showed it at 1 while the car waits with no current.
- `F0D3`, named "Display_Temperature" in another database, is a minute counter.
- `30D3` happened to read 92 and was taken for the cell count; it drifts from day to day.
- `E179`, `E17C`, `E17E`, `0196`, `015D` fell in the 12 V range in one read; none follows the 12 V network.
- `E14D`, `E150` looked like "vehicle stationary" but agree with it only 85 % of the time.
- `032F` was read as "brake and selector"; its bits are neutral, brake pedal, and cruise control or limiter armed.
- `0116` was read as a simple state; it is a bit field in which the brake pedal and an engaged gear each have a bit.
- Twelve states (`012F`, `0265`, `032D`, `032E`, `03E2` to `03E4`, `03E7`, `03FA`, `0408`, `3087`, `308B`) were described as "AC charging or ignition off", then as "specific to AC charging" because they stay constant through off, ignition and ready cycles. A DC fast charge with the car switched off showed nine of them following the supervisor sleep state (`012C` at 0), whatever the charge type. An AC charge during which the supervisor fell asleep and woke several times confirmed it. `012F` and `3087` did not move in the DC charge; `308B` moves in other situations and is withdrawn.

### Not found on `DA`

Regeneration level (including One Pedal), auto hold, steering angle, low beams, automatic wipers: no DID follows the announced actions, on the road (regeneration levels and drive modes changed at stops) or at standstill with one action at a time. The drive mode itself was not found either, only the powertrain response setting.

## Charger and DC/DC `DD`

One live log during an AC charge, with a stop, an unplug and a restart.

| DIDs | Quantity | Decoding | Status |
|---|---|---|---|
| `5000`, `5002` | Mains voltage | / 10, V; zero as soon as charging stops | identified |
| `5024` | Mains frequency | / 10, Hz; zero when not charging | identified |
| `3002`, `3032`, `5008`, `5036` | High voltage | / 10, V; matches Mode 01 | identified |
| `3004` | 14 V converter output voltage | / 1000, V | identified |
| `3010`, `3023` | 12 V voltage | / 1000, V; follow `3004`, slightly lower | probable 4 |
| `5032` | Maximum allowed AC current | / 10, A; equals the socket rating while charging | probable 4 |
| `3005` | Converter output current | / 10, A; not cross-checked | probable 3 |
| `5011` | Charge power | raw - 30 000, W | probable 3 |
| `5009` | Charger high-voltage output current | / 100, A | probable 3 |
| `5001` | Charger state | 131 charging, 133 stopped or unplugged, 134 plugged and waiting | probable 3 |
| `5015`, `5020` | Charging in progress | 1 / 0 | probable 3 |

Contradicted: `3006` is not the converter output power, `3011` is not a 12 V measurement, `3020` is a charge-related state and not a temperature, `5017` and `5025` are nominal values (frequency and voltage), not measurements. No charger DID reacts to the charge flap.

The supervisor and the charger agree on the 14 V network, the pack voltage, the charge power (the supervisor rounds and measures on the battery side) and the mains voltage. They do not agree on a mains-side current, so `DA` `3052` remains a hypothesis.

## Inverter `DF`

Not live-logged yet. From the static scan:

- DIDs cluster in `70xx` (measurements), `E0xx`/`E1xx` and `FDxx`.
- **Lead:** the 4-byte DIDs in `E1xx` read as IEEE 754 big-endian floats. `E136` and `E137` decoded that way equal the high voltage read elsewhere at the same moment, and other DIDs of the range give plausible temperatures. If confirmed, the range is already in physical units.
- `015A`, `015B` hold the same absolute time as on the supervisor.
- The best candidates for a first driving log are the DIDs that already moved between two reads at standstill: 4-byte signed integers oscillating around zero in `7038` to `703E` (phase currents, torque or speed).

## Brake system `2D`

Follows the CanZE ABS-VDC definitions of the Zoe Ph2 and the OBDb Nissan signalsets with matching lengths, hence 154 "probable" DIDs. Three were used as references in driving logs and behaved as expected: vehicle speed `4B04` (/ 100 km/h), longitudinal acceleration `4B07`, brake pressure `4B0E`. The Zoe formula for the yaw rate `4B0C` gives an impossible value at standstill: the scale differs. Regeneration split, auto hold and the electric parking brake states (`4D11`, `4D12`, `4D1F`) are the next targets.

## Second thermal ECU `98` and gateway `D4`

- `98`: 82 DIDs, role not established (heat pump, battery thermal circuit). Nothing decoded beyond identification.
- `D4`: 118 DIDs, of which 66 long responses were truncated in the scan and must be read again with flow control. No measurement expected.

## 11-bit ECUs

Only identification data has been read. See [02-ecus.md](02-ecus.md) and [03-11-bit-bus.md](03-11-bit-bus.md).

## Limits of these results

- One car, one software level, a few days of mild winter weather, mid-range states of charge. Scales were not checked at the extremes (cold, full or empty battery, high power).
- AC charging was observed with ignition off and DC fast charging with the car awake: some differences between the two may come from the ignition state rather than the charge type.
- The charger was logged once, in AC only. The inverter, the brake system, `98`, `DC` and `D4` were not logged at all.
