#!/usr/bin/env python3
"""Turn the values of Car Scanner recordings back into response bytes.

Car Scanner logs the result of each sensor formula, not the bytes of the answer. Most formulas
of the sensor lists are of one kind: the big-endian integer of a few consecutive bytes, signed or not,
then scaled and shifted. Such a formula can be inverted exactly. For each formula the script works
out which bytes it reads, whether they are signed, the scale and the offset, by evaluating it on probe
bytes; it refuses to guess for a formula of another kind (a bit test, a float, a product of two
fields), as the named lists of data/carscanner/ hold some, and reports it as not invertible. It then turns every reading back into the integer and its bytes, groups
the sensors that read the same request, and says which bytes and which bits were seen to change.

Two habits of the application are handled here, because they distort counts and periods:

    echo lines    a reading is sometimes logged a second time 10 ms later with the same value: the echo
                  is dropped and counted;
    late lines    position lines may be written long after the last reading: the time span of a
                  recording is the span of the sensors of its list.

Tables written:

    formulas.csv   one line per formula: bytes read, signed or not, scale, offset, class, the inverse,
                   and how the inversion behaved on the recordings (readings, not exact, out of range)
    requests.csv   one line per recording and request (ECU and identifier): sensors, bytes known,
                   readings, period, distinct answers, bytes and bits that changed
    decoded/<recording>.csv   with --dump: every reading as time, request and known bytes

Usage:

    python3 tools/analysis/decode_recording.py \
        --recordings <dir with .csv> --lists <dir with .csp> [<dir> ...] \
        --out <dir outside the repository> [--pids data/pids-29bit.csv] [--dump]

    python3 tools/analysis/decode_recording.py --self-test

Other scripts import `load()` to get the decoded series of one recording.

Privacy: recordings are private (values read on a car, positions). The tables hold values too, so the
script refuses to write inside a git work tree. Positions are never read: of the sensors the application
derives from its GPS, `load()` keeps the speed alone, as a reading to compare with the speeds of the car.
Standard library only.
"""
import argparse
import collections
import csv
import json
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ECHO_SECONDS = 0.02
TOLERANCE = 1e-6
FORMULA_FIELDS = ["formula", "sensors", "lists", "class", "first_byte", "last_byte", "bytes", "signed", "scale",
                  "offset", "inverse", "reason", "readings", "not_exact", "out_of_range", "recordings"]
REQUEST_FIELDS = ["recording", "target", "service", "id", "length_bytes", "sensors", "formulas", "bytes_known",
                  "bytes_unknown", "readings", "echoes_dropped", "first", "last", "median_period_s",
                  "distinct_answers", "most_frequent", "share_most_frequent", "bytes_changing", "bits_changing",
                  "changes", "not_decoded"]

Formula = collections.namedtuple("Formula", "text invertible first width signed scale offset reason")


# --- formulas -------------------------------------------------------------------------------------------

def tokens(text):
    found = re.findall(r"\s*(SIGNED|[A-Z]|\d+\.\d*|\.\d+|\d+|[-+*/()])", text)
    if "".join(found) != re.sub(r"\s+", "", text):
        raise ValueError("unknown symbol")
    return found


def parse(text):
    """A formula as nested tuples: ('num', x), ('byte', letter), ('signed', node), (operator, left, right)."""
    items, position = tokens(text), [0]

    def peek():
        return items[position[0]] if position[0] < len(items) else None

    def take(expected=None):
        item = peek()
        if item is None or (expected and item != expected):
            raise ValueError("unexpected end" if item is None else f"unexpected {item}")
        position[0] += 1
        return item

    def atom():
        item = take()
        if item == "(":
            node = total()
            take(")")
            return node
        if item == "SIGNED":
            take("(")
            node = total()
            take(")")
            return ("signed", node)
        if item == "-":
            return ("-", ("num", 0.0), atom())
        if item in LETTERS and len(item) == 1:
            return ("byte", item)
        try:
            return ("num", float(item))
        except ValueError:
            raise ValueError(f"unexpected {item}") from None

    def product():
        node = atom()
        while peek() in ("*", "/"):
            node = (take(), node, atom())
        return node

    def total():
        node = product()
        while peek() in ("+", "-"):
            node = (take(), node, product())
        return node

    node = total()
    if peek() is not None:
        raise ValueError(f"unexpected {peek()}")
    return node


def evaluate(node, data):
    """The value of a parsed formula for {letter: byte}."""
    kind = node[0]
    if kind == "num":
        return node[1]
    if kind == "byte":
        return float(data[node[1]])
    if kind == "signed":
        value = evaluate(node[1], data)
        return value - 256 if value > 127 else value
    left, right = evaluate(node[1], data), evaluate(node[2], data)
    if kind == "+":
        return left + right
    if kind == "-":
        return left - right
    if kind == "*":
        return left * right
    return left / right


def letters_of(node, under_signed=False, found=None):
    """{letter: True when it sits under SIGNED()}."""
    found = {} if found is None else found
    if node[0] == "byte":
        found[node[1]] = found.get(node[1], False) or under_signed
    elif node[0] == "signed":
        letters_of(node[1], True, found)
    elif node[0] != "num":
        letters_of(node[1], under_signed, found)
        letters_of(node[2], under_signed, found)
    return found


def probes(width):
    """Byte patterns that tell an affine formula from any other: zeros, each byte alone, mixed patterns."""
    yield [0] * width
    for index in range(width):
        for value in (1, 127, 128, 255):
            pattern = [0] * width
            pattern[index] = value
            yield pattern
    state = 12345
    for _ in range(24):
        pattern = []
        for _ in range(width):
            state = (state * 1103515245 + 12345) % 2 ** 31
            pattern.append(state >> 16 & 255)
        yield pattern


def classify(text):
    """Work out what a formula reads. Invertible means: offset + scale x (integer of consecutive bytes)."""
    refused = lambda reason: Formula(text, False, 0, 0, False, 0.0, 0.0, reason)  # noqa: E731
    try:
        node = parse(text)
    except (ValueError, IndexError) as error:
        return refused(f"not understood: {error}")
    used = letters_of(node)
    if not used:
        return refused("reads no byte")
    places = sorted(LETTERS.index(letter) for letter in used)
    first, width = places[0], len(places)
    if places != list(range(first, first + width)):
        return refused("bytes not consecutive")
    signed_letters = [letter for letter, flag in used.items() if flag]
    if signed_letters and signed_letters != [LETTERS[first]]:
        return refused("SIGNED on another byte than the first")
    signed = bool(signed_letters)
    names = [LETTERS[first + index] for index in range(width)]
    try:
        offset = evaluate(node, dict(zip(names, [0] * width)))
        scale = evaluate(node, dict(zip(names, [0] * (width - 1) + [1]))) - offset
        if scale == 0:
            return refused("not the scaled integer of its bytes")
        for pattern in probes(width):
            integer = int.from_bytes(bytes(pattern), "big", signed=signed)
            expected, got = offset + scale * integer, evaluate(node, dict(zip(names, pattern)))
            if abs(got - expected) > 1e-9 * max(1.0, abs(expected)):
                return refused("not the scaled integer of its bytes")
    except ZeroDivisionError:
        return refused("division by zero")
    return Formula(text, True, first, width, signed, scale, offset, "")


def class_of(formula):
    if not formula.invertible:
        return "not invertible"
    parts = ["signed" if formula.signed else "unsigned", "integer"]
    if formula.scale != 1:
        parts.append("scaled")
    if formula.offset != 0:
        parts.append("shifted")
    return " ".join(parts)


def inverse_text(formula):
    if not formula.invertible:
        return ""
    text = "value"
    if formula.offset:
        text = f"(value - {formula.offset:g})" if formula.offset > 0 else f"(value + {-formula.offset:g})"
    if formula.scale != 1:
        text = f"{text} / {formula.scale:.10g}"
    return f"round({text})" + (f", two's complement on {formula.width} bytes" if formula.signed else "")


def to_bytes(formula, value):
    """(bytes or None, exact, in range) for one logged value."""
    integer = round((value - formula.offset) / formula.scale)
    exact = abs(formula.offset + formula.scale * integer - value) <= TOLERANCE * max(1.0, abs(value))
    low, high = (-(1 << 8 * formula.width - 1), (1 << 8 * formula.width - 1)) if formula.signed else (0, 1 << 8 * formula.width)
    if not low <= integer < high:
        return None, exact, False
    return integer.to_bytes(formula.width, "big", signed=formula.signed), exact, True


# --- recordings -----------------------------------------------------------------------------------------

class Request:
    """The readings of one request in one recording: times and the bytes known at each reading."""

    def __init__(self, key):
        self.key = key              # (target, service, identifier)
        self.sensors = {}           # sensor name: Formula
        self.times = []             # one entry per reading
        self.known = []             # {byte index: value} per reading
        self.echoes = 0
        self.not_decoded = 0

    def places(self):
        return sorted({place for reading in self.known for place in reading})

    def answers(self):
        """One tuple of bytes per reading, in the order of places(); None where a byte is not known."""
        places = self.places()
        return [tuple(reading.get(place) for place in places) for reading in self.known]

    def integer(self, first, width, signed=False):
        """[(time, integer of bytes first..first+width-1)] for the readings that know them all."""
        series = []
        for time, reading in zip(self.times, self.known):
            if all(first + index in reading for index in range(width)):
                raw = bytes(reading[first + index] for index in range(width))
                series.append((time, int.from_bytes(raw, "big", signed=signed)))
        return series


class Recording:
    def __init__(self, name):
        self.name = name
        self.list = ""
        self.requests = {}          # (target, service, identifier): Request
        self.other = collections.defaultdict(list)   # sensors of no list: [(time, value)]
        self.start = self.end = 0.0
        self.tally = collections.defaultdict(lambda: collections.Counter())   # formula text: counts


def match_list(names, lists):
    overlap = {name: len(names & set(sensors)) for name, sensors in lists.items()}
    best = max(overlap, key=lambda name: (overlap[name], -len(lists[name])), default="")
    return best if best and overlap[best] else ""


def load(path, lists, formulas=None):
    """Decode one recording. `lists` comes from inventory_recordings.load_lists()."""
    formulas = {} if formulas is None else formulas
    path = pathlib.Path(path)
    rows = [(time, name, value) for time, name, value, _ in inventory_recordings.read_recording(path)]
    recording = Recording(path.name)
    recording.list = match_list({name for _, name, _ in rows}, lists)
    last, moments = {}, []
    for time, name, text in rows:
        definition = lists[recording.list].get(name) if recording.list else None
        if definition is None:
            definition = next((sensors[name] for sensors in lists.values() if name in sensors), None)
        value = inventory_recordings.number(text)
        previous = last.get(name)
        last[name] = (time, text)
        if definition is None:
            kept = inventory_recordings.GPS_MARK not in name or name == inventory_recordings.GPS_SPEED
            if kept and value is not None:
                recording.other[name].append((time, value))
            continue
        key = (definition["target"], definition["service"], definition["id"])
        request = recording.requests.setdefault(key, Request(key))
        formula = formulas.setdefault(definition["formula"], classify(definition["formula"]))
        request.sensors[name] = formula
        if previous and 0 < time - previous[0] <= ECHO_SECONDS and previous[1] == text:
            request.echoes += 1
            recording.tally[formula.text]["echoes"] += 1
            continue
        moments.append(time)
        counts = recording.tally[formula.text]
        counts["readings"] += 1
        if not request.times or request.times[-1] != time:
            request.times.append(time)
            request.known.append({})
        if not formula.invertible or value is None:
            request.not_decoded += 1
            continue
        raw, exact, in_range = to_bytes(formula, value)
        counts["not_exact"] += not exact
        counts["out_of_range"] += not in_range
        if raw is None or not exact:
            request.not_decoded += 1
            continue
        for index, byte in enumerate(raw):
            request.known[-1][formula.first + index] = byte
    recording.start, recording.end = (min(moments), max(moments)) if moments else (0.0, 0.0)
    return recording


def place_name(place):
    """The letter Car Scanner gives to a byte, or its rank beyond the 26th: 'A', 'Z', '#27'."""
    return LETTERS[place] if place < len(LETTERS) else f"#{place + 1}"


def spans(places):
    """'A-D, I-J' for [0, 1, 2, 3, 8, 9]."""
    runs = []
    for place in places:
        if runs and place == runs[-1][1] + 1:
            runs[-1][1] = place
        else:
            runs.append([place, place])
    return ", ".join(place_name(a) if a == b else f"{place_name(a)}-{place_name(b)}" for a, b in runs)


def shown(answer):
    """Known bytes as hexadecimal, '..' for a byte that is not known."""
    return "".join(".." if byte is None else f"{byte:02X}" for byte in answer)


def describe(recording, request, length=""):
    """The line of requests.csv for one request."""
    places, answers = request.places(), request.answers()
    counts = collections.Counter(answers)
    changing, changes = collections.defaultdict(int), 0
    for before, after in zip(answers, answers[1:]):
        if before != after:
            changes += 1
        for place, old, new in zip(places, before, after):
            if old is not None and new is not None:
                changing[place] |= old ^ new
    gaps = [later - earlier for earlier, later in zip(request.times, request.times[1:])]
    most, share = counts.most_common(1)[0] if counts else ((), 0)
    unknown = [place for place in range(int(length))] if str(length).isdigit() else []
    unknown = [place for place in unknown if place not in places]
    target, service, identifier = request.key
    return {
        "recording": recording.name, "target": target, "service": service, "id": identifier, "length_bytes": length,
        "sensors": len(request.sensors),
        "formulas": " | ".join(sorted({formula.text for formula in request.sensors.values()})),
        "bytes_known": spans(places), "bytes_unknown": spans(unknown),
        "readings": len(request.times), "echoes_dropped": request.echoes,
        "first": inventory_recordings.hms(request.times[0]) if request.times else "",
        "last": inventory_recordings.hms(request.times[-1]) if request.times else "",
        "median_period_s": f"{statistics.median(gaps):.2f}" if gaps else "",
        "distinct_answers": len(counts), "most_frequent": shown(most),
        "share_most_frequent": f"{share / len(answers):.3f}" if answers else "",
        "bytes_changing": spans(sorted(place for place, mask in changing.items() if mask)),
        "bits_changing": " ".join(f"{LETTERS[place]}:{mask:02X}" for place, mask in sorted(changing.items()) if mask),
        "changes": changes, "not_decoded": request.not_decoded,
    }


def write_table(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def refuse_git_tree(folder):
    try:
        probe = subprocess.run(["git", "-C", str(folder), "rev-parse", "--is-inside-work-tree"],
                               capture_output=True, text=True)
    except OSError:
        return
    if probe.returncode == 0 and probe.stdout.strip() == "true":
        sys.exit(f"Refusing to write private tables inside a git work tree: {folder}")


def run(recordings_dir, list_dirs, out_dir, pids_csv=None, dump=False, allow_git=False):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    if not allow_git:
        refuse_git_tree(out)
    lists = inventory_recordings.load_lists(list_dirs)
    lengths = {}
    if pids_csv:
        with open(pids_csv, newline="", encoding="utf-8") as handle:
            lengths = {(row["ecu"].upper(), row["did"].upper()): row["length_bytes"] for row in csv.DictReader(handle)}

    formulas, used = {}, collections.defaultdict(lambda: [0, set()])
    for name, sensors in lists.items():
        for definition in sensors.values():
            formulas.setdefault(definition["formula"], classify(definition["formula"]))
            used[definition["formula"]][0] += 1
            used[definition["formula"]][1].add(name)

    request_rows, totals, seen_in = [], collections.defaultdict(collections.Counter), collections.defaultdict(set)
    for path in sorted(pathlib.Path(recordings_dir).glob("*.csv")):
        recording = load(path, lists, formulas)
        for text, counts in recording.tally.items():
            totals[text].update(counts)
            seen_in[text].add(recording.name)
        for key in sorted(recording.requests):
            request = recording.requests[key]
            length = lengths.get((key[0], key[2]), "") if key[1] == "22" else ""
            request_rows.append(describe(recording, request, length))
        if dump:
            (out / "decoded").mkdir(exist_ok=True)
            lines = []
            for key, request in recording.requests.items():
                places = request.places()
                for time, answer in zip(request.times, request.answers()):
                    lines.append({"seconds": f"{time:.3f}", "target": key[0], "service": key[1], "id": key[2],
                                  "first_byte": LETTERS[places[0]] if places else "", "bytes": shown(answer)})
            lines.sort(key=lambda line: float(line["seconds"]))
            write_table(out / "decoded" / path.name, lines, ["seconds", "target", "service", "id", "first_byte", "bytes"])

    formula_rows = []
    for text in sorted(formulas, key=lambda text: -used[text][0]):
        formula = formulas[text]
        formula_rows.append({
            "formula": text, "sensors": used[text][0], "lists": len(used[text][1]), "class": class_of(formula),
            "first_byte": LETTERS[formula.first] if formula.invertible else "",
            "last_byte": LETTERS[formula.first + formula.width - 1] if formula.invertible else "",
            "bytes": formula.width or "", "signed": ("yes" if formula.signed else "no") if formula.invertible else "",
            "scale": f"{formula.scale:.10g}" if formula.invertible else "",
            "offset": f"{formula.offset:.10g}" if formula.invertible else "",
            "inverse": inverse_text(formula), "reason": formula.reason,
            "readings": totals[text]["readings"], "not_exact": totals[text]["not_exact"],
            "out_of_range": totals[text]["out_of_range"], "recordings": len(seen_in[text]),
        })
    write_table(out / "formulas.csv", formula_rows, FORMULA_FIELDS)
    write_table(out / "requests.csv", request_rows, REQUEST_FIELDS)
    return formula_rows, request_rows


def self_test():
    """Run on made-up formulas, a made-up list and a made-up recording; every value is fictitious."""
    plain = classify("A*256+B")
    assert plain.invertible and (plain.first, plain.width, plain.signed, plain.scale, plain.offset) == (0, 2, False, 1, 0)
    assert class_of(plain) == "unsigned integer"
    late = classify("(C*256+D)/64")
    assert late.invertible and (late.first, late.width) == (2, 2) and late.scale == 1 / 64
    assert class_of(late) == "unsigned integer scaled"
    shifted = classify("(A*256+B)/16-40")
    assert shifted.invertible and shifted.offset == -40 and class_of(shifted) == "unsigned integer scaled shifted"
    minus = classify("0-(SIGNED(A)*16777216+B*65536+C*256+D)/1000")
    assert minus.invertible and minus.signed and minus.width == 4 and abs(minus.scale + 0.001) < 1e-12
    assert to_bytes(minus, 0.5) == (bytes([255, 255, 254, 12]), True, True)
    assert to_bytes(shifted, 10.0) == (bytes([3, 32]), True, True)
    assert to_bytes(shifted, 10.01)[1] is False, "a value the formula cannot produce must not pass for exact"
    assert to_bytes(classify("A"), 300.0)[2] is False
    for text, reason in (("A*B", "not the scaled integer"), ("A&4", "not understood"), ("A*256+C", "not consecutive"),
                         ("A*256+SIGNED(B)", "SIGNED on another"), ("40", "reads no byte"), ("A*65536+B", "not the scaled")):
        refused = classify(text)
        assert not refused.invertible and reason in refused.reason, (text, refused.reason)
    assert inverse_text(shifted) == "round((value + 40) / 0.0625)"
    assert spans([0, 1, 2, 3, 8, 9]) == "A-D, I-J" and shown((1, None, 255)) == "01..FF"
    assert spans([24, 25, 26, 27]) == "Y-#28"

    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "lists").mkdir()
        (tmp / "rec").mkdir()
        sensors = [
            {"NM": "T one [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "A*256+B", "SkipCycles": 0},
            {"NM": "T one tail [1111]", "HDR": "DADAF1", "CMD": "221111", "FR": "(C)/2", "SkipCycles": 0},
            {"NM": "T two [2222]", "HDR": "DADBF1", "CMD": "222222", "FR": "(A*256+B)/16-40", "SkipCycles": 0},
            {"NM": "T bit [3333]", "HDR": "DADAF1", "CMD": "223333", "FR": "A&1", "SkipCycles": 0},
        ]
        (tmp / "lists" / "test.csp").write_text(json.dumps(sensors), encoding="utf-8")
        lines = ['"SECONDS";"PID";"VALUE";"UNITS";"LATITUDE";"LONGTITUDE";']
        for index in range(6):
            now = 1000 + 2 * index
            lines.append(f'"{now}.5";"T one [1111]";"{768 + index % 2}";"";"1.5";"2.5";')
            lines.append(f'"{now}.51";"T one [1111]";"{768 + index % 2}";"";"1.5";"2.5";')      # echo, dropped
            lines.append(f'"{now}.5";"T one tail [1111]";"{4 + index // 3 / 2}";"";"1.5";"2.5";')
            lines.append(f'"{now}.7";"T two [2222]";"10.0";"";"1.5";"2.5";')
            lines.append(f'"{now}.9";"T bit [3333]";"1";"";"1.5";"2.5";')
            lines.append(f'"{now}.9";"Vehicle speed";"0";"km/h";"1.5";"2.5";')
        lines.append('"9000.0";"Altitude (GPS)";"1";"m";"1.5";"2.5";')
        lines.append('"9000.0";"Speed (GPS)";"3";"km/h";"1.5";"2.5";')
        (tmp / "rec" / "sample.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
        formula_rows, request_rows = run(tmp / "rec", [tmp / "lists"], tmp / "out", dump=True)
        by_formula = {row["formula"]: row for row in formula_rows}
        assert by_formula["A&1"]["class"] == "not invertible" and by_formula["A&1"]["readings"] == 6
        assert by_formula["A*256+B"]["readings"] == 6 and by_formula["A*256+B"]["not_exact"] == 0
        one = next(row for row in request_rows if row["id"] == "1111")
        assert one["sensors"] == 2 and one["bytes_known"] == "A-C" and one["readings"] == 6, one
        assert one["echoes_dropped"] == 6 and one["median_period_s"] == "2.00", one
        assert one["distinct_answers"] == 4 and one["bytes_changing"] == "B-C", one
        assert one["bits_changing"] == "B:01 C:01" and one["changes"] == 5, one
        two = next(row for row in request_rows if row["id"] == "2222")
        assert two["most_frequent"] == "0320" and two["bytes_changing"] == "" and two["target"] == "DB", two
        bit = next(row for row in request_rows if row["id"] == "3333")
        assert bit["not_decoded"] == 6 and bit["bytes_known"] == "", bit
        recording = load(tmp / "rec" / "sample.csv", inventory_recordings.load_lists([tmp / "lists"]))
        assert (recording.start, recording.end) == (1000.5, 1010.9), (recording.start, recording.end)
        assert recording.requests[("DA", "22", "1111")].integer(0, 2)[:2] == [(1000.5, 768), (1002.5, 769)]
        assert len(recording.other["Vehicle speed"]) == 6
        assert recording.other["Speed (GPS)"] == [(9000.0, 3.0)] and "Altitude (GPS)" not in recording.other
        dumped = (tmp / "out" / "decoded" / "sample.csv").read_text(encoding="utf-8")
        assert "1000.500,DA,22,1111,A,030008" in dumped and "2.5" not in dumped.replace("2.500", ""), "position leaked"
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", help="directories holding the .csp sensor lists")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--pids", help="data/pids-29bit.csv, for the length of each answer")
    parser.add_argument("--dump", action="store_true", help="also write every decoded reading")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.out):
        parser.error("--recordings, --lists and --out are required")
    formula_rows, request_rows = run(args.recordings, args.lists, args.out, args.pids, args.dump)
    refused = sum(1 for row in formula_rows if row["class"] == "not invertible")
    print(f"{len(formula_rows)} formulas ({refused} not invertible), {len(request_rows)} request series")


if __name__ == "__main__":
    main()
