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

Privacy: the logs are private. Table `ZSESSION` holds the VIN, and several
identifiers return the VIN, serial numbers or the identification numbers of
the battery. Their payloads are replaced by `(masked)` unless
`--show-private` is given, and so is any payload that contains the VIN of
the session. The output still holds values read on a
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
# car. The list applies to every ECU on purpose: masking too much is the
# safe side. Keep it in step with tools/check_privacy.py.
PRIVATE_IDS = {"F190", "F802", "F18C", "F010", "FE08", "FE0A", "901B", "901C", "901D", "925E", "9282",
               "4B3A", "FD00", "FD01", "FD02", "FD03", "FD04"}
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


def read_log(label, path, show_private):
    """Aggregate the positive answers of one log by ECU, service and identifier."""
    con = sqlite3.connect("file:%s?mode=ro" % path, uri=True)
    vin_hex = ""
    session = con.execute("select ZVIN, ZSTARTED, ZAPPVERSION, ZSCANNERNAME from ZSESSION").fetchone()
    if session and session[0]:
        vin_hex = session[0].encode("ascii", "replace").hex().upper()
    table = {}
    readings = []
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
        private = (
            row["id"] in PRIVATE_IDS
            or row["service"] + row["id"] in PRIVATE_COMMANDS
            or (vin_hex and any(vin_hex[:16] in p or p in vin_hex for p in payloads if len(p) >= 8))
        )
        row["distinct_payloads"] = len(compared)
        row["truncated"] = "yes" if row["complete"] == 0 else ""
        row["payload"] = "(masked)" if private and not show_private else longest
        row["first"], row["last"] = utc(row["first"]), utc(row["last"])
        rows.append(row)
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


def run(logs, out_dir, show_private=False, with_readings=False):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    if inside_git(out):
        sys.exit("Refusing to write private tables inside a git work tree: %s" % out)
    infos, everything, series = [], [], []
    for label, path in logs:
        info, rows, readings = read_log(label, path, show_private)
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
        ]
        for i, (command, response) in enumerate(exchanges):
            con.execute("insert into ZCOMMANDRESPONSE (ZTIMESTAMP, ZSOURCE, ZCOMMAND, ZRESPONSE) values (?, 3, ?, ?)",
                        (20.0 + i, command, response.encode()))
        con.commit()
        con.close()
        infos, rows = run([("test", db)], tmp / "out", with_readings=True)
        series = (tmp / "out" / "pelican_readings.csv").read_text().splitlines()
        assert len(series) == 9 and vin[:16] not in "".join(series), series
        assert "0A0B0C" not in "".join(series), series
        by = {(r["ecu"], r["id"]): r for r in rows}
        assert set(by) == {("DA", "1111"), ("DB", "3333"), ("DB", "4444"), ("DA", "F190"), ("763", "5555"),
                           ("DB", "901D")}, set(by)
        assert by[("DA", "1111")]["distinct_payloads"] == 2 and by[("DA", "1111")]["received_bytes"] == 2
        assert by[("DB", "3333")]["payload"] == "01020304050607" and not by[("DB", "3333")]["truncated"]
        assert by[("DB", "3333")]["readings"] == 2 and by[("DB", "3333")]["distinct_payloads"] == 1
        assert by[("DB", "4444")]["truncated"] == "yes" and by[("DB", "4444")]["declared_bytes"] == 17
        assert by[("DA", "F190")]["payload"] == "(masked)"
        assert by[("DB", "901D")]["payload"] == "(masked)" and by[("DB", "901D")]["received_bytes"] == 3
        assert by[("763", "5555")]["payload"] == "00FF"
        assert vin[:16] not in (tmp / "out" / "pelican_dids.csv").read_text()
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--db", action="append", default=[], metavar="LABEL=PATH")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--show-private", action="store_true",
                        help="keep the payloads that hold the VIN or a serial number")
    parser.add_argument("--readings", action="store_true",
                        help="also write every positive answer with its time")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.db and args.out):
        parser.error("--db and --out are required")
    logs = [tuple(item.split("=", 1)) for item in args.db]
    infos, rows = run(logs, args.out, args.show_private, args.readings)
    for info in infos:
        print(info["log"], info["started"], info["exchanges"], "exchanges |", info["answers"])


if __name__ == "__main__":
    main()
