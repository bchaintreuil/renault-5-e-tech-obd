# Method

French version: [../fr/01-method.md](../fr/01-method.md)

## Scope and rules

- Read only. The sweeps, the probe script and the live logs send only UDS `22` (ReadDataByIdentifier), `3E 00` (TesterPresent) and the standard OBD-II modes `01` and `09`. No write, no actuator test, no security access, no extended session.
- One exception to know about: the built-in ECU scan of Car Scanner, used once for the first inventory, also tries session requests (`10 C0`, `10 81`) on the 11-bit addresses and sends fault-reading services, and the app clears fault codes when asked to. This is the app's own behaviour, not part of the method.
- Everything goes through the OBD socket, with an ELM327-compatible Bluetooth adapter and off-the-shelf phone apps.
- One car was studied: a Renault 5 E-Tech electric, model year 2026 before the update of the model range of mid-2026 ("26a"), techno trim, comfort range 52 kWh - 150 hp (110 kW), as sold in France. Other trims, batteries (urban range 40 kWh, 36.5 kWh with LFP cells), markets or software levels may differ.
- No value read on that car is published here, except the highest voltage of its pack, rounded, because it describes the battery of the model. The VIN, serial numbers, positions, odometer readings, counters and measurement samples have been removed. Where an example helps, it uses made-up values and says so. Part numbers, software references, supplier codes and network names of the ECUs are kept, because they describe the model and its software level.

## Four steps

1. **Find the ECUs** that answer on both diagnostic buses (29-bit and 11-bit identifiers). See [02-ecus.md](02-ecus.md) and [03-11-bit-bus.md](03-11-bit-bus.md).
2. **List the readable identifiers** of each ECU by sweeping service `22` from `0000` to `FFFF`. Done on the eight 29-bit ECUs (2 761 DIDs). On the 11-bit bus, one ECU was swept in full and another in part, and fifteen known DIDs were tried on a third; only identification DIDs were read on the others, and no inventory is published for them.
3. **Form a hypothesis** for each identifier from open sources (OBDb signalsets, CanZE, OVMS, WiCAN, the ABRP lists, ddt4all, ISO 14229 and SAE J1979), with a confidence index. Names written for another model are tried one by one on the answers of this car.
4. **Confirm or reject** the hypothesis with live logs while the car is driven, charged or operated at standstill, one action at a time, compared with what the car displays and with independent readings. Then read all the logs together: each DID against every log that holds it, each quantity against its other readings, constants and negative results included.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/method-dark.svg">
  <img alt="The four steps: 24 ECUs found, of which 8 on 29 bits, 2 761 identifiers listed, 1 323 with a meaning, 532 measured." src="figures/method-light.svg" width="400">
</picture>

## Statuses and confidence

Each DID of the 29-bit ECUs has exactly one status, held in [`data/pids-29bit.csv`](../../data/pids-29bit.csv). The per-ECU sheets in [pids/](pids/) are generated from that file.

| Status | Meaning |
|---|---|
| identified | The DID is in an open source for the same ECU family with the same response length, or it belongs to a standard (ISO 14229, SAE J1979), or its structure was verified on the scan, or it was confirmed by live logs against an independent reading. The index is 5 when the value was measured in live logs and cross-checked, or when it is standard identification data or a structure checked on the scan; it is 4 when the meaning rests on a source alone, or on announced actions alone. |
| probable | A hypothesis with a confidence index from 1 to 5 (below). |
| unknown | None of the above. The remark says what was observed: all zero, table, truncated answer, constant in the live logs that read it, change for a reason not found, never followed live. |

| Confidence of a probable DID | Meaning |
|---|---|
| 5 or 4 | Matching open source on a neighbouring ECU, or cross-check between two ECUs, two moments or two logs. |
| 3 | The decoded value equals a known measurement at the same moment, or follows announced actions in one or two logs. |
| 2 or 1 | The value falls in the plausible range of a quantity, with no other evidence. A lead, not a result. |

A status says how sure the meaning is, not whether a value was measured. When the meaning comes from an open source or a standard alone and no live log has checked the value, the remark ends with "source only, not measured" or "standard only, not measured". Identification data and maps of DIDs carry no such mention: they hold no quantity to measure. The `evidence` column of the CSV sums it up in one word: `measured` (followed in live logs or in a repeated survey, and behaves as its meaning says), `source` (the meaning comes from an open source, a standard, the structure of the answer, or an equality with another DID, often of another ECU, in the full scan alone) or `hypothesis` (a lead, explained in the remark).

In the live-logging sessions, three levels of proof were used before changing a status:

- **confirmed**: cross-checked with an independent measurement (standard PID read in parallel, another ECU, the dashboard) or found again on several announced actions in at least two logs;
- **probable**: consistent behaviour in one or two logs, with no independent cross-check;
- **hypothesis**: a single observation, or a scale that is not understood.

## Rules for formulas and sources

- Notation: "raw" is the number formed by the data bytes, most significant first, before any conversion. The bytes of an answer are numbered from 1 after the DID. "[bits a-b]" counts from the most significant bit, which is bit 0. "bit n" without brackets counts from the least significant bit of the byte or word (bit 0 = 0x01), and the mask is given in the formula. "22xxxx" in a remark is another DID of the same ECU, and "DADB 22xxxx" a DID of `DB`: `DADB` stands for its request identifier `18DADBF1`.
- A formula reflects the nature of the value: signed only for signed quantities (current, motor speed), unsigned for an odometer, a voltage or a counter, even when the result would be the same.
- When a quantity can be read in several places (a standard Mode 01 PID, the supervisor `DA`, the ECU that produces it), no source has priority by principle. Compare the readings on precision (resolution, agreement with each other and with the dashboard), reliability (available in every useful state, no gaps, no lag, decoding confirmed) and speed (request time and its effect on the whole polling loop, ECU changes included), and keep the best overall choice.
- Two readings of one quantity are compared pair by pair, within about a second, never by interpolation. The tolerance is written before the check, and rival readings (another signal, a shift in time) are tried the same way: a match counts only if the rivals do worse.
- Record each choice with the measurements behind it. Each change of ECU costs several adapter commands, which counts on the speed side.
- A tool constraint justifies a deviation from the standard definition only when it has been observed, and is then presented as a workaround.

What a request and its answer look like, with a made-up value:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/request-dark.svg">
  <img alt="Request 18DADBF1 229002, answer 18DAF1DB 6290021388, then 0x1388 = 5000, times 0.01, gives 50 %. Made-up value." src="figures/request-light.svg" width="400">
</picture>

## Pitfalls found

- The supervisor (`DA`) and the inverter (`DF`) answer DID numbers that CanZE knows from the Zoe Ph2, but with other lengths and other contents. Zoe names only carry over to the BMS (`DB`, `DC`) and, with caution, to the brake ECU (`2D`). The names of quantities and states published for the Zoe or the Captur were all tried on the supervisor: none was confirmed.
- Pelican's `results.ecumap` omits DIDs whose long response was truncated by the adapter (90 of 2 761 here). Count from the raw log (`db.sqlite`), and reassemble ISO-TP yourself. The log also holds the end of most truncated answers, under the following request: only the middle is lost.
- Counts in this repository include the 90 truncated responses. Without them: `DA` 1 020, `DF` 661, `98` 80, `D4` 52. The length given for a truncated response is the one the ECU announced.
- Car Scanner names ECUs from an internal table, often inherited from Nissan: five of its thirteen 11-bit names are wrong or misleading on this car.
- A DID that is constant in one log may vary in a state that was not tried. "Constant" never means "useless".
- Values that look right are the main trap: a byte in the 12 V range, a number equal to the cell count, a state that agrees with "vehicle stopped" most of the time. A single read, or a single log, is enough to believe them. The list of our own mistakes is in [04-findings.md](04-findings.md).
- Open sources copy each other: several projects that agree often repeat one origin, and count as one.
- The clock written by Car Scanner runs ahead of the true time by an amount that is fixed within a log but differs from one log to the next, from zero to about a minute. Each log must be re-aligned on a measured event, such as a firm press on the brake pedal, before it is compared with voice announcements or with another source.
- Never cut a log with a time of day written by hand. Car Scanner may write GPS lines long after the last OBD reading: the span of a log is the span of its OBD sensors.
- Pelican archives hold the VIN in two places at least: table `ZSESSION` of the log and the file `metadata.json`. The log also holds the answers to the private DIDs listed in [06-tools.md](06-tools.md): never share an archive as it is.
