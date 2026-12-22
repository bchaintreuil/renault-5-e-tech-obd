# Analysis scripts

French version: [README.fr.md](README.fr.md)

Scripts that index private recordings, confront them with open sources and grade what is known of each DID. They send nothing to a car: they only read files that were already recorded. Method: [docs/en/01-method.md](../../docs/en/01-method.md).

| File | Reads | Writes |
|---|---|---|
| `inventory_recordings.py` | Car Scanner recordings (`.csv`) and the sensor lists (`.csp`) that produced them | One line per recording, per sensor series and per request, and a coverage table: which DID was read in which recording |
| `pelican_dids.py` | Pelican logs (`db.sqlite` of a `.pidinvestigation` sweep or of a session export) | One line per ECU and identifier, with ISO-TP reassembly; with `--readings`, every positive answer with its time |
| `init_status.py` | `data/pids-29bit.csv` and the tables written by the two scripts above | The starting status table of a cross analysis: one line per DID, the published status, how the DID was observed, and empty columns for the analysis |
| `open_sources.py` | Public definition files of other projects for the same ECU family (OBDb signal sets, CanZE, WiCAN, ABRP, OVMS) and the OBDb signal set of the SAE J1979 PIDs, copied outside the repository, and the status table | One line per DID and per source: names, layout, length against the length the car answers, formula against the published one; the DIDs these sources define that the car does not answer; and how far each source is the same ECU family (share of its DIDs answered with the same length). With `--alias`, what a source defines for another address; with `--shared`, the names every source gives to the identifiers common to all ECUs; with `--obd-mirror`, the standard PIDs read as the DIDs `F4xx` |
| `ddt_projects.py` | The addressing plan of one vehicle project in ddt4all's `projects.json`, copied outside the repository, and `data/ecus.csv` | One line per diagnostic address of the plan, with the ECU of the inventory that answers there, and the projects that share the same plan. It names functions, never DIDs: ddt4all does not publish DID definitions |
| `source_fit.py` | The fields written by `open_sources.py`, Car Scanner recordings and their sensor lists, the index of Pelican readings and a table of judgements written by hand | Each field of each source decoded on the live recordings and on the answers of a sweep: range overall and per state, bits set outside the layout, values outside the stated range, whether anything moved; then the facts and the judgement per DID and source |
| `did_profile.py` | The index of Pelican readings and the coverage table | One line per DID of an ECU: how it was read (timed poll, sweep, live recording), whether its answer changed and which bytes change |
| `payload_forms.py` | The index of Pelican readings | One line per DID of an ECU: what its answers look like from their bytes alone (text, empty slot, float, signed number near zero, integer, long block) and whether they differ between readings |
| `support_masks.py` | The index of Pelican readings | For each DID that looks like a support mask (4 bytes for the next 32 DIDs, or 32 bytes for a block of 256), whether its bits announce exactly the DIDs the ECU answered; and the same result as checks per DID |
| `bms_checks.py` | The index of Pelican readings and Car Scanner recordings | Physical checks on the battery management system (sums, extremes, ranks, energy balances between readings that do not depend on each other): one line per check with its numbers and a verdict, and the checks that involve each DID |
| `compare_ecus.py` | The index of Pelican readings and a table of pairs written by hand | For each DID of one ECU, whether another ECU answers the same identifier with the same content: duplicate, own or undetermined; and the statements of the pairs table turned into checks per DID |
| `grade_dids.py` | The tables of the scripts above and a table of claims written by hand | A confidence grade or a nature for each DID of an ECU, from one fixed set of rules, with the rule applied. A check that rests on static readings alone never grades above C |
| `update_status.py` | The status table and a table of updates | The status table with the updates applied, after a copy of its previous state was saved next to it |

Rules they follow:

1. **Nothing private in the repository.** Recordings and logs hold values read on a car, positions, the VIN and serial numbers. The output tables hold values too, so each script refuses to write inside a git work tree. Give `--out` a path outside the repository.
2. **Masked by default.** `pelican_dids.py` replaces by `(masked)` the payloads that carry the VIN, a serial number, an identification number of the battery or another identifier of its private list, opaque 256-byte blocks included. `inventory_recordings.py` never copies positions: it only counts the lines that have one.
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
- A name written for another model is a claim, not a fact: decode the live recordings with the layout of the source before using it. On the ECUs of another family tried here, most names failed, and the ones that held were those of a standard or of a convention shared by all ECUs.
- A static check (an exact support mask, two ECUs that answer the same content in one sweep) shows that a description is consistent, not that a quantity is measured: it never grades above C.
- The DIDs `F400` to `F4FF` mirror the OBD-II PIDs by convention, but an ECU may serve a mirror with its own content, another length, or without answering the PID itself: check each one before reusing the layout of the standard.
- Integrating voltage times current over spaced readings under-estimates the gross energy flows when the current changes sign between two readings; only the net balance is unbiased. Judge an energy counter where the current is steady.

Licence: MIT.
