# Analysis scripts

French version: [README.fr.md](README.fr.md)

Scripts that index private recordings before they are analysed. They send nothing to a car: they only read files that were already recorded. Method: [docs/en/01-method.md](../../docs/en/01-method.md).

| File | Reads | Writes |
|---|---|---|
| `inventory_recordings.py` | Car Scanner recordings (`.csv`) and the sensor lists (`.csp`) that produced them | One line per recording, per sensor series and per request, and a coverage table: which DID was read in which recording |
| `pelican_dids.py` | Pelican logs (`db.sqlite` of a `.pidinvestigation` sweep or of a session export) | One line per ECU and identifier, with ISO-TP reassembly; with `--readings`, every positive answer with its time |
| `init_status.py` | `data/pids-29bit.csv` and the tables written by the two scripts above | The starting status table of a cross analysis: one line per DID, the published status, how the DID was observed, and empty columns for the analysis |

Rules they follow:

1. **Nothing private in the repository.** Recordings and logs hold values read on a car, positions, the VIN and serial numbers. The output tables hold values too, so each script refuses to write inside a git work tree. Give `--out` a path outside the repository.
2. **Masked by default.** `pelican_dids.py` replaces the payloads that carry the VIN or a serial number by `(masked)`. `inventory_recordings.py` never copies positions: it only counts the lines that have one.
3. **Runs without data.** Each script has a `--self-test` option that works on made-up values.
4. **Standard library only**, Python 3.

Things these scripts taught us, worth knowing before writing your own:

- A Car Scanner recording stores the result of each sensor formula, not the response bytes: only the bytes named in the formula are known.
- Car Scanner may write GPS lines long after the last OBD reading. The time span of a recording is the span of its OBD sensors; never cut a recording with a fixed time of day.
- A Pelican sweep asks for each identifier twice, the second time telling the adapter to stop after one frame. A long answer therefore comes back whole once and cut once: count identifiers, not commands, and compare whole answers with whole answers only.
- `metadata.json` of a `.pidinvestigation` archive holds the VIN, like table `ZSESSION` of the log.

Licence: MIT.
