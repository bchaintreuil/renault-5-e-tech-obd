#!/usr/bin/env python3
"""List what each ECU answered in a Pelican log (`db.sqlite`).

Pelican stores every exchange with the adapter in table `ZCOMMANDRESPONSE`:
the command sent and the raw text returned by the ELM327, CAN identifiers
included. This script reassembles the ISO-TP frames itself and writes one
line per ECU and identifier:

    pelican_dids.csv   log, ecu, service, id, readings, complete readings,
                       declared and received length, number of distinct
                       payloads (among complete answers, or among cut ones
                       when none is complete), one payload, first and last
                       time (UTC)

It works on the `.pidinvestigation` sweeps and on the session exports
(`sessions.scanlogs`), which share the same schema. A response is
"truncated" when the first frame announces more bytes than the consecutive
frames delivered: those DIDs exist but their content is unknown.

With `--readings`, it also writes every positive answer with its time
(`pelican_readings.csv`), which turns a log into a time series: a sweep
reads most identifiers twice, and a session polls its signals for as long
as it runs.

Usage:

    python3 tools/analysis/pelican_dids.py --db <label>=<db.sqlite> \
        [--db <label>=<db.sqlite> ...] --out <dir outside the repository>

    python3 tools/analysis/pelican_dids.py --self-test

A long answer to the first of the two requests of a sweep is not lost: its
last consecutive frames arrive under the second request, without a first
frame. With `--tails`, the script joins them to the beginning they belong to
(`pelican_tails.csv`): the start of the answer, a gap of known length, its
end. The join is kept only when the sequence numbers follow each other and
the last one is the one that the announced length requires.

Privacy: the logs are private. Table `ZSESSION` holds the VIN, and several
identifiers return the VIN, serial numbers or the identification numbers of
the battery. Their payloads are replaced by `(masked)` unless
`--show-private` is given, and so is any payload that contains the VIN of
the session. `--private <file>` adds identifiers to hide, one `ECU,DID` per
line: use it with `--tails`, because the middle of a joined answer is unseen
and its content cannot be judged. The output still holds values read on a
car: the script refuses to write inside a git work tree.
Standard library only.
"""
import argparse
import collections
import csv
import datetime
import pathlib
import re
import sqlite3
import subprocess
import sys
import tempfile

# Identifiers known to return the VIN, a serial number or another number that
# belongs to one car or one part on this platform. `901B` to `9282` are read
# on the battery management system (identification and traceability numbers
# of the pack and of its board, vehicle identifier). `FE08` is a record of the
# thermal ECU that embeds the VIN, and `FE0A` sits next to it. `4B3A`, on the
# brake ECU, is the traceability record of a sensor according to the
# definitions published for the Zoe. On most of the ECUs swept, some of
# `FD00` to `FD04` return 256 bytes that look random (keys, signatures or
# certificates?): private until someone shows they are the same on every
# car. The gateway keeps mileages of the car in `0112` and `F1F0`, a recorded
# network frame in `0901`, a number of unknown nature in `F1F3`, and more
# opaque blocks (`1215` to `1240`, `FD10` to `FD20`). `91D1` to `9278` on the
# battery management system and `4BA0` to `4BA3` on the brake ECU hold the
# usage history of the car; `5070` to `5075` on the charger may be specific to
# it. The charge history tables of the supervisor are not in the list, because
# they are what an owner wants to read: do not publish them either.
# The list applies to every ECU on purpose: masking too much is the safe side. Keep it in step with tools/check_privacy.py.
PRIVATE_IDS = {"F190", "F802", "F18C", "F010", "FE08", "FE0A", "901B", "901C", "901D", "925E", "9282",
               "4B3A", "FD00", "FD01", "FD02", "FD03", "FD04",
               "0112", "F1F0", "0901", "F1F3", "1215", "1220", "1230", "1235", "1240",
               "FD10", "FD11", "FD12", "FD13", "FD14", "FD15", "FD16", "FD20",
               "91D1", "91D2", "91FF", "926E", "926F", "9270", "9271", "9272", "9273", "9274", "9275", "9276",
               "9277", "9278", "4BA0", "4BA1", "4BA2", "4BA3", "5070", "5071", "5072", "5073", "5074", "5075"}
PRIVATE_COMMANDS = {"0902"}
EPOCH = datetime.datetime(2001, 1, 1, tzinfo=datetime.timezone.utc)
FRAME = re.compile(r"^(18DAF1[0-9A-F]{2}|18DB33F1|[0-7][0-9A-F]{2})([0-9A-F]{2,16})$")


def utc(timestamp):
    if timestamp is None:
        return ""
    moment = EPOCH + datetime.timedelta(seconds=timestamp)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def sender(can_id):
    """Name the ECU from the CAN identifier of its response."""
    if len(can_id) == 8:
        return can_id[6:8]
    return can_id


def reassemble(text):
    """Return {sender: [(declared, payload hex), ...]} from an ELM327 answer."""
    pending = {}
    done = collections.defaultdict(list)
    for line in text.replace("\n", "\r").split("\r"):
        match = FRAME.match(line.strip().replace(" ", ""))
        if not match:
            continue
        ecu, data = sender(match.group(1)), match.group(2)
        kind = data[0]
        if kind == "0":
            length = int(data[1], 16)
            done[ecu].append((length, data[2:2 + 2 * length]))
        elif kind == "1":
            if ecu in pending:
                done[ecu].append(pending.pop(ecu))
            pending[ecu] = [int(data[1:4], 16), data[4:]]
        elif kind == "2" and ecu in pending:
            pending[ecu][1] += data[2:]
    for ecu, (length, payload) in pending.items():
        done[ecu].append((length, payload[:2 * length]))
    return done


def orphan_tails(text):
    """Return {sender: [(sequence number, data hex), ...]} for the ECUs that sent only consecutive frames."""
    frames, started = collections.defaultdict(list), set()
    for line in text.replace("\n", "\r").split("\r"):
        match = FRAME.match(line.strip().replace(" ", ""))
        if not match:
            continue
        ecu, data = sender(match.group(1)), match.group(2)
        if data[0] == "2":
            frames[ecu].append((int(data[1], 16), data[2:]))
        else:
            started.add(ecu)
    return {ecu: tail for ecu, tail in frames.items() if ecu not in started}


def join_tail(declared, start, tail):
    """Join the start of a cut answer and its orphan end.

    `declared` counts the bytes of the whole answer, `start` is the hex text
    of its first frame, `tail` the consecutive frames received later. Return
    (gap in bytes, end hex), or None when the frames cannot be that end.
    """
    first = len(start) // 2
    sizes = {len(data) // 2 for _, data in tail[:-1]} or {7}
    if len(sizes) != 1 or declared <= first:
        return None
    size = sizes.pop()
    needed = -(-(declared - first) // size)
    numbers = [number for number, _ in tail]
    if len(tail) > needed or any((b - a) % 16 != 1 for a, b in zip(numbers, numbers[1:])):
        return None
    if numbers[-1] != needed % 16:
        return None
    skipped = (needed - len(tail)) * size
    end = "".join(data for _, data in tail)[:2 * (declared - first - skipped)]
    return skipped, end


def read_log(label, path, show_private, private=frozenset(), tails=None):
    """Aggregate the positive answers of one log by ECU, service and identifier.

    When `tails` is a list, the cut answers whose end was found are added to it.
    """
    con = sqlite3.connect("file:%s?mode=ro" % path, uri=True)
    vin_hex = ""
    session = con.execute("select ZVIN, ZSTARTED, ZAPPVERSION, ZSCANNERNAME from ZSESSION").fetchone()
    if session and session[0]:
        vin_hex = session[0].encode("ascii", "replace").hex().upper()
    table = {}
    readings = []
    starts, ends = {}, {}
    counts = collections.Counter()
    query = "select ZTIMESTAMP, ZSOURCE, ZCOMMAND, ZRESPONSE from ZCOMMANDRESPONSE order by ZTIMESTAMP, Z_PK"
    for stamp, source, command, response in con.execute(query):
        counts["exchanges"] += 1
        command = (command or "").upper()
        if not re.match(r"^(01|09|21|22)[0-9A-F]{2,}$", command):
            continue
        service = command[:2]
        width = 4 if service == "22" else 2
        ident = command[2:2 + width]
        text = response.decode("latin-1", "replace") if isinstance(response, bytes) else str(response or "")
        positive = "%02X" % (int(service, 16) + 0x40) + ident
        counts["requests_" + service] += 1
        if tails is not None:
            for ecu, tail in orphan_tails(text).items():
                best = ends.get((ecu, service, ident))
                if best is None or len(tail) > len(best):
                    ends[(ecu, service, ident)] = tail
        for ecu, answers in reassemble(text).items():
            for declared, payload in answers:
                if not payload.startswith(positive):
                    continue
                key = (ecu, service, ident)
                row = table.setdefault(key, {
                    "log": label, "ecu": ecu, "service": service, "id": ident,
                    "readings": 0, "complete": 0, "polled": 0, "swept": 0,
                    "declared_bytes": 0, "received_bytes": 0,
                    "payloads": collections.Counter(), "cut": collections.Counter(),
                    "first": stamp, "last": stamp,
                })
                data = payload[len(positive):]
                head = len(positive) // 2
                row["readings"] += 1
                row["polled"] += source == 1
                row["swept"] += source == 3
                whole = len(payload) // 2 >= declared
                if not whole:
                    starts.setdefault(key, (declared, payload))
                row["complete"] += whole
                row["declared_bytes"] = max(row["declared_bytes"], declared - head)
                row["received_bytes"] = max(row["received_bytes"], len(data) // 2)
                row["payloads" if whole else "cut"][data] += 1
                row["last"] = stamp
                readings.append([label, "%.3f" % stamp, utc(stamp), source, ecu, service, ident,
                                 "yes" if whole else "", data])
    con.close()

    rows = []
    for key in sorted(table):
        row = table[key]
        # A sweep asks for each identifier twice, once telling the adapter to
        # stop after one frame: a long answer then comes back whole once and
        # cut once. Only like is compared with like, so that a cut answer is
        # not counted as a second value.
        payloads = row.pop("payloads")
        cut = row.pop("cut")
        compared = payloads or cut
        payloads = payloads + cut
        longest = max(payloads, key=lambda p: (len(p), payloads[p]))
        secret = (
            row["id"] in PRIVATE_IDS
            or (row["ecu"], row["id"]) in private
            or row["service"] + row["id"] in PRIVATE_COMMANDS
            or (vin_hex and any(vin_hex[:16] in p or p in vin_hex for p in payloads if len(p) >= 8))
        )
        row["distinct_payloads"] = len(compared)
        row["truncated"] = "yes" if row["complete"] == 0 else ""
        row["payload"] = "(masked)" if secret and not show_private else longest
        row["first"], row["last"] = utc(row["first"]), utc(row["last"])
        rows.append(row)
        if tails is None or not row["truncated"] or key not in ends:
            continue
        declared, start = starts[key]
        joined = join_tail(declared, start, ends[key])
        if joined is None:
            continue
        gap, end = joined
        head = 1 + len(row["id"]) // 2
        beginning = start[2 * head:]
        pieces = [vin_hex[i:i + 10] for i in range(0, len(vin_hex) - 9, 2)]
        hide = not show_private and (secret or any(piece in beginning or piece in end for piece in pieces))
        tails.append([label, row["ecu"], row["service"], row["id"], declared - head, len(beginning) // 2, gap,
                      len(end) // 2, "(masked)" if hide else beginning, "(masked)" if hide else end])
    if not show_private:
        hidden = {(r["ecu"], r["service"], r["id"]) for r in rows if r["payload"] == "(masked)"}
        for reading in readings:
            if (reading[4], reading[5], reading[6]) in hidden:
                reading[8] = "(masked)"
    info = {
        "log": label,
        "started": utc(session[1]) if session else "",
        "app": session[2] if session else "",
        "adapter": session[3] if session else "",
        "exchanges": counts["exchanges"],
        "requests_22": counts["requests_22"],
        "requests_21": counts["requests_21"],
        "requests_01": counts["requests_01"],
    }
    return info, rows, readings


def inside_git(path):
    try:
        probe = subprocess.run(
            ["git", "-C", str(path), "rev-parse", "--is-inside-work-tree"],
            capture_output=True, text=True,
        )
    except OSError:
        return False
    return probe.returncode == 0 and probe.stdout.strip() == "true"


FIELDS = ["log", "ecu", "service", "id", "readings", "complete", "swept", "polled",
          "declared_bytes", "received_bytes", "truncated", "distinct_payloads",
          "payload", "first", "last"]


TAIL_FIELDS = ["log", "ecu", "service", "id", "declared_bytes", "start_bytes", "gap_bytes", "end_bytes", "start", "end"]


def read_private(path):
    """Read the identifiers to hide, one `ECU,DID` per line; `#` starts a comment."""
    pairs = set()
    for number, line in enumerate(pathlib.Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = line.split("#")[0].strip().upper()
        if not line:
            continue
        ecu, comma, ident = (part.strip() for part in line.partition(","))
        if not re.match(r"^[0-9A-F]{2,3}$", ecu) or not re.match(r"^([0-9A-F]{2}){1,2}$", ident):
            sys.exit("%s, line %d: expected ECU,DID" % (path, number))
        pairs.add((ecu, ident))
    return pairs


def run(logs, out_dir, show_private=False, with_readings=False, private=frozenset(), with_tails=False):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    if inside_git(out):
        sys.exit("Refusing to write private tables inside a git work tree: %s" % out)
    infos, everything, series = [], [], []
    tails = [] if with_tails else None
    for label, path in logs:
        info, rows, readings = read_log(label, path, show_private, private, tails)
        series.extend(readings)
        per_ecu = collections.Counter((r["ecu"], r["service"]) for r in rows)
        cut = collections.Counter((r["ecu"], r["service"]) for r in rows if r["truncated"])
        info["answers"] = " ".join(
            "%s/%s:%d(%d cut)" % (e, s, n, cut[(e, s)]) for (e, s), n in sorted(per_ecu.items())
        )
        infos.append(info)
        everything.extend(rows)
    with open(out / "pelican_dids.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(everything)
    with open(out / "pelican_logs.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(infos[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(infos)
    if with_readings:
        with open(out / "pelican_readings.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["log", "timestamp", "utc", "source", "ecu", "service", "id", "complete", "payload"])
            writer.writerows(series)
    if with_tails:
        with open(out / "pelican_tails.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(TAIL_FIELDS)
            writer.writerows(tails)
    return infos, everything


def self_test():
    """Run on a made-up log; every value is fictitious."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        db = tmp / "db.sqlite"
        con = sqlite3.connect(db)
        con.execute("create table ZSESSION (ZVIN, ZSTARTED, ZAPPVERSION, ZSCANNERNAME)")
        con.execute("insert into ZSESSION values ('TESTVIN0000000001', 10.0, 'test', 'sim')")
        con.execute("create table ZCOMMANDRESPONSE (Z_PK integer primary key, ZTIMESTAMP, ZSOURCE, ZCOMMAND, ZRESPONSE)")
        vin = "TESTVIN0000000001".encode().hex().upper()
        exchanges = [
            ("221111", "18DAF1DA0562111101F4\r"),
            ("221111", "18DAF1DA0562111101F5\r"),
            ("222222", "18DAF1DA037F2231\r"),
            ("223333", "18DAF1DB100A623333010203\r18DAF1DB2104050607AAAAAA\r"),
            ("224444", "18DAF1DB1014624444010203\r"),
            ("2233331", "18DAF1DB100A623333010203\r"),
            ("22F190", "18DAF1DA101462F190" + vin[:6] + "\r18DAF1DA21" + vin[6:20] + "\r18DAF1DA22" + vin[20:34] + "\r"),
            ("225555", "7630562555500FF\r"),
            ("226666", "NO DATA\r"),
            ("22901D", "18DAF1DB0662901D0A0B0C\r"),
            # Long answers cut by the first request, whose last frames come back under the second one.
            ("2277771", "18DAF1D410206277772A2B2C\r"),
            ("227777", "18DAF1D42318191A1B1C1D1E\r18DAF1D4241F0000000000\r"),
            ("2288881", "18DAF1D410206288882A2B2C\r"),
            ("228888", "18DAF1D42218191A1B1C1D1E\r18DAF1D4231F0000000000\r"),
            ("2299991", "18DAF1D410206299992A2B2C\r"),
            ("229999", "18DAF1D42318191A1B1C1D1E\r18DAF1D4241F0000000000\r"),
            ("22AAAA1", "18DAF1D4102062AAAA2A2B2C\r"),
            ("22AAAA", "18DAF1D423" + vin[4:18] + "\r18DAF1D4241F0000000000\r"),
        ]
        for i, (command, response) in enumerate(exchanges):
            con.execute("insert into ZCOMMANDRESPONSE (ZTIMESTAMP, ZSOURCE, ZCOMMAND, ZRESPONSE) values (?, 3, ?, ?)",
                        (20.0 + i, command, response.encode()))
        con.commit()
        con.close()
        hidden = tmp / "private.txt"
        hidden.write_text("# made-up list\nD4,9999\n")
        infos, rows = run([("test", db)], tmp / "out", with_readings=True, private=read_private(hidden), with_tails=True)
        series = (tmp / "out" / "pelican_readings.csv").read_text().splitlines()
        assert len(series) == 13 and vin[:16] not in "".join(series), series
        assert "0A0B0C" not in "".join(series), series
        by = {(r["ecu"], r["id"]): r for r in rows}
        assert set(by) == {("DA", "1111"), ("DB", "3333"), ("DB", "4444"), ("DA", "F190"), ("763", "5555"),
                           ("DB", "901D"), ("D4", "7777"), ("D4", "8888"), ("D4", "9999"), ("D4", "AAAA")}, set(by)
        assert by[("DA", "1111")]["distinct_payloads"] == 2 and by[("DA", "1111")]["received_bytes"] == 2
        assert by[("DB", "3333")]["payload"] == "01020304050607" and not by[("DB", "3333")]["truncated"]
        assert by[("DB", "3333")]["readings"] == 2 and by[("DB", "3333")]["distinct_payloads"] == 1
        assert by[("DB", "4444")]["truncated"] == "yes" and by[("DB", "4444")]["declared_bytes"] == 17
        assert by[("DA", "F190")]["payload"] == "(masked)"
        assert by[("DB", "901D")]["payload"] == "(masked)" and by[("DB", "901D")]["received_bytes"] == 3
        assert by[("763", "5555")]["payload"] == "00FF"
        assert vin[:16] not in (tmp / "out" / "pelican_dids.csv").read_text()
        with open(tmp / "out" / "pelican_tails.csv", newline="") as f:
            ends = {r["id"]: r for r in csv.DictReader(f)}
        # 32 bytes, 6 in the first frame: frames 21 to 24, the last one holds 5 bytes. `8888` stops at 23: refused.
        assert set(ends) == {"7777", "9999", "AAAA"}, set(ends)
        joined = ends["7777"]
        assert joined["start"] == "2A2B2C" and joined["end"] == "18191A1B1C1D1E1F00000000", joined
        sizes = [int(joined[k]) for k in ("declared_bytes", "start_bytes", "gap_bytes", "end_bytes")]
        assert sizes == [29, 3, 14, 12] and sizes[0] == sum(sizes[1:]), sizes
        assert ends["9999"]["end"] == ends["9999"]["start"] == ends["AAAA"]["end"] == "(masked)"
        assert by[("D4", "9999")]["payload"] == "(masked)"
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--db", action="append", default=[], metavar="LABEL=PATH")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--show-private", action="store_true",
                        help="keep the payloads that hold the VIN or a serial number")
    parser.add_argument("--readings", action="store_true",
                        help="also write every positive answer with its time")
    parser.add_argument("--tails", action="store_true",
                        help="also join the cut answers whose last frames were received under the next request")
    parser.add_argument("--private", metavar="FILE", help="more identifiers to hide, one ECU,DID per line")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.db and args.out):
        parser.error("--db and --out are required")
    logs = [tuple(item.split("=", 1)) for item in args.db]
    private = read_private(args.private) if args.private else frozenset()
    infos, rows = run(logs, args.out, args.show_private, args.readings, private, args.tails)
    for info in infos:
        print(info["log"], info["started"], info["exchanges"], "exchanges |", info["answers"])


if __name__ == "__main__":
    main()
