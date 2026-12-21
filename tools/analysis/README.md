# Analysis scripts

French version: [README.fr.md](README.fr.md)

Scripts that index private recordings, confront them with open sources and grade what is known of each DID. They send nothing to a car: they only read files that were already recorded. Method: [docs/en/01-method.md](../../docs/en/01-method.md).

| File | Reads | Writes |
|---|---|---|
| `inventory_recordings.py` | Car Scanner recordings (`.csv`) and the sensor lists (`.csp`) that produced them | One line per recording, per sensor series and per request, and a coverage table: which DID was read in which recording |
| `pelican_dids.py` | Pelican logs (`db.sqlite` of a `.pidinvestigation` sweep or of a session export) | One line per ECU and identifier, with ISO-TP reassembly; with `--readings`, every positive answer with its time |
| `init_status.py` | `data/pids-29bit.csv` and the tables written by the two scripts above | The starting status table of a cross analysis: one line per DID, the published status, how the DID was observed, and empty columns for the analysis |
| `open_sources.py` | Public definition files of other projects for the same ECU family (OBDb signal sets, CanZE, WiCAN, ABRP), copied outside the repository, and the status table | One line per DID and per source: names, layout, length against the length the car answers, formula against the published one; and the DIDs these sources define that the car does not answer |
| `did_profile.py` | The index of Pelican readings and the coverage table | One line per DID of an ECU: how it was read (timed poll, sweep, live recording), whether its answer changed and which bytes change |
| `bms_checks.py` | The index of Pelican readings and Car Scanner recordings | Physical checks on the battery management system (sums, extremes, ranks, energy balances between readings that do not depend on each other): one line per check with its numbers and a verdict, and the checks that involve each DID |
| `compare_ecus.py` | The index of Pelican readings and a table of pairs written by hand | For each DID of one ECU, whether another ECU answers the same identifier with the same content: duplicate, own or undetermined |
| `grade_dids.py` | The tables of the scripts above and a table of claims written by hand | A confidence grade or a nature for each DID of an ECU, from one fixed set of rules, with the rule applied |
| `update_status.py` | The status table and a table of updates | The status table with the updates applied, after a copy of its previous state was saved next to it |

Rules they follow:

1. **Nothing private in the repository.** Recordings and logs hold values read on a car, positions, the VIN and serial numbers. The output tables hold values too, so each script refuses to write inside a git work tree. Give `--out` a path outside the repository.
2. **Masked by default.** `pelican_dids.py` replaces the payloads that carry the VIN, a serial number or an identification number of the battery by `(masked)`. `inventory_recordings.py` never copies positions: it only counts the lines that have one.
3. **Runs without data.** Each script has a `--self-test` option that works on made-up values.
4. **Standard library only**, Python 3.
5. **Judgement stays in tables written by hand.** What a script cannot decide (what exactly a DID is claimed to be, which two DIDs hold the same quantity) is read from a small CSV written by hand. The rules are then the same for every DID, and the judgement can be reviewed line by line.

Things these scripts taught us, worth knowing before writing your own:

- A Car Scanner recording stores the result of each sensor formula, not the response bytes: only the bytes named in the formula are known.
- Car Scanner may write GPS lines long after the last OBD reading. The time span of a recording is the span of its OBD sensors; never cut a recording with a fixed time of day.
- A Pelican sweep asks for each identifier twice, the second time telling the adapter to stop after one frame. A long answer therefore comes back whole once and cut once: count identifiers, not commands, and compare whole answers with whole answers only.
- `metadata.json` of a `.pidinvestigation` archive holds the VIN, like table `ZSESSION` of the log.
- Open sources for one ECU family often copy a single origin. Their agreement counts as one source, not as a cross-check.
- A DID number does not carry over from one ECU to another, even between two processors of the same unit: compare lengths and contents first.
- A sweep reads two ECUs minutes apart. Compare their answers with the time between them in mind; a counter that gained what the time predicts is the best witness.
- Integrating voltage times current over spaced readings under-estimates the gross energy flows when the current changes sign between two readings; only the net balance is unbiased. Judge an energy counter where the current is steady.

Licence: MIT.
