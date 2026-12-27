# Findings

French version: [../fr/04-findings.md](../fr/04-findings.md)

This page summarises what is understood so far, ECU by ECU. The DID inventory covers the eight ECUs of the 29-bit bus only; the 11-bit bus is described in [03-11-bit-bus.md](03-11-bit-bus.md). For the 29-bit ECUs, the reference is [`data/pids-29bit.csv`](../../data/pids-29bit.csv) and the generated sheets in [pids/](pids/): if this page and the CSV disagree, the CSV wins.

No reading from the studied car appears here, except the highest voltage of its pack, rounded, because it describes the battery of the model. Evidence is described in words ("matches the Mode 01 pack voltage"), and encodings of states (`2` = R) are kept because they are part of the decoding. In the decodings, "raw" is the number as read, before any conversion, and the bytes of an answer are numbered from 1 after the DID.

## Overview

| ECU | Function | DIDs | Identified | Probable | Unknown | Followed in live logs |
|---|---|---|---|---|---|---|
| `DB` | BMS | 428 | 307 | 32 | 89 | yes, eight logs, two Pelican sessions, and a repeated survey of 146 DIDs at standstill |
| `DC` | BMS, second entity | 93 | 53 | 15 | 25 | no, but four DIDs compared in two surveys |
| `DA` | Supervisor (HEVC) | 1 040 | 183 | 199 | 658 | yes, twenty logs and two Pelican sessions, every DID that is safe to read |
| `DD` | Charger and DC/DC | 133 | 39 | 52 | 42 | yes, eight logs and one Pelican session |
| `DF` | Inverter | 663 | 173 | 40 | 450 | the speed; the high voltage, the clock and the odometer in a few readings |
| `2D` | Brake system | 204 | 20 | 144 | 40 | fifteen DIDs, plus thirteen compared in two surveys |
| `98` | Second thermal ECU | 82 | 15 | 23 | 44 | one DID, a few readings |
| `D4` | Gateway | 118 | 15 | 13 | 90 | no, but one DID compared in two surveys |
| Total, 29-bit bus | | 2 761 | 805 | 518 | 1 438 | |

"Identified" does not mean "measured". After the cross-analysis of December 2026 and the logs of 24 and 25 December, 532 DIDs have been followed in the live logs or in a repeated survey with a behaviour that fits the meaning given: 307 on the supervisor, 145 on the BMS, 36 on the charger, 28 on the brake ECU, ten on the inverter, four on the second entity of the BMS, one on the second thermal ECU and one on the gateway. For some thirty of them, most on ECUs seldom read, the proof is a comparison between two surveys only: the static scan of 16 December, and the reading of the full Car Scanner file on 25 December, several drives and charges later. The other identified DIDs are identification data, maps of the DIDs served, standard mirrors, or quantities named by an open source for the same ECU family. The notes of these last ones say "source only, not measured" or "standard only, not measured".

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/coverage-dark.svg">
  <img alt="Stacked bars: identified, probable and unknown DIDs of each 29-bit ECU, the numbers of the table above." src="figures/coverage-light.svg" width="400">
</picture>

## General rules that held

- **`F4xx` uses the encoding of Mode 01, but is not a copy of it.** On the supervisor, DID `F4nn` carries the quantity of the SAE J1979 PID `nn` with the standard encoding. Checked live for speed (`F40D`), odometer (`F4A6`), pedal (`F449`, `F44A`), state of charge (`F45B`), 12 V voltage (`F442`), outside temperature (`F446`), pack voltage and current (`F49A`) and battery temperatures (`F4B7`). The value may still differ from the one Mode 01 returns: `F45B` is rounded where the PID `5B`, answered by the BMS, is truncated. Two mirrors exist but are not fed: demanded torque (`F461`) and actual gear (`F4A4`) stay constant in every situation. Most of the value mirrors of the supervisor are not announced by its own support masks (`F400`, `F420`...), so the masks do not list everything that can be read.
- **Three ECUs answer Mode 01**, each for its own PIDs: the charger `DD` (speed `0D`, pedal `49`, the counters `21`, `30`, `31` and a few others), the BMS `DB` (`5B`, `9A`, `B2`, `BE`) and the supervisor `DA` (`51`, `9A`). The inverter `DF` holds `F4xx` mirrors but does not answer Mode 01. Outside temperature, odometer and 12 V voltage are not available in Mode 01, although the charger announces PID `42`: read them on the supervisor through service `22`.
- **`F8xx` mirrors Mode 09** (InfoTypes). `F802` is the VIN: do not publish it. CanZE names `0F` (type approval number) and `10` (protocol identification). The [manual of an OBD simulator](https://www.auelectronics.com/downloads/usermanual_simobd2can.pdf) (tables 2-7 and 4-13) names them too, as well as `17` (distance and fuel used) and `1C` (grid energy), with the lengths and the words found here. We found no name for `16`, `19`, `1D`, `8B` and `96`: on the supervisor, they are described from their behaviour or their content. The others are not decoded.
- **Zoe Ph2 names carry over to the BMS, and with caution to the brake ECU.** Of the DID numbers that `DB`, `DC` and `2D` share with the Zoe Ph2, more than nine out of ten have the same length. On `2D`, two formulas had to be dropped and several scales, signs or zeros corrected. On the BMS, the published scales of `9130`, `9268` and `9269` give impossible or implausible values: the notes say so. `DA`, `DF` and `DD` reuse Zoe DID numbers with other contents: every name of a quantity or state published for the Zoe or the Captur was tried on the supervisor, and none was confirmed.
- **DID maps.** Several ECUs hold bitmaps that list the DIDs they serve, one bit per DID. On the inverter, 138 masks announce exactly the DIDs that answered the sweep in the ranges they cover; 165 other DIDs, among them the whole `FDxx` block, are in no mask.
- **Offsets.** Several 32-bit counters carry an offset of `0x80000000` (or `0xFF800000` for minutes). Many signed quantities are sent unsigned with an offset (`32768`, `20000`, `30000`).
- **The pack has 92 cells in series.** The BMS exposes 96 cell-voltage slots; the last four read zero. The highest pack voltage read so far, at the end of the one full charge logged (slow, in AC), is about 396 V, or 4.30 V per cell on average. It is an observation on one car, not a limit published by the manufacturer.
- **A sleeping supervisor still answers.** With `012C` at 0, some states are stale or wrong: the brake pedal reads "pressed" with no press. Read `012C` first.

## State of charge: real, user, displayed

| State of charge | Where to read it | Decoding |
|---|---|---|
| Real, over the whole battery | `DB` `9001` ; `DA` `3011` | (raw - 300) / 100, % ; raw / 2, % |
| User, over the part the car lets you use | `DB` `9002` ; `DA` `026F`, `01B9`, `F45B` ; Mode 01 `5B` | raw / 100, % ; raw x 100 / 65 535, whole %, raw / 2.55 ; raw / 2.55, truncated to the percent |
| Displayed on the dashboard | in no DID found | experimental law, see below |

The user state of charge (`DB` `9002`) is the recommended value: it is read directly, with the finest step. It is not the figure of the dashboard, which is lower when the battery is low and higher when it is nearly full.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/levels-dark.svg">
  <img alt="Two gauges, values computed with the experimental law: 97 % user is 100 % displayed, 57 % is 57 %, 10 % is 7 %. The real one reads 0 to 5 points above the user one, then 1 to 2 below close to full." src="figures/levels-light.svg" width="400">
</picture>

### Displayed state of charge (experimental)

**This law was adjusted on a single car.** Whether it depends on the health of the battery, on its temperature or on the software is not known: do not use it on another car without checking it. It replaces the first version, (user - 2.9) / 0.95 rounded, which read about half a point too high near empty and reached 100 % slightly too late.

The percentage of the dashboard was found in no DID of the 29-bit bus, but on this car it can be computed from the user state of charge:

> displayed = (user - 3.45) / 0.94, rounded to the nearest whole number and capped at 100

The law gives the exact displayed figure in the 66 comparisons made between 4 and 99 % displayed. It was adjusted on those made up to 24 December, then it told in advance, to within a tenth of a point, the user state of charge at which the dashboard went to 100 % on 25 December: the formula gets there one or two steps of `9002` after the dashboard. Nothing was read below 4 % displayed. The whole part of (user - 2.98) / 0.94 gives the same figures: the readings do not tell which of the two the car computes. The user state of charge moves by steps of 0.07 point, so the last decimals have no meaning. The two scales cross near 57 %.

In other words, the car keeps a margin of about 3 points on both sides that the dashboard does not show: 100 % displayed comes near 97 % of user state of charge, and by extension of the law 0 % displayed near 3 %. In the one full charge logged, a slow one, the current went on for some forty minutes after the dashboard had reached 100 %; during the last ten or so of them, the user state of charge stood at 100 % too. Above about 97.5 % of user state of charge, the formula without its cap gives more than 100. No source describes the exact role of this margin.

### Gap between real and user

The gap between the real and the user state of charge is not constant, and it changes sign. In the logs up to about 80 % the real one reads higher, by almost nothing to four or five points; close to full, in the one full charge logged, it reads one to two points lower. The crossing itself was not logged: it is probably between 80 and 88 %. The gap depends on the level of the battery, and it seems to grow when the battery cools (probable).

## BMS `DB`

The best source for the battery: the finest values, with no lag. Already covered by the OBDb signalset; the work here was to check it against a 2026 car.

| DID | Quantity | Decoding | Status | Evidence |
|---|---|---|---|---|
| `9002` | User state of charge | u16 / 100, % | identified 5 | Copied by the supervisor and by Mode 01; not the displayed percentage, see above |
| `9001` | Real state of charge | (u16 - 300) / 100, % | identified 5 | The supervisor publishes the same value (`DA` `3011`) |
| `91C8` | Available energy | u24, Wh | identified 5 | Follows the user state of charge and the energy exchanged; grows with the battery temperature. Not a capacity |
| `9003` | State of health | u16 / 100, % | identified 4, source only | Constant in the logs, as expected over a few days |
| `9005` | Pack voltage | u16 / 10, V | identified 5 | Equals the sum of the cell voltages. The original signalset used / 100, which is wrong for this pack |
| `9006` | Sum of cell voltages | u32 / 1024, V | identified 5 | Equals the sum of the 92 cells. The original signalset called it an average with another divisor |
| `9007`, `9009` | Highest and lowest cell voltage | u16 / 1024, V | identified 5 | `9007` equals the highest of the 92 cells read in the same cycle; `9009` follows the lowest one, a few steps above it |
| `9284` | Pack current | s32 / 1000, A, positive when charging in the raw value | identified 5 | Sign and scale settled by the energy counters, while driving and in both charge types |
| `9012` | Average pack temperature | u16 / 16 - 40, °C | identified 5 | Equals the mean of the 12 probes (`9131` to `913C`) |
| `9013`, `9014` | Coldest and warmest probe | u16 / 16 - 40, °C | identified 5 | Equal to the minimum and the maximum of the 12 probes |
| `91CD` | Battery coolant | u16 / 16 - 40, °C | identified 5 | Its gap to the pack sets how fast the pack warms up; the place of the probe comes from the source |
| `9018` | Charging power the battery accepts | u16 / 100, kW | identified 5 | The power of a DC fast charge settles on it; exceeded at times by a few kW in the first minutes |
| `91C6`, `91C7` | Internal resistance, charge and discharge | u16 / 4, mOhm | identified 5 | Falls as the battery warms up. The measurement holds the scale within about 30 %; the direction comes from the source |
| `925F` | Odometer copied by the BMS | u32 / 100, km | identified 5 | Equals the supervisor odometer, ten times finer |
| `91CF` | Mileage stored by the battery | (u32 - 0x80000000) / 32, km | probable 4 | Rewritten by steps and behind the odometer. Do not use it as an odometer |
| `9243` | Energy that entered the battery during charges, total | u32, Wh | identified 5 | AC or DC; its increase follows voltage times current integrated over a charge, its absolute value was not checked |
| `9245`, `9247` | Energy discharged, energy recovered while driving | u32, Wh | identified 5 | Follow voltage times current integrated over a drive |
| `9210`, `9215` | Counters of complete and partial charges, according to the source | counters | identified 4 | `9210` gains one at the end of the one charge followed up to a full battery. `9215` gains one at the end of a charge stopped before 100 % and does not move at the end of the full one, so the two seem to separate complete and partial charges; but `9215` moves more often than the charge counter of the supervisor: what it counts is not established |
| `9011` | 12 V voltage | u16 / 1024, V | identified 5 | The scale comes from the source: the measurement alone does not quite rule out / 1000 |

The 92 cell voltages and the 12 probes are measured too. Balancing is counted by `9250`, which equals `9252` (car asleep) plus `9263` (car awake); the unit comes from the source. None of these counters moved during the end of a full charge, nor in the minutes after it.

Commands of the original signalset that do not answer on the 2026 car (`7F 22 31`): `912E`, `91C9`, `91EF`, `91F0`, `925A`. Four others answer with a shorter response than the signalset expects: `9129`, `91CC`, `9256`, `927A`.

## BMS second entity `DC`

Same physical unit as `DB` under a second address, with its own software reference. It corresponds to the Zoe Ph2 LBC2: high-voltage insulation measurement and a subset of the `9xxx` family. Sixty-seven of its 93 DIDs have a name in CanZE. None was followed live: four of them (`9007`, `9009`, `9261`, `9262`) were compared with `DB` in two surveys, and the names of the others rest on the source or a standard alone, except `920B`, which is only a guess.

## Supervisor `DA`

The most useful ECU and the largest: 1 040 DIDs. It coordinates traction and charging, and copies many measurements of the other ECUs, often with fewer digits. The tables below keep the useful DIDs; the sheet [ecu-da-supervisor.md](pids/ecu-da-supervisor.md) holds all of them.

### The battery seen from the supervisor

| DIDs | Quantity | Decoding | Status |
|---|---|---|---|
| `026F` ; `01B9` ; `F45B` | User state of charge | raw x 100 / 65 535, % ; whole % ; raw / 2.55, % | identified 5 |
| `3011` | Real state of charge | raw / 2, % | identified 5 |
| `02C1` | Pack voltage | raw / 10, V | identified 5 |
| `1153` ; `01A1` | High-voltage network, after the contactors: close to zero when they are open | raw x 5000 / 65 535, V ; about raw / 13, V | identified 5 |
| `03DB` | Pack current, positive when charging | (raw - 32 768) / 16.384, A | identified 5, strong discharges not checked |
| `F49A` | Pack voltage and current in one answer, current positive when discharging | bytes 3-4, u16 / 64, V ; bytes 5-6, s16 / 10, A | identified 5 |
| `02BE`, `02BF` | Lowest and highest cell voltage | raw / 100, V | identified 5 |
| `30B4`, `3093`, `30B3` | Coldest probe, mean, warmest probe | raw - 40, °C | identified 5 |
| `F4B7` | The same three temperatures in one answer | bytes 2, 4 and 3, raw - 40, °C | identified 5 |
| `30B6`, `3145` | Coolant at the battery inlet | raw - 40, °C | identified 5 |
| `0324` | Usable energy at 100 % user state of charge; grows with the battery temperature | whole kWh | identified 5 |
| `30A5` | Charging power the battery allows | whole kW | identified 5 |
| `0323` | Regeneration power allowed, copy of the BMS value | raw / 100, kW | probable 4 |

### Driving

| DIDs | Quantity | Decoding | Status |
|---|---|---|---|
| `01F0`, `30CE` ; `11C8` ; `F40D` | Vehicle speed | raw / 100 ; raw / 10 ; whole km/h, truncated | identified 5 |
| `0394` | Speed shown on the dashboard, about 1.02 x the actual speed + 2 km/h, with a floor at 20 km/h | raw / 100, km/h | identified 5 |
| `F4A6` ; `F0D0` | Odometer; `F0D0` moves to the next kilometre a little early | raw / 10, km ; whole km | identified 5 |
| `017D` | Distance counter | 10 m steps | identified 5 |
| `019D` ; `30DC` | Motor speed, about 84 rpm per km/h, negative in reverse | raw - 32 768 ; signed, rpm | identified 5 ; 4 |
| `30C7`, `30C8` | Wheel speed | raw, rpm | identified 5 |
| `02A3` ; `02B8` | Motor torque, negative in regeneration | signed / 10, Nm ; signed, Nm | identified 5 |
| `3066` | Torque requested by the driver | signed / 10, Nm | identified 5 |
| `01BE` ; `01DE` | Motor torque limit: the published torque at low speed, then what the published power allows | raw - 1 024, Nm ; (raw - 32 768) / 32, Nm | identified 5 |
| `30AF` | Traction power limit | raw, W | identified 5 |
| `30B1` | Mechanical power of the motor | signed, W | probable 4 |
| `0291` | Deceleration, computed from the speed: it does not see the slope | signed / 10, m/s² | identified 5 |
| `F449`, `F44A` ; `01EB`, `01EC` | Accelerator pedal, not zero with the foot off | raw / 2.55, % ; raw tracks | identified 5 ; 4 |
| `01F5` ; `02A8` ; `02A9` ; `029F` | Accelerator pedal, zero with the foot off | raw / 10, % ; 0 to 250 ; 0 to 255 ; 0 to 100 | probable 4 ; identified 4 ; identified 4 ; probable 4 |

### States of the car

| DIDs | State | Values | Status |
|---|---|---|---|
| `012C` | Wake state | 0 supervisor asleep, 1 awake, 3 ready to drive | identified 4 |
| `0193` ; `01BA`, `0219` ; `0349` | Ready to drive | 4 ; 1 ; 2, otherwise 0 | identified 4 |
| `0319` | Ready to drive, or charge active, like `3050` | 1, otherwise 0 | identified 4 |
| `01C2` ; `02D3` | Power state: ready, ignition on, off. Prefer `02D3`: after some sleeps, `01C2` reads 0 with the ignition still off | 1, 0, 2 ; 6, 3, 2 | identified 4 |
| `01E8`, `E16A`, `31A7` | Ignition on | 1, otherwise 0 | identified 4 |
| `020D` ; `020F` | Selector R, N, D | 2, 3, 4 ; 1, 2, 3 | identified 4 |
| `309B` ; `5001` ; `309C` | Gear engaged (R or D); `309C` is the opposite | 1 ; 1000 ; 0 | identified 4 |
| `0296`, bit 4 of `0330` | Parking brake applied | 1, otherwise 0 | identified 5 ; 4 |
| `01F3`, `026B`, `E10B` ; `026A` ; `03F7` | Brake pedal pressed | 1 ; 4 ; 2 | identified 4 |
| `0338` | Cruise control | 0 off, 3 selected, 6 regulating, 4 suspended | identified 4 |
| `02C6` ; `032C` | Speed limiter selected | 1 ; 2, otherwise 0 | identified 4 |
| `0299` ; `0442` | Powertrain response: normal, eco, sport | 0, 1, 2 ; 1, 3, 2 | identified 4 |
| `034C` ; `031E` | Driver door open ; driver seat belt unfastened | 1, otherwise 0 | identified 4 |
| `02D2` | Hazard lights on | 1, otherwise 0 | identified 4 |
| `30A4` | Doors locked recently: back to 0 about two minutes later, with the doors still locked | 1, otherwise 0 | probable 4 |

### Charging in progress

| DIDs | Quantity or state | Decoding | Status |
|---|---|---|---|
| `3058`, `E147` | Charge flap open | 1 ; 10000, otherwise 0 | probable 4 |
| `305A` | Plug inserted, and its type | 0 none, 1 AC, 2 DC | identified 5 |
| `304B`, `3076` | Charge requested, waiting for the timer included. In AC, `304B` stays at 1 after the end of the charge, until unplugging | 1, otherwise 0 | probable 4 |
| `3050` | Charge active, AC or DC; back to 0 when the current stops, plug still in, at the limit set by the driver as with a full battery. The static scan read 1 in AC with the battery at its limit, but the mains still fed the car | 1, otherwise 0 | identified 5 |
| `3088` | DC fast charge active | 1, otherwise 0 | identified 5 |
| `3087` | AC charge active | 1, otherwise 0 | probable 4 |
| `E187` ; `3055` | Duty cycle of the pilot signal. In AC, the current offered by the wallbox is the duty cycle x 0.6 A (IEC 61851-1); about 5 % in DC | raw / 100, % ; whole % | identified 5, one wallbox rating seen |
| `502C` | Power supplied by the station or by the mains | raw / 20, kW | identified 5 |
| `5023` ; `3049` | Current supplied by the DC station | (raw - 20 000) / 10, A ; whole A | identified 5 |
| `304E`, `3052` | Mains voltage and current | whole V, whole A | identified 5 |
| `3048` | Charging power planned or permitted, **not the power received** | whole kW | identified 5 |
| `F4B3` | Charging power entering the battery | bytes 2-3, u16 / 20, kW | identified 4, other fields not checked |
| `502D` | Power available for the charge | raw / 20, kW | probable 4 |
| `502E` | Charge limit set by the driver, in displayed percent | whole % | identified 4 |
| `3186` | Discharge limit of the V2L set by the driver | whole % | identified 4 |
| `305F` ; `3061` | Energy charged, since the last restart from zero and total | whole kWh ; raw - 0x80000000, kWh | identified 5 |
| `304C`, `501E`, `501F` ; `5025` to `5027` | Temperature of the AC inlet ; of the DC inlet | raw - 40, °C | probable 4 |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/charging-dark.svg">
  <img alt="Grid: DIDs 3058, 305A, 304B, 3050 and 30A2 of the supervisor, flap open, AC plug waiting and active, DC plug active and ended." src="figures/charging-light.svg" width="400">
</picture>

`3048` was first published here as the charging power received, which is wrong. In a DC fast charge it is the whole part of the power the battery allows (`DB` `9018`), also when the battery receives less. In an AC charge it is set before the current starts, far below that limit. To know what the battery receives, multiply its voltage by its current.

No DID read so far gives the time left: `5009` only keeps the duration estimated at the start.

### History of the last ten charges

The supervisor keeps ten charges, the most recent first. Each DID returns a list of ten values, one per charge. While a charge is running, the first value of the lists written at the start (`01C5`, `01C7`, `01CE`, `01D0`, `01D5`, `01DB`, `5009`) belongs to that charge, and the first value of the lists written at the end to the one before.

- **When:** start `3063`, end `3070` (minutes on the clock of the car, read live in `F0D3` and `015A`: `F0D3` minus the value gives the age of the charge), duration `3064`, odometer `306E`; odometer at the start `01DB`, finer, but some entries read zero or close to it.
- **How much:** user state of charge at the start `3065` and at the end `306D`, plug type `30C4` (1 AC, 2 DC, 0 when the car powers a device, V2L).
- **At what power:** available at most `306B` and on average `306C`; supplied `5005` and allowed by the battery `5006`, on average.
- **In what conditions:** warmest battery probe at the start `3068`, hottest point of the inlet `3069`, duration estimated at the start `5009`.
- **Since the previous charge:** energy spent on traction `01D0`, energy recovered `01CE`.
- **Why it ended:** `308D`, a hypothesis drawn from few cases.

These lists are a record of the owner's habits: never publish their content.

### Usage counters

Several counters go in pairs: a recent value, which may restart from zero, and a total. The definition of city driving and the list of times correspond in part to the usage data of the Californian regulation 13 CCR 1962.5; nothing says that the regulation applies to this car.

| DIDs (recent, total) | Counter | Decoding | Status |
|---|---|---|---|
| `011C`, `011D` | Time ready to drive | raw x 2, s, two top bits masked | probable 4 |
| `011A`, `011B` | Time ready at standstill | raw x 2, s, two top bits masked | probable 4 |
| `0118`, `0119` | Time in town, between about 1.6 and 60 km/h | raw x 2, s, two top bits masked | probable 4 |
| `01E5`, `01E6` | Distance | (raw - 0x80000000) / 1652, km | identified 5 |
| `305F`, `3061` | Energy charged | whole kWh ; raw - 0x80000000, kWh | identified 5 |

Outside the pairs: `30CF` counts the DC fast charges started, `30D3` the charges longer than five minutes, `31D8` the ready-to-drive starts, `016F` the wake-ups after a complete sleep, `0432` the seconds spent in traction, and `30BD` sorts the kilometres by speed band.

### Thermal circuit and 12 V network

| DIDs | Quantity | Decoding | Status |
|---|---|---|---|
| `F446` ; `02BD` | Outside temperature | raw - 40, °C ; raw x 265 / 65 535 - 60, °C | identified 5 ; probable 4 |
| `038E` | Atmospheric pressure | raw, hPa | identified 5, checked at standstill, reads a few hPa low on the road |
| `31B3` | Power of the climate compressor | raw x 10, W | identified 5, checked at moderate power |
| `30B7` | Power of the thermal circuit, compressor and battery heating | raw x 0.24, W | probable 4 |
| `31D3` ; `31D6` ; `31D4` | Energy of the compressor ; of the battery heating ; of the 14 V converter | raw - 0x80000000, J, zero assumed | probable 4 ; probable 4 ; identified 5 |
| `31D5` | Energy of the cabin heating? | raw - 0x80000000, J, zero assumed | probable 1 |
| `F442` ; `0129`, `0159` | 12 V voltage | raw / 1000, V ; raw / 100, V | identified 5 ; 5 and 4 |
| `012B`, `012D`, `0138` | Voltage setpoint of the 14 V converter | raw / 100, V | identified 5 |
| `013C` ; `0326` | Current of the 14 V network ; of the converter on the high-voltage side | whole A ; raw / 100, A | identified 5 |
| `0259`, `30BA` | Temperature of the power electronics | raw - 40, °C | identified 5, which stage is not established |
| `0401`, `3072`, `E157` | Climate system running, cooling or heating | 40 ; 245 ; 9599, otherwise another value | probable 4 |

With the car ready, at standstill and not charging, the energy counters of the supervisor account for what the battery delivers to about 1 %.

### Values that change level with speed

A few DIDs switch between fixed levels when the car speeds up or slows down. Their behaviour is measured; their role is not established.

- `10D4` and its copies (`308C`, `30BC`, `E10D`): one level at low speed, another above about 31 km/h, back below about 28 km/h. Other levels belong to charging.
- `E111`, `30EE` (the same divided by 100) and `025D`: change at about the same speeds.
- `E14D`, `E150`: 1 at standstill and low speed, 0 above about 20 to 26 km/h, back to 1 near 10 km/h; also 0 while a DC fast charge current flows.
- `308B` follows `10D4`: 15 on the two driving levels, 0 on the levels that belong to charging.

`10D4` and `E111` are probably limits of the thermal circuit, for example the speed of a compressor or fan lowered at low speed for noise. The pedestrian warning sound was examined as another explanation and does not fit: none of these values has a level of its own in the speed range where that sound is required, and that sounder has its own ECU (`73F`).

### Same quantity in Mode 01, on the supervisor and on the source ECU

The same quantity can often be read in three places. Several logs read them in the same polling cycle. The reference is the ECU that produces the value; the other reading is compared with it when both are read less than a second apart and the reference is steady. The lag is the time shift that gives the best agreement, to a quarter of a second.

| Quantity | Reference | Other reading | Agreement on steady stretches | Lag |
|---|---|---|---|---|
| User state of charge | `DB` `9002` | `DA` `026F` | within 0.05 point | up to 0.5 s |
| | | `DA` `01B9` ; `F45B` | rounded to the percent ; to 1/255 | |
| | | Mode 01 `5B`, `DB` `F45B` | truncated to the percent, then to 1/255: up to 1.3 points too low | up to 1.25 s |
| Real state of charge | `DB` `9001` | `DA` `3011` | rounded to the percent (its unit is half a point, but only whole percents were ever read) | |
| Pack voltage | `DB` `9005` | `DB` `9006` | the same voltage, finer | none |
| | | `DA` `02C1` | within 0.3 V | none measurable |
| | | `DA` `F49A` ; Mode 01 `9A` | within 0.3 V | 0.4 to 1 s ; 0.6 to 1 s |
| Pack current | `DB` `9284` | `DA` `F49A` ; Mode 01 `9A` | within about 1.5 A, resolution 0.1 A | 0.4 to 1 s ; 0.6 to 1 s |
| | | `DA` `03DB` | the same value at standstill and while charging, resolution 0.06 A | not measured on the road |
| Vehicle speed | `2D` `4B04` | `DA` `01F0` | the same value, no bias, resolution 0.01 km/h | none |
| | | `DA` `F40D` ; Mode 01 `0D` | whole km/h, truncated: half a km/h too low on average | none |
| Odometer | `DB` `925F` | `DA` `F4A6` | the same value, within 0.2 km (resolution 0.1 km) | |
| Battery temperatures | `DB` `9012`, `9013`, `9014` | `DA` `3093`, `30B4`, `30B3`, `F4B7` | whole degree against 1/16 of a degree | |
| Battery coolant | `DB` `91CD` | `DA` `30B6`, `3145` | whole degree | |
| Charging power the battery accepts | `DB` `9018` | `DA` `30A5` | whole kW, rounded | |
| Energy charged, total | `DB` `9243` | `DA` `3061` | whole kWh against 1 Wh; the two rise together, but their totals differ by a constant that is not explained | |
| State of health | `DB` `9003` | `DA` `F4B2`, Mode 01 `B2` | steps of 0.4 % against 0.01 % | |
| Accelerator pedal | `DA` `F449` | Mode 01 `49` | the same value | none |
| Parking brake | `DA` `0296` | `2D` `4D11`, `4D12` | the same state; the brake ECU answers poorly during charges | |

What follows from it:

- The closer to the source, the finer and fresher the value. Mode 01 is never better than the other two, and often worse.
- Pack current: read it on the BMS, right next to the voltage. `F49A` and the PID `9A` show the same sample, renewed about once per second. On the road, the power computed from `F49A` strays by several kW one time out of ten, and the energy of a drive was right in one log and a quarter too low in another: a fallback, not an equivalent.
- `03DB` is the only other pack current found on the supervisor. Its scale is checked at standstill and while charging, not on the road.
- Speed, voltage, state of charge, odometer and battery temperatures can be read on the supervisor alone if whole degrees are enough. The available energy, a fine state of health and a current without lag exist only on the BMS.
- The cost of a read does not separate the BMS, the supervisor and the charger: about 45 ms each, and about as much again when the next read goes to another ECU. The brake ECU takes about 60 ms. A Mode 01 request takes about 65 ms among others of its kind, and 150 to 300 ms between two service `22` requests.
- Energy in a DC fast charge: the BMS counter `9243` rises by about 98 % of the energy metered by the station; a little more than half of the difference went into heating the battery in the first minutes. In a single-phase AC charge it rises by about 90 % of the energy metered by the charging unit. One charge of each type was measured; the first minutes of another AC charge give about the same share, against the power measured by the charger.
- Traction: the battery power follows torque times motor speed within a few percent, plus the auxiliaries.

### Earlier readings corrected

Meanings published here before the cross-analysis of December 2026, or taken from another model, that the logs contradict. They are kept because the same traps will catch others.

| DIDs | Earlier reading | What the logs show |
|---|---|---|
| `DA` `3048` | charging power received | power planned or permitted: follows the limit of the battery in a DC fast charge |
| `DA` `01B9` | displayed state of charge, and before that a temperature | user state of charge, rounded to the percent |
| `DA` `02C5` | ignition on | ignition on with the cruise control or the limiter selected |
| `DA` `0319` | ready to drive | ready to drive, or charge active |
| `DA` `3058` | charging system awake or charge in progress | charge flap open |
| `DA` `3083`, `3089` | charge session | plug inserted, whatever its type |
| `DA` `30A4` | doors locked | doors locked recently |
| `DA` `0259`, `30BA` | 12 V voltage | temperature of the power electronics |
| `DA` `1153`, `01A1` ; `DD` `3002`, `5008` | battery voltage | voltage after the contactors, close to zero when they open |
| `DA` `0324` | temperature | usable energy at 100 % |
| `DA` `306B`, `306C` | power received during a charge | power available |
| `DA` `5029`, `502D` | currents of the DC fast charge | powers, in steps of 50 W; `5029`, a limit, remains a hypothesis |
| `DA` `10D4`, `308C`, `30BC`, `E10D` | driving threshold | stepped values, probably of the thermal circuit (role not established) |
| `DA` `3042` | pack current, in lists for other Renault models | something else |
| `DA` `E179`, `E17C`, `E17E`, `0196`, `015D` | 12 V voltage | none follows the 12 V network |
| `DA` `E14D`, `E150` | vehicle stationary | standstill and low speed, with hysteresis |
| `DA` `032F` | brake and selector | bit field: neutral, brake pedal, cruise control or limiter selected |
| `DA` `0116` | simple state of the powertrain | charge active in the first byte, bit field in the second |
| `DA` `30D3` | number of cells | charges longer than five minutes |
| `DA` and `DF` `F0D3` | "Display_Temperature" in another database | minute counter, the absolute time of `015A` |
| `DA` `012F`, `0265`, `032D`, `032E`, `03E2` to `03E4`, `03E7`, `03FA`, `0408` | specific to AC charging | eight of them say that the supervisor is asleep; `0265` follows its sleep only in part; `012F` did not move in the DC charge |
| `DB` `9215` | number of partial charges | counter tied to the charges, rule not established |
| `DD` `3005` | 0.1 A per unit | 0.05 A per unit |
| `DD` `3022` | temperature with an offset of 40 | offset of 52 |
| `DD` `3006`, `3011`, `3024` | converter power, 12 V voltage, converter temperature | none of the three; `3006` is a voltage |
| `DD` `5015`, `5020`, `5001` | charge in progress | mains present: blind to DC fast charges |
| `2D` `4D1E` | whole km/h | 0.01 km/h per unit |
| `2D` `4B0E` | unsigned pressure | signed |
| `DF` `FD80` | mask of supported DIDs | something else |

A value that falls in the 12 V range, a byte that happens to equal the number of cells, a state that agrees with "vehicle stationary" five times out of six: a single static read, or a single log, produces convincing but wrong names.

### Not found on `DA`

Regeneration level, One Pedal, auto hold, steering angle, low beams, automatic wipers, drive mode: no DID follows the announced actions, on the road or at standstill with one action at a time. Only the powertrain response of the drive mode is there (`0299`, `0442`). The regeneration level can be guessed from the torque requested with the foot off the pedal (`3066`). The other ECUs were hardly read during these tests, so the result holds for the supervisor only.

Also not found: the percentage of the dashboard (it can be computed), the time left to the end of a charge, the range announced to the driver, and a park position (the car has none; the parking brake is the closest state).

Most of the DIDs that stay unknown never changed in any log. They may be settings, or functions that this car does not have: nothing proves it. A few change without explanation, for example `0174`, `01C8`, `0293`, `1243` and `E107`.

## Charger and DC/DC `DD`

Its family is not the one of the Zoe charger: most of the published names are contradicted and none is confirmed. The decoding below comes from the logs of two AC charges, one DC fast charge, one drive and tests at standstill.

| DIDs | Quantity | Decoding | Status |
|---|---|---|---|
| `5000`, `5002` | Mains voltage, zero without the mains | raw / 10, V | identified 5 |
| `5005` ; `5006` | Current drawn from the mains, two measurements | (raw - 32 768) / 50, A | identified 5 ; probable 4 |
| `5011` ; `5010` | Power drawn from the mains, two readings | raw - 30 000, W ; raw / 2, W | identified 5 ; probable 4 |
| `5024` | Mains frequency, zero without the mains | raw / 10, Hz | identified 4 |
| `5032` | Maximum current announced by the pilot signal | raw / 10, A | probable 4 |
| `5009` | High-voltage output current, valid in AC charge only | raw / 100, A | identified 5 |
| `3002`, `5008` | High-voltage network, after the contactors | raw / 10, V | identified 5 |
| `3032`, `5036` | High voltage, battery side of the contactors | raw / 10, V | identified 5 |
| `3004` ; `3005` ; `3013` | 14 V converter: output voltage, current, power | raw / 1000, V ; raw / 20, A ; raw, W | identified 5 |
| `3010`, `3023` | 12 V voltage, two other measurements | raw / 1000, V | identified 5 |
| `3022`, `3036` | Temperature of a power electronics stage | raw / 10 - 52, °C | identified 5, which stage is not established |
| `3020` ; `3021` | Charge active, AC or DC | 132 ; 133 | probable 4 |
| `5001` | State of the charger | 130 or 131 with the mains present, 133 or 134 otherwise | probable 4 |
| `5015`, `5020`, `5030` ; `500B` | Mains present: blind to DC fast charges | 1, otherwise 0 (4 for `5030`) ; 5, otherwise 3 | probable 4 |

In the one AC charge followed with the BMS alongside, about 94 % of the power drawn from the mains comes out of the charger on the high-voltage side; the 14 V converter takes its share before the battery. The supervisor and the charger agree on the mains voltage and current, the 14 V network, the pack voltage and the charging power.

`5017` and `5025` are nominal values, not measurements: they do not change when the cable is unplugged. No charger DID reacts to the charge flap.

## Inverter `DF`

Only the vehicle speed (`F40D`) was followed without interruption. A few DIDs were read twice in a Pelican session of 24 December, and 41 were read again on 25 December, at standstill with a full battery. Everything else comes from the static scan:

- 138 DIDs are masks that list the DIDs served.
- Of the 135 DID numbers it shares with the Zoe Ph2, more than half have another length: the Zoe names do not carry over.
- The 4-byte answers of the `E1xx` block often read as IEEE 754 big-endian floats. `E136` and `E137` decoded that way, like `7091` and `7092` in tenths of a volt, follow the high voltage read elsewhere within about two volts, at mid charge and with a full battery; on which side of the inverter is not established. Part of the block at least is therefore already in physical units.
- `7091` (raw / 10, V) stays slightly below the pack voltage at three distant charge levels: probably the high voltage seen by the inverter. `7079`, `707E` and `7082` dropped within minutes after the car stopped, as temperatures would (seen once).
- `015A`, `015B` and `F0D3` hold the same absolute time as on the supervisor, and `F0D0` and `F4A6` the same odometer, checked in two surveys.
- Two guesses drawn from the static scan alone did not hold: `FD21` is not the user state of charge, and `1009` is not a temperature.
- The best candidates for a first driving log are the DIDs that already moved between two reads at standstill: 4-byte signed integers oscillating around zero in `7038`, `7039`, `703C` to `703E`, `7049`, `7054` and `7087` to `7089` (phase currents, torque or speed). For trip planning, the supervisor already gives torque, motor speed and mechanical power.

## Brake system `2D`

Same family as the brake ECU of the Zoe Ph2: 93 % of the DIDs they share have the same length. Its names carry over with caution. Fifteen DIDs were followed live, four of them on a few readings, and thirteen others were compared in two surveys, before and after a calibration of the tyre pressure monitoring.

- **Confirmed:** the four wheel speeds `4B00` to `4B03` and the vehicle speed `4B04` (raw / 100, km/h); the parking brake `4D11`, `4D12` (2 applied, 3 released) and its lamp `4D1F`; the reference speed of the parking brake `4D1E` (raw / 100, km/h, not whole km/h); the distance since the last calibration of the tyre pressure monitoring `4C21` (km).
- **Probable:** the odometer `4B06`, equal to the one of the BMS in two surveys; the time since the last calibration of the tyre pressure monitoring `4C20` (days), and the records of the past calibrations (`4C08` to `4C0B`, `4C10` to `4C13`, `4C18` to `4C1A`), which moved down by one place with the new one; the longitudinal acceleration `4B07`, an accelerometer that also sees the slope, with a scale checked against the speed and a zero that does not fall at the 127 of the source; the brake pressure `4B0E`, a signed value whose scale in bar comes from the source alone; the brake pedal `4B11` (1 pressed); the clamping force of the parking brake `4D0B`, `4D0C`, zero when released, unit assumed.
- **Dropped:** the Zoe formula of the yaw rate `4B0C`, which gives an impossible value at standstill, and the scale of `4C2C`, a share of time that would exceed 100 %.
- **Not measured:** the 120 or so other names, which rest on the source alone. For 47 of them the source gives a list of states, and the value of the full scan belongs to it. In two surveys, the tyre warnings `4C00` to `4C07` read neither 0 nor 1, and `4C04` to `4C07`, the slow leak warnings of the source, changed between the two: their meaning is not established. The history slots of these warnings (`4C0C` to `4C0F`, `4C14` to `4C17`, `4C1C` to `4C1F`) hold a filler value. Do not take any of them for warnings. The split between regenerative and friction braking and the auto hold have not been looked for.

This ECU answers only part of the requests during charges, down to one in five in a DC fast charge: do not build a charging display on it.

## Second thermal ECU `98` and gateway `D4`

- `98`: 82 DIDs, role not established (heat pump, battery thermal circuit). No open source describes this ECU. A few answers read as plausible temperatures. One of them, `301B`, equals the coolant temperature of the BMS (`DB` `91CD`) within one degree in one log: probably the battery coolant. No other meaning was confirmed live.
- `D4`: 118 DIDs. It is related to the secure gateway of the Zoe, which shares 32 DID numbers with it, but the lengths often differ and no name was checked. Sixty-six of its long answers were truncated in the sweep. No measurement expected.

## Truncated answers

Ninety long answers were cut by the adapter during the sweep: 66 on `D4`, 20 on `DA`, 2 on `DF`, 2 on `98`. For almost all of them, the start and the end could be put back together from the raw logs; the middle is still missing. The CSV gives the announced length. What could be read holds nothing useful for trip planning: most are almost empty, and the content of the 256-byte blocks that look random was not examined.

## 11-bit ECUs

Identification was read on every ECU. Two were swept, one in full and one in part, fifteen known DIDs were tried on a third, and nothing was followed live. See [02-ecus.md](02-ecus.md) and [03-11-bit-bus.md](03-11-bit-bus.md).

## What the open sources are worth on this car

Almost everything published on these ECUs goes back to one source, the definitions of the Zoe Ph2, which CanZE publishes and which OBDb, OVMS, WiCAN and the ABRP lists rewrite in part. An agreement between these projects counts as one witness. The pack current `9284`, absent from CanZE, is the notable exception.

| ECU | DID numbers shared with the Zoe Ph2 | Same length | Verdict |
|---|---|---|---|
| `DB` | 322 | 97 % | same family |
| `2D` | 160 | 93 % | same family |
| `DC` | 67 | 91 % | same family |
| `D4` | 32 | 56 % | related, names not checked |
| `DA` | 163 | 52 % | another family |
| `DF` | 135 | 43 % | another family |
| `DD` | 49 | 39 % | another family |
| `98` | 0 | | no source |

## Limits of these results

- One car, one software level, three days of recordings in a mild winter, plus a few logs of 24 and 25 December (V2L limit, low battery and start of an AC charge, two Pelican sessions, end of a full charge). The logs of those three days cover mid-range states of charge. Close to empty and with a full battery, everything was read at standstill: in the first case some 600 supervisor DIDs, the cell voltages and a few other BMS DIDs; in the second the DIDs of the full sensor file, in two short readings. Nothing was read in hard frost, or at 7 or 11 kW in AC.
- Four charges were followed, two AC and two DC, only two of them with the BMS read alongside; the first minutes of two more AC charges were read with it on 24 December, and the end of one, up to a full battery, on 25 December. One wallbox rating was seen.
- The state of health never moved: its scale comes from a source, not from a measurement.
- `DC` and `D4` were not followed live: four DIDs of the first and one of the second were compared in two surveys only. The inverter, `98` and the brake ECU were followed on ten, one and 28 DIDs only, most of them in those two surveys.
- Each DID was checked against the recordings that contain it, and a sample of the conclusions was judged again without access to them. An error contained in the recordings themselves would escape both.
