# History of the investigation

French version: [../fr/history.md](../fr/history.md)

A short log of what was done and in which order. It shows how the understanding evolved, including the dead ends.

## 16 December 2026: inventory and static scans

- Complete 29-bit sweep with Pelican's PID Detector: discovery on the 256 addresses, services `21` and `22` on the eight ECUs that answer. About seven hours. Service `21` is refused everywhere.
- ECU scan with Car Scanner on both buses: the same eight 29-bit ECUs, thirteen 11-bit ECUs.
- Short Pelican sweep (`22 F180`-`F1A0`) on the thirteen 11-bit ECUs.
- First ECU inventory, with the Renault acronyms taken from the ddt4all and CanZE tables. Five Car Scanner names turn out to be wrong.
- First sort of the 2 761 DIDs by ECU against open sources. Finding: Zoe Ph2 names fit the BMS but not the supervisor or the inverter.
- List of 11-bit candidate addresses drawn from the Renault addressing table.
- Test protocol written (standstill, charging, road).
- Battery signals of the OBDb signalset checked on the 2026 car: most answer; two formulas are corrected (`9005`, `9006`); five commands do not answer.
- ABRP configuration analysed, extended to the supervisor (odometer, speed, outside temperature) and tried at standstill and during an AC charge.

## 17 December 2026: first drive

- Sign of the battery current confirmed on a trip. ABRP does not take regeneration for charging.

## 19 December 2026: live logging

- Provisional signals prepared for Pelican, first for the inverter and the supervisor, then for every supervisor DID at the owner's request (work one ECU at a time, starting with the supervisor).
- Pelican does not load the forked signalset, whatever its content. After several reductions down to a file identical to upstream, the approach is abandoned.
- Switch to Car Scanner custom sensors, generated from the DID list. Import, 29-bit headers and CSV export validated in a few short recordings.
- Elimination pass on the supervisor (standstill, road, DC fast charge): about three quarters of the DIDs are constant.
- Drive with announced actions: first named states (selector, brake pedal, parking brake).
- Standstill state test: brake pedal, selector, reverse, gear engaged, parking brake identified.
- Full re-sweep while driving: regeneration level and auto hold are not on the supervisor.
- Validation drive of the named sensors against standard PIDs.
- AC charge seen from the supervisor, then from the charger: mains voltage and frequency, high voltage, 14 V network confirmed; charger state, power and currents proposed.
- Session review: several guesses made from the static scan are contradicted and withdrawn.
- 11-bit probe by script with every response listened to: fourteen ECUs, two of them new (multimedia unit, charging PLC modem). The airbag ECU does not answer `3E 00`.
- Audit of all documents before publication; this repository is created from the audited material, with every reading from the car removed.

## 20 December 2026: test sessions

- Tooling check of Car Scanner (read time, read order, priorities), then a standstill state test on the supervisor DIDs that had never moved, and a quick on-screen confirmation: 27 more DIDs proposed, three earlier readings corrected.
- Road log of the quantities readable in several places: the supervisor copies of speed, pack voltage, state of charge, odometer and battery temperature equal the source ECU, and only the pack current is better read on the BMS.
- DC fast charge log: charge states split into current flowing, session and connector; supervisor power and current confirmed against the BMS; nine states first tied to AC charging turn out to follow the supervisor sleep state.
- AC charge log with a scheduled start: the waiting state separates "current flowing" from "charge requested"; one reading made after the fast charge is corrected, and the supervisor integer state of charge turns out not to be the displayed value.
- Second run of the 11-bit probe, with two requests per address: three more pairs answer, the airbag ECU, the wireless phone charger and `7F1`, which is still not identified.

## 21 to 23 December 2026: cross-analysis

- All the logs, the static sweep and the open sources read together by script (see [`tools/analysis/`](../../tools/analysis/)): each DID against every log that holds it, each quantity against its other readings.
- Open sources: the definitions published for the Zoe Ph2 are the origin of nearly all the names found elsewhere. The names of quantities and states were tried one by one on the supervisor, and none was confirmed.
- Clocks: the clock of the app runs ahead by an amount fixed within each log, up to about a minute. The delays reported earlier between announcements and logs came mostly from it.
- Displayed percentage: found in no DID, but computed from the user state of charge by a simple law.
- Published readings found wrong: `DA` `3048` is not the power received, `0259` and `30BA` are temperatures and not a 12 V voltage, `30A4` is not the state of the locks, `DD` `3005` counts in steps of 0.05 A. The full list is in [04-findings.md](04-findings.md).
- Independent review: a sample of the conclusions is judged again without sight of them, and a few more are corrected.
- Inventory rewritten from the result: 800 DIDs identified, 526 probable, 1 435 unknown, with the nature of the evidence in the notes.
- ABRP configuration revised from the result (displayed percentage computed, finer speed, charging flags and energy charged) and tried in the app at standstill: every key answers.

## 24 December 2026: V2L limit, second check of the decodings

- Short log at standstill, the discharge limit of the V2L changed twice on the screen of the car: `DA` `3186` follows it, `314A` does not and goes back to unknown. The 625 other DIDs read in that log did not move (long answers were read on their first four bytes only); their notes keep the count of logs of the cross-analysis.
- While a full sensor list for Car Scanner was being written, the decodings it uses were compared with the static scan and the logs. The counters of time awake of the supervisor start at `0x80000000`; the same zero is assumed for its energy counters and for the time spent in traction. `DA` `01DB` is probably the odometer at the start of the last ten charges.
- Some scales taken from the Zoe give impossible values on the BMS and the brake ECU, and some of their answers are only filler. They are withdrawn or marked in the notes.
- Pelican loads a forked signalset for the first time, from a new fork that keeps the name of the upstream repository. All of its 298 commands answer (see [06-tools.md](06-tools.md)).
- The two Pelican sessions, compared with the other logs, give a meaning to the high voltage of the inverter and to a coolant temperature of the second thermal ECU, and confirm that three of the bus bar voltages (`DB` `9222` to `9224`) follow the pack current. The slow leak warnings that the source announces on the brake ECU do not read as warnings.
- The distance since the last calibration of the tyre pressure monitoring is confirmed (`2D` `4C21`). The notes of the inventory were compared again with the logs: some fifty rows corrected, statuses unchanged, and the states that the source gives for 47 DIDs of the brake ECU added.
- A short log of the start of an AC charge, with the BMS and the charger read together, agrees with the earlier charges.
- Four sensor files for Car Scanner are published with the script that builds them (see [09-car-scanner.md](09-car-scanner.md)). They have not been tried in the app yet.
- The user state of charge becomes the recommended value everywhere. The law of the displayed one, adjusted on a single car, is now presented as experimental (see [04-findings.md](04-findings.md)); its revision waits for a recording close to full.
- Inventory at the end of the day: 802 DIDs identified, 523 probable, 1 436 unknown.

## 25 December 2026: full proofreading

- The whole repository was read again, line by line, against the logs, the static scan and the open sources, and each finding was checked a second time before being corrected. No scale changes.
- `DA` `0181` is no longer presented as a marker of AC charging: another AC charge contradicts it.
- The clock of the charge history is the one of `DA` `F0D3` and `015A`: each of the last ten charges can be dated.
- A public manual names the OBD InfoTypes `17` and `1C` with the lengths and the words found here: `DA` `F817` and `F81C` become identified.
- Figures of the car, of the inventory and of the charge states, and a page of diagrams, [10-architecture.md](10-architecture.md).
- Inventory after this proofreading: 804 DIDs identified, 521 probable, 1 436 unknown.

## 25 December 2026: end of a full charge, sensor files tried in the car

- First log of a charge up to a full battery. The displayed percentage follows a new law, adjusted on the readings of 24 December near empty and checked at the passage to 100 % (see [04-findings.md](04-findings.md)). It replaces (user - 2.9) / 0.95.
- Close to full, the real state of charge reads below the user one, not above. The current goes on for some forty minutes after the dashboard shows 100 %, and no sign of cell balancing was seen. The highest pack voltage read is about 396 V.
- `DA` `3050`, `0116`, `0256` and `0319` go back to 0 as soon as the current stops, plug still in. The notes, drawn from one static scan that read them as active with the battery at its limit, were too general.
- The Car Scanner files were tried in the car: every sensor answered. The codes of the units of the app were read on its screen, so the sensors now show their unit (see [06-tools.md](06-tools.md)).
- The reading of the full file, compared with the static scan of nine days earlier, confirms some thirty counters, clocks, voltages and tyre calibration records, most of them on ECUs seldom read. It withdraws two guesses on the inverter, `FD21` and `1009`.
- `DA` `01C2`, `033E`, `E10F` and `E138` may read as with the ignition on when the car has slept and has not been switched on since; not after every sleep. `02D3` and `E16A` do not.
- `DA` `0196` had a wrong guessed scale. With the new one, every value seen falls on a whole degree, and it equals `DF` `7010` each time both were read together. Two notes on the 14 V converter (`DD` `3012` and `3013`) held only with the climate compressor off.
- The ABRP page gains a step-by-step setup with screenshots, see [07-abrp.md](07-abrp.md).
- Inventory at the end of the day: 804 DIDs identified, 519 probable, 1 438 unknown.

## 27 December 2026: the pressure checked against the weather, signals merged into OBDb

- The scale of the atmospheric pressure (`DA` `038E`) is settled: one unit is 1 hPa, with no offset. At nine stops over two days, the average of each stop fits weather data brought to the GPS altitude. The former note, a fall slower than expected, came from comparisons made on the road, where the value reads low.
- Five proposals drawn from this inventory were merged into the OBDb repository for this model (see question 34 of [08-open-questions.md](08-open-questions.md)).
- A guide for contributors shows the method step by step on one example, see [11-contributor-guide.md](11-contributor-guide.md).
- A figure compares the real, user and displayed states of charge, in [04-findings.md](04-findings.md).
- Inventory at the end of the day: 805 DIDs identified, 518 probable, 1 438 unknown.

## 28 December 2026: a vehicle model for ABRP

- The owner's custom vehicle model for ABRP is published in [07-abrp.md](07-abrp.md#vehicle-model), with its import link, all its values and what each one rests on. The charge curve comes from published tests, the weight and the dimensions from Renault, the aerodynamic setting from simulated trips.
- A contributor reports that the French essential file imports into Car Scanner on Android.
