# Method

French version: [../fr/01-method.md](../fr/01-method.md)

## Scope and rules

- Read only. The sweeps, the probe script and the live logs send only UDS `22` (ReadDataByIdentifier), `3E 00` (TesterPresent) and the standard OBD-II modes `01` and `09`. No write, no actuator test, no security access, no extended session.
- One exception to know about: the built-in ECU scan of Car Scanner, used once for the first inventory, also tries session requests (`10 C0`, `10 81`) and fault-reading services on every address, and the app clears fault codes when asked to. This is the app's own behaviour, not part of the method.
- Everything goes through the OBD socket, with an ELM327-compatible Bluetooth adapter and off-the-shelf phone apps.
- One car was studied: a Renault 5 E-Tech electric, model year 2026 before the range update of mid-2026 ("26a"), techno trim, comfort range 52 kWh - 150 hp (110 kW), as sold in France. Other trims, batteries (urban range 40 kWh), markets or software levels may differ.
- No value read on that car is published here. The VIN, serial numbers, positions, odometer readings, counters and measurement samples have been removed. Where an example helps, it uses made-up values and says so. Part numbers, software references, supplier codes and network names of the ECUs are kept, because they describe the model and its software level.

## Four steps

1. **Find the ECUs** that answer on both diagnostic buses (29-bit and 11-bit identifiers). See [02-ecus.md](02-ecus.md) and [03-11-bit-bus.md](03-11-bit-bus.md).
2. **List the readable identifiers** of each ECU by sweeping service `22` from `0000` to `FFFF`. Done on the eight 29-bit ECUs (2 761 DIDs). Not done on the 11-bit ECUs, where only identification DIDs were read.
3. **Form a hypothesis** for each identifier from open sources (OBDb signalsets, CanZE, ddt4all, ISO 14229 and SAE J1979), with a confidence index.
4. **Confirm or reject** the hypothesis with live logs while the car is driven, charged or operated at standstill, one action at a time, compared with what the car displays and with independent readings.

## Statuses and confidence

Each DID of the 29-bit ECUs has exactly one status, held in [`data/pids-29bit.csv`](../../data/pids-29bit.csv). The per-ECU sheets in [pids/](pids/) are generated from that file.

| Status | Meaning |
|---|---|
| identified | The DID is in an open source for the same ECU family with the same response length, or it belongs to a standard (ISO 14229, SAE J1979), or its structure was verified on the scan, or it was confirmed by live logs against an independent reading. |
| probable | A hypothesis with a confidence index from 1 to 5 (below). |
| unknown | None of the above. The remark says what is visible: all zero, ASCII, table, value that changes. |

| Confidence | Meaning |
|---|---|
| 5 or 4 | Matching open source on a neighbouring ECU, or cross-check between two ECUs, two moments or two logs. |
| 3 | The decoded value equals a known measurement at the same moment, or follows announced actions in one or two logs. |
| 2 or 1 | The value falls in the plausible range of a quantity, with no other evidence. A lead, not a result. |

In the live-logging sessions, three levels of proof were used before changing a status:

- **confirmed**: cross-checked with an independent measurement (standard PID read in parallel, another ECU, the dashboard) or found again on several announced actions in at least two logs;
- **probable**: consistent behaviour in one or two logs, with no independent cross-check;
- **hypothesis**: a single observation, or a scale that is not understood.

## Rules for formulas and sources

- A formula reflects the nature of the value: signed only for signed quantities (current, motor speed), unsigned for an odometer, a voltage or a counter, even when the result would be the same.
- When a quantity can be read in several places (a standard Mode 01 PID, the supervisor `DA`, the ECU that produces it), no source has priority by principle. Compare the readings on precision (resolution, agreement with each other and with the dashboard), reliability (available in every useful state, no gaps, no lag, decoding confirmed) and speed (request time and its effect on the whole polling loop, ECU changes included), and keep the best overall choice.
- Record each choice with the measurements behind it. Each change of ECU costs several adapter commands, which counts on the speed side.
- A tool constraint justifies a deviation from the standard definition only when it has been observed, and is then presented as a workaround.

## Pitfalls found

- The supervisor (`DA`) and the inverter (`DF`) answer DID numbers that CanZE knows from the Zoe Ph2, but with other lengths and other contents. Zoe names only carry over to the BMS (`DB`, `DC`) and, with caution, to the brake ECU (`2D`).
- Pelican's `results.ecumap` omits DIDs whose long response was truncated by the adapter (90 of 2 761 here). Count from the raw log (`db.sqlite`), and reassemble ISO-TP yourself.
- Counts in this repository include the 90 truncated responses. Without them: `DA` 1 020, `DF` 661, `98` 80, `D4` 52.
- Car Scanner names ECUs from an internal table, often inherited from Nissan: five of its thirteen 11-bit names are wrong or misleading on this car.
- A DID that is constant in one log may vary in a state that was not tried. "Constant" never means "useless".
- Voice-announced actions run ahead of the recording clock by a varying delay (15 to 40 s in our logs). Each log must be re-aligned on a measured event, such as a firm press on the brake pedal.
