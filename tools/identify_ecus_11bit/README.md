# 11-bit ECU identification scripts

Read-only probe of the 11-bit diagnostic bus (500 kbit/s) through an ELM327-compatible Bluetooth LE adapter. Method and results: [docs/en/03-11-bit-bus.md](../../docs/en/03-11-bit-bus.md).

| File | Runs on | Needs |
|---|---|---|
| `identifier_ecus_11bits.py` | Desktop (tested on macOS, in simulation only) | Python 3 and `bleak` |
| `identifier_ecus_11bits_pythonista.py` | iPhone or iPad, in Pythonista (the version that ran on the car) | Nothing to install |

What they do:

1. Find the adapter by its Bluetooth name (contains "vlink" by default) and locate the ELM327 serial characteristics.
2. Probe: for each request address from `700` to `7FF`, send `3E 00` then `22 F1A0` while listening to every `7xx` identifier. Any positive response or refusal reveals an ECU and its response address.
3. Identify each pair found: read `F011`, `F18A`, `F187`, `F188`, `F191`, `F194`, `F195`, `F197`, `F1A0`, `F190`, `F18C`, with ISO-TP reassembly and handling of "response pending".
4. Standard PIDs: read the Mode 01 support masks (`01 00`, `01 20`, up to `01 C0`) with the broadcast request, on the 11-bit bus (`7DF`) then on the 29-bit bus (`18DB33F1`), then read every announced PID and record which ECU answers, with the raw bytes. About 30 seconds. Skip it with `--sans-mode01`, or `MODE01 = False` in the Pythonista version.
5. Restore the adapter defaults and disconnect.

They only send `3E 00`, `22` and OBD-II Mode `01`. No write, no session, no routine, no fault clearing.

Output: a readable summary, one CSV line per ECU and DID, the list of pairs found, the Mode 01 PIDs with the ECU that answers, and the raw ELM log. **The VIN (`F190`) and the serial number (`F18C`) are masked by default in all files.** The summary, the Mode 01 file and the raw log hold values read on the car (speed, odometer and so on): keep all three private as well. The option that shows the VIN and serial numbers (`--montrer-prives`, or `MONTRER_PRIVES` in the Pythonista version) is for private use: do not publish those files.

Try without a car: `python3 identifier_ecus_11bits.py --simulation` (fictitious ECUs, no Bluetooth).

The messages, option names and detailed notices are in French: [README.fr.md](README.fr.md) (desktop) and [README-pythonista.fr.md](README-pythonista.fr.md) (iPhone). Before a run, switch the ignition on and close Car Scanner and Pelican completely: an adapter already connected does not announce itself. Allow four to five minutes. If a run stops early, the partial results are still written and the log says where it stopped: describe the error message in words, do not post the files. Main desktop options: `--passes N`, `--debut HEX --fin HEX` (range), `--nom TEXT` (Bluetooth name fragment), `--sortie DIR` (output folder), `--forcer` (continue even if the adapter seems busy), `--aide` (help).

Licence: MIT.
