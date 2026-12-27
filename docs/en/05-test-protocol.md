# Test protocol

French version: [../fr/05-test-protocol.md](../fr/05-test-protocol.md)

Goal: change one thing at a time on the car, record what the ECUs answer, and deduce the meaning of the identifiers that are still unknown. This is step 4 of the [method](01-method.md).

The protocol was written before any live test. The part that was actually carried out, and what it taught, is in the last section.

## 1. Safety rules

- Read only: `22`, `3E 00` and the standard OBD-II modes `01` and `09`, nothing else. No write, no fault clearing, no actuator command, no session opening.
- No handling of the phone while driving. Either a passenger does it, or everything is started at standstill before leaving and stopped at standstill afterwards.
- Manoeuvres (firm acceleration, lift-off, hard braking) are done on a clear, dry road, with nobody behind, within speed limits. A test that cannot be done cleanly is postponed, not forced.
- Driver aids stay on. No test requires switching them off.
- Standstill tests are done with the parking brake applied, on flat ground away from traffic. N does not lock the wheels.
- While charging, do not touch the cable or the station during a recording. Stop the charge from the car or the station before unplugging.
- Remove the adapter from the socket after each session.
- If a warning appears on the dashboard during a recording, stop, remove the adapter, and note the message and the time.

## 2. What the tools allow

Throughput measured with a vLinker adapter (ELM327 v2.3) on this car:

| Situation | Throughput |
|---|---|
| Pelican PID Detector sweep, identifier refused | 45 ms per request, about 20 requests per second |
| PID Detector sweep, short response | about 60 ms |
| PID Detector sweep, multi-frame response | about 90 ms |
| Pelican normal monitoring (scan session) | 75 to 110 ms per request, about 10 reads per second |
| Switching ECU during monitoring | 0.25 to 0.4 s (3 to 6 adapter commands) |
| Car Scanner custom sensors | 14 to 22 reads per second, about 12 with the named files |

Consequences:

- You cannot follow everything fast. Following 20 identifiers gives one value every 1 to 2 s each; following 1 000 gives one value per minute.
- States must therefore be stable and held long enough for each identifier to be read at least twice. Road tests are built as plateaus for that reason.
- Group reads by ECU: each switch between two ECUs costs 3 or 4 reads in Pelican, about one in Car Scanner.
- One application at a time on the adapter.

## 3. Three recording methods

### M1. Snapshot by range (Pelican PID Detector)

Run the PID Detector on one ECU and a reduced DID range. The result is a photograph of every identifier of the range at one moment; compare the photographs of two states.

- For: no preparation, nothing forgotten, twice the throughput of monitoring.
- Against: one ECU and one range at a time, restarted by hand; at standstill only, since the app stops the sweep when the car moves.
- Settings: 29-bit strategy, service `22` only, ECU discovery off.

| Code | ECU | Range | Requests | Estimated time | Content |
|---|---|---|---|---|---|
| B1 | `DA` | `E100`-`E1FF` | 256 | 15 s | 118 DIDs |
| B2 | `DA` | `0100`-`04FF` | 1 024 | 1 min | 447 DIDs |
| B3 | `DA` | `3000`-`34FF` | 1 280 | 1 min 10 | 327 DIDs |
| B4 | `DA` | `5000`-`50FF` | 256 | 15 s | 45 DIDs, charging and preconditioning |
| B5 | `DF` | `7000`-`71FF` | 512 | 30 s | 138 DIDs, inverter measurements |
| B6 | `DF` | `E000`-`E1FF` | 512 | 30 s | 186 DIDs, including the float values |
| B7 | `DF` | `FD00`-`FDFF` | 256 | 15 s | 112 DIDs |
| B8 | `DD` | `3000`-`30FF` | 256 | 15 s | 27 DIDs, DC/DC |
| B9 | `DD` | `5000`-`50FF` | 256 | 15 s | 52 DIDs, charger |
| B10 | `98` | `3000`-`30FF` | 256 | 15 s | 37 DIDs, thermal |
| B11 | `2D` | `4A00`-`4DFF` | 1 024 | 55 s | 174 DIDs, braking |
| B12 | `DB` | `9000`-`92FF` | 768 | 50 s | 364 DIDs, BMS |

Full set B1 to B12: about 6 min. Reduced set (B1, B2, B5, B6): about 2 min 15. Charge set (B4, B8, B9, B12, B1): about 2 min.

### M2. Continuous monitoring with provisional signals (Pelican scan session)

Declare the identifiers to follow as provisional signals in a fork of the OBDb signalset, let Pelican read them in a loop while driving, and export the session.

This method failed for us on 19 December 2026 and worked on 24 December with a new fork (see [06-tools.md](06-tools.md)). Pelican does not read every signal in a loop: check in the export that yours were.

### M3. Custom sensors in Car Scanner

The method used for nearly all the logs.

- An import file (`.csp`, a JSON array) holds one sensor per DID: header `DADAF1` for the supervisor, command `22` + DID, formula giving the unsigned raw value of the first four bytes at most, no unit. Ready-made lists of this kind are `r5-da-raw.csp` and `r5-dd-raw.csp` in [`data/carscanner/`](../../data/carscanner/). The files with named sensors next to them serve another purpose (see [09-car-scanner.md](09-car-scanner.md)).
- Sensors are named `ECU` + address + DID (`ECUDA F449`) so that the display can be filtered on one ECU. Disable the app's base profile, otherwise its 150 or so sensors are read at every cycle.
- Pace: the priority 1/N of the editor is the field `SkipCycles` = N - 1. References at every cycle, 2- and 4-byte values 1/4, single bytes 1/10, tables 1/50, identification 1/100.
- A first full turn of about 1 000 DIDs takes a little over a minute; references then come back every 2 to 3 s.
- Measured later: about 45 ms per read, about 60 ms on the brake ECU, and about 45 ms more when the next read goes to another ECU. Sensors are read in the order of the import file, and every filtered sensor is read, whatever part of the list is on screen.
- All sensors of one priority are read in the same cycle, and the every-cycle sensors wait meanwhile. Spread a slow group over several priorities (1/10, 1/15, 1/25) to keep these bursts short.
- A command is sent once per cycle even when several sensors use it: repeating a reference sensor in the list does not make it read more often. Formulas can use bytes beyond the fourth.
- The recording exports as CSV, one line per read (`SECONDS`, `PID`, `VALUE`, `UNITS`), time in seconds since local midnight. Stop the recording before leaving the app.
- The export can contain GPS positions when standard sensors are displayed. Remove them before sharing a file.

## 4. References

A short set of signals already understood, read fast, to anchor everything else:

| ECU | DID | Quantity | Decoding |
|---|---|---|---|
| `DA` | `F449` | Accelerator pedal | raw / 2.55, % |
| `DA` | `F40D` ; `01F0` | Speed | raw, whole km/h ; raw / 100, km/h |
| `DB` | `9284` | Battery current, positive when discharging | -(signed raw) / 1000, A |
| `DB` | `9005` | Battery voltage | raw / 10, V |
| `2D` | `4B04` | Vehicle speed | raw / 100, km/h |
| `2D` | `4B07` | Longitudinal acceleration; senses the slope too | (raw - 127) x 0.1, m/s², zero to be checked at rest on flat ground |
| `2D` | `4B0E` | Brake pressure | signed raw, bar according to the source |

Current times voltage gives the electrical power, the main reference for finding torque, motor speed and power. Standard Mode 01 PIDs read in parallel (speed, pedal, state of charge, pack voltage and current) are independent references too.

## 5. What to note alongside

OBD recordings are only worth what they are compared with.

- For every recording: the software references of the ECUs it reads (`F188`, `F194`, `F195`, `F1A0`). A software update can change what a DID returns, so a decoding is tied to the software level it was observed on. Keep the references next to the recording; they describe the software level, not the car.
- At standstill, for each state: time to the second (clock of the phone that records), displayed state of charge and range, odometer, outside temperature, exact state (plugged or not, ready or not, selector, drive mode, regeneration level, consumers on), and while charging the power shown by the station or the car.
- On the road, write nothing. Announce each manoeuvre aloud ("plateau 90", "lift-off level 2") into a voice recorder or a dashboard video; the sound track is the notebook.
- Synchronisation: at standstill, car ready to drive, before leaving, press the brake pedal firmly three times. Read a brake DID at every cycle, and hold each press, and each pause, longer than the longest gap between two reads of that DID (several seconds when a slow group comes up). The presses are found in the recording and give the offset between the announcements and the data clock.

## 6. Phase 0: rehearsal at standstill

Validate the tooling once before anything else: that a restricted sweep works and how long it takes, that several sweeps chain in one file and that the export can be read back, that a recording session exports in a usable format, and that the synchronisation works. Also worth trying: a multi-DID read (`22` followed by two DIDs) on one ECU. If accepted, throughput could double; a refusal has no consequence.

## 7. Phase A: standstill tests

Change only one thing between two states. Wait 30 s after each change.

### A1. Power states

| No. | State | Looking for |
|---|---|---|
| S1 | Unplugged, ignition off, just after opening the door | Which ECUs answer |
| S2 | Unplugged, ignition on without being ready to drive | Wake-up states, HV contactors open |
| S3 | Unplugged, ready to drive, N, parking brake, all consumers off | Baseline for all the following tests |
| S3b | Same state ten minutes later | What drifts by itself (counters, temperatures) |

### A2. Driver controls (ready to drive, parking brake applied)

| No. | Action | Looking for |
|---|---|---|
| S4 | Selector N, D, R, foot on the brake | Selector position, direction |
| S5 | In N: accelerator at 0, about 25, 50 and 100 %, held 20 s | Raw pedal position, torque demand |
| S6 | Brake pedal released, light, firm, held 20 s | Pressure, pedal travel, stop-lamp switch |
| S7 | Steering wheel straight, half a turn left, half a turn right | Steering angle, to validate `2D` |
| S8 | Each drive mode | Drive mode, power limit in Eco |
| S9 | Each regeneration level, in D with the foot on the brake | Requested regeneration level, One Pedal |
| S10 | Parking brake applied, released | Parking brake states |

### A3. Consumers (ready to drive, N), one at a time, two minutes each

Heating at maximum; air conditioning at coldest; climate Eco setting; rear then front defrost; low beam, high beam, hazard lights; heated seats and steering wheel. The references are the DC/DC output (`DD` `3005`, current, and `3013`, power) and the battery current.

### A4. AC charging

| No. | State | Looking for |
|---|---|---|
| S20 | Flap open, cable not plugged | Flap state |
| S21 | Plugged, charge finished or limit reached | Comparison point on the same day |
| S22 | Charging for five minutes at full power, twice five minutes apart | AC current and power, charging state, sign of the battery current |
| S23 | Charge limit changed during the charge | The end-of-charge target must follow |
| S24 | Scheduled charge, plugged and waiting | Waiting state |
| S25 | Within two minutes after the end of the charge | State changes, new line in the charge history |
| S26 | Cabin preconditioning started from the app, car plugged in | Heating on mains power |

If possible, repeat S22 on a three-phase 11 kW station: the three phase currents of the charger then stand apart.

### A5. DC fast charging

One session is enough, ideally from a low state of charge to 80 % to cross the whole power curve: before the charge starts (which ECUs are present, charging modem), every five minutes during the charge (charge power, admitted power limit, temperatures, voltage and current requested from the station), and within two minutes after it stops. A photo of the station screen at each pass gives the comparison values.

### A6. Optional

V2L with a load of known power; a cold-soaked car; a full battery (regeneration limit near zero).

## 8. Phase B: road tests

Before leaving, at standstill: baseline state, synchronisation, recording started. Comfort mode, heating and air conditioning off unless stated, so that the measured power is the traction power.

| No. | Test | Looking for |
|---|---|---|
| R1 | Speed plateaus with cruise control (30, 50, 70, 90, 110 km/h), at least one minute or two list turns each | Motor speed (exactly proportional to road speed: the easiest identifier to find), torque and power in steady state |
| R2 | The same plateaus in the other direction | Removes wind and slope |
| R3 | 0 to 50 km/h at half pedal, three times | Motor torque, phase currents |
| R4 | 50 to 90 km/h at full pedal, three times | Maximum torque and power |
| R5 | R4 in Eco, then in Sport | Torque limitation by mode |
| R6 | 90 to 30 km/h foot off, for each regeneration level | Negative torque, sign of each quantity, regeneration level |
| R7 | 70 to 30 km/h, light constant braking | Regenerative and hydraulic shares |
| R8 | 70 to 30 km/h, firm braking | Switch to hydraulic braking |
| R9 | One Pedal from 50 km/h to a complete stop | End of regeneration at low speed, hold |
| R10 | Stop in D for 20 s, then creep | Creep torque |
| R11 | Stop on a slope, hold, restart | Hill start assist, slope |
| R12 | Reverse over 20 m | Sign of speed and motor speed |
| R13 | A full turn of a roundabout at constant speed | Left/right wheel difference, yaw rate, lateral acceleration |
| R14 | Steady climb then descent at 70 km/h | Sustained positive and negative power |
| R15 | Free trip of 20 to 30 km, trip computer reset | Energy counters, distance, average consumption |
| R16 | 15 min of motorway with heating or air conditioning | Motor, inverter and battery temperatures |

Cruise control disables the regeneration paddles: set the level before engaging it.

If time is short, three recordings carry most of the value: S3 (unplugged, ready to drive), S22 (AC charge in progress) and R1 (speed plateaus).

## 9. Analysis

- Static states: table of identifiers whose value changes between two states, with the action that changes them. An identifier that changes in no state leaves the candidate list.
- Plateaus: regression of each candidate against speed, electrical power and acceleration. A strong correlation gives both the meaning and the scale.
- Manoeuvres: the sign (traction or regeneration, forward or reverse) and the response time separate the remaining candidates.
- Charges: comparison with the station's values and with the supervisor's charge history.

Statuses and the confidence index follow the [method](01-method.md): a measured value is best seen in at least two independent situations and compared with a displayed or computed value.

Raw files stay out of any public repository: Pelican logs contain the VIN, some identifiers return serial numbers, and app recordings may contain positions.

## 10. What was actually done

With method M3, on the supervisor `DA` then on the charger `DD`:

1. **Elimination pass.** All supervisor DIDs logged at standstill, on a half-hour drive and during a DC fast charge. About three quarters of the DIDs never moved. A reduced list of about 300 moving DIDs came out of it.
2. **Announced actions.** A drive with the reduced list, each action announced aloud (selector, brake, parking brake, air conditioning, regeneration level and so on).
3. **Standstill state test.** One action at a time on the DIDs that only change at transitions.
4. **Full re-sweep while driving**, to look for settings that the reduced list had discarded (regeneration, auto hold, climate).
5. **Validation drive** with the named sensors, standard Mode 01 PIDs read in parallel.
6. **AC charge** seen from the supervisor, compared with the DC fast charge.
7. **AC charge seen from the charger**, with a stop, an unplug and a restart.
8. **State test at standstill on the DIDs that had never moved.** About 800 supervisor DIDs read on every list turn, and about thirty actions done one at a time (selector, pedals, steering, drive modes, regeneration levels, parking brake, climate, lights, cruise control and limiter, seat belt, door, power states), each held for a minute.
9. **Quick confirmation.** The DIDs that reacted, renamed with their hypothesis and read every 3 s, while the owner repeated the actions and checked the values on screen.
10. **Road log of duplicated quantities.** About 400 sensors on a free drive of some 20 km: the quantities read in several places every cycle, the other duplicates every fourth cycle, the varying supervisor DIDs more rarely. Regeneration levels, drive modes and cruise control announced by voice.
11. **DC fast charge log.** The whole supervisor, the BMS energy DIDs and the charger, from a short approach drive with navigation to the station until after unplugging. Charge readings taken as photos of the station screen. The car was switched off before plugging in; the socket kept answering while the supervisor reported itself asleep.
12. **AC charge log with a scheduled start.** Same list on a single-phase portable charging unit: flap opened, cable plugged in while the scheduler held the charge, charge forced, charge limit lowered and raised, cable unplugged while charging, plugged back in waiting, unplugged. Readings of the charging unit taken as screenshots of its app.
13. **Cross-analysis.** All the logs, the static sweep and the open sources read together by script (see [`tools/analysis/`](../../tools/analysis/)): each DID against every log that holds it, each quantity against its other readings, the clocks of the logs set right. A sample of the conclusions was then judged again without sight of them. Several published readings were withdrawn: they are listed in [04-findings.md](04-findings.md).
14. **Short logs after the cross-analysis.** With method M3, the discharge limit of the V2L changed twice at standstill, each change announced, then the start of an AC charge with the BMS and the charger read together. With method M2, two Pelican sessions on short drives, the second one until just after the car was plugged in: they gave the first live readings of `DF`, `98` and `2D` DIDs that no Car Scanner list held.
15. **Close to empty and close to full.** With method M3, the dashboard watched while the user state of charge was read, with a low battery, then at the end of a slow AC charge up to a full battery: the displayed percentage was announced or photographed at a few moments; in the second log, only at the start and at the passage to 100 %. The first log gave the present law of the displayed percentage, the second one checked it at the top of the scale. In that second log, the charge was first stopped at the limit of the driver, started again when the limit was raised, ended by itself, and the cable stayed in for a few more minutes.
16. **Survey with the full sensor file.** The full file of [09-car-scanner.md](09-car-scanner.md) read twice at standstill, a few minutes apart, between twenty and thirty minutes after unplugging, ignition off and car awake, then compared with the static scan: what should not move, what should have grown, and what follows an independent reading.

Lessons:

- The elimination pass is worth doing first, but it discards DIDs that only change with a setting not touched that day. Regeneration level and auto hold were searched again in the full list, and are not on the supervisor.
- State DIDs read only every 30 s are useless for announced actions: read them at every cycle.
- Voice announcements seemed to run 15 to 40 s ahead of the log, differently each time. The main cause was found later: the clock of the app is ahead of the true time, by an amount fixed within a log. Re-align each log on a measured event.
- Of about 800 DIDs that are constant on a trip, about 760 reacted to none of the thirty actions. The test eliminates far more than it finds, and that is its value.
- A list turn of half a minute dates an action to half a minute, and a 5 s brake press used as a marker is missed most of the time. Hold the marker longer than a list turn, or keep the list short enough to turn in a few seconds.
- Actions done less than a list turn apart cannot be told apart afterwards.
- Naming each sensor with its DID and its hypothesis, expected values included, lets the person in the car confirm or reject it on screen in seconds.
- The selector of this car has no P position: the rest state is N with the parking brake applied.
- Put the readings to compare in the every-cycle group, next to each other: two readings taken 50 ms apart can be compared in transients, two readings taken seconds apart only on steady stretches.
- With 14 every-cycle sensors and about 390 slower ones, the every-cycle period was 2 s in the median and several seconds whenever a slow group came up. This is enough to rank sources and to measure a lag to a quarter of a second, not to integrate energy precisely.
- Check that the app's built-in profile is switched off: its dozen Mode 01 requests were still read every cycle and cost almost a second each time.
- Never cut a log with a time of day typed by hand: the app may write GPS lines long after the last OBD reading.
- Check the clock of the log before dating anything: the time column of the app's log ran about a minute ahead of the clock used for the announcements and the photos. An event visible on both sides (here the energy shown by the charging station against the BMS counter) gives the offset. The offset is not constant: a later log of the same day was on time to within ten seconds.
- A waiting state tells charge states apart: plugged in with the scheduler holding the charge, some "charging" states are already set and others are not.
- The brake pedal cannot serve as a marker while the supervisor is asleep: its DID then reads "pressed" with no press.
- Photos of the charging station screen are a better charge record than dictated figures: power, voltage, current, energy and elapsed time at a known instant.
- A single static read produces convincing but wrong guesses (a value that falls in the 12 V range, a byte that happens to equal the cell count). See [04-findings.md](04-findings.md).
