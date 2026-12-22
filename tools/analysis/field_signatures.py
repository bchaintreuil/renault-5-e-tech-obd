#!/usr/bin/env python3
"""Give each field of a live recording a signature: its shape, and the reference reading it moves with.

The state scripts explain a field by the states of the car (a pedal, the selector, a door). On the road
most of the fields that move are not states: they count something, they time something, or they measure
a quantity that never holds still. This script describes every one of them without a hypothesis, so that
no field that moves is left without at least a description, and so that the ones worth a real check
(`pair_readings.py`) stand out. It identifies nothing by itself.

Fields. The bytes of a request that are known in a recording are cut into every single byte, every pair
of adjacent bytes, every group of four adjacent bytes, and the whole run when it has three bytes. A field
is read as an unsigned big-endian integer, and also as a signed one when its top bit is set in some
readings and clear in others.

Shape of a field in one recording (column `class`):

    constant   one value
    timer      it only goes up, or only down, at least `--steps` times, and stays on one straight line of
               time, within two counts or `--jitter` seconds of counting
    counter    it only goes up, or only down, at least `--steps` times, at an uneven pace
    state      at most `--states` distinct values
    measure    anything else

References. A table written by hand (`--references`, semicolon-separated) names the readings a field is
compared with:

    reference   name, one word
    series      the reading, written as in pair_readings.py: `<ECU>:<service>:<identifier>:<first
                byte>:<width>[:s]` or `sensor:<name>`, with `|rate` or `|trend` for its rate of change
    as          optional expression of x applied to each value of the series: `max(x,0)`, `abs(x)`, `x-100`
    times       optional factor: another series, or the name of a reference of a line above. Each value
                is multiplied by the nearest value of the factor, no further than `--product-window`
                seconds (a voltage by a current, a force by a speed)
    comment     free text

Two resemblances are measured, each by a correlation (r), the best straight line, and the number of
pairs behind it:

    level   each reading of the field against the nearest reading of the reference, no further than
            `--window` seconds: nothing is interpolated. Spearman's rank correlation (rho) is given
            next to r: it stays high when the field follows the reference along a curve.
    rate    the change of the field per second, between two of its readings at least `--rate-span`
            seconds apart, against the mean of the reference between them. This is what a counter or
            an integral does: a distance against a speed, an energy against a power, a level against
            a flow. An interval is used only when the reference is read all along it, with no hole
            longer than `--rate-gap` seconds.

`--where <series> <expression of x>` (may be repeated) keeps the readings taken while a state holds: a
reading of a field is kept when the reading of that series just before it and the one just after it both
satisfy the expression; an interval is kept when no reading of the series inside it fails. A recording
that does not read the series keeps nothing. Without such a filter, a field that holds a default value
while the car is not ready resembles nothing.

Tables written:

    field-signatures.csv     one line per recording and field: readings, distinct values, extremes,
                             changes up and down, how many of its bytes never change, class, counts per
                             second (counters and timers), then the best and the second-best reference
                             for each resemblance. A field that never changes is listed once per byte.
    field-resemblances.csv   one line per field, reference and resemblance, over all the recordings:
                             r in each recording, their median, the line fitted on all the pairs
                             together. Lines whose best |r| stays under `--report` are left out.
    field-references.csv     one line per recording and reference: readings, period, extremes

The tables hold values read on a car: the script refuses to write inside a git work tree. Standard
library only.

Usage:

    python3 tools/analysis/field_signatures.py --recordings <dir with .csv> --lists <dir with .csp> [<dir> ...] \
        --references <references.csv> --out <dir outside the repository> \
        [--only <part of a recording name> ...] [--targets DA ...] [--where <series> <expression>]

    python3 tools/analysis/field_signatures.py --self-test

Limits. A resemblance is not an identification: two quantities that both follow the speed of the car
resemble each other, and any two readings that only go up resemble each other in level, which is why a
counter is judged on its rate. With some twenty references and thousands of fields, a few correlations
near 0.6 appear by chance on forty pairs: a signature counts when it comes back in several recordings
with the same slope. A field read every half minute is paired with what the reference showed within
`--window` seconds of each of its readings, which says nothing of what happened in between. The classes
describe one recording: a counter that did not step is a constant, a state that took nine values is a
measure.
"""
import argparse
import bisect
import collections
import csv
import math
import pathlib
import statistics
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: recordings, refusal to write inside a git work tree)
import inventory_recordings  # noqa: E402  (sibling script: sensor lists)
import pair_readings  # noqa: E402  (sibling script: how a series is named, pairing, expressions)

REFERENCE_FIELDS = ["reference", "series", "times", "as", "comment"]
SIGNATURE_FIELDS = ["recording", "target", "service", "id", "first", "width", "signed", "readings", "distinct",
                    "low", "high", "changes", "ups", "downs", "constant_bytes", "class", "per_second",
                    "level_reference", "level_r", "level_rho", "level_slope", "level_intercept", "level_pairs",
                    "level_next", "level_next_r",
                    "rate_reference", "rate_r", "rate_slope", "rate_intercept", "rate_intervals",
                    "rate_next", "rate_next_r"]
RESEMBLANCE_FIELDS = ["target", "service", "id", "first", "width", "signed", "resemblance", "reference",
                      "recordings", "r_by_recording", "r_median", "slope_by_recording",
                      "pooled_r", "pooled_slope", "pooled_intercept", "pooled_pairs"]
SEEN_FIELDS = ["recording", "reference", "readings", "period_s", "low", "high", "distinct"]


class Reference:
    def __init__(self, row, known):
        text = {field: (row.get(field) or "").strip() for field in REFERENCE_FIELDS}
        self.name = text["reference"]
        if not self.name or " " in self.name:
            raise ValueError(f"a reference needs a name of one word, got `{self.name}`")
        self.spec = pair_readings.Spec(text["series"])
        self.shaped = pair_readings.Expression(text["as"], "x") if text["as"] else None
        self.times = None
        if text["times"]:
            self.times = known[text["times"]] if text["times"] in known else Reference(
                {"reference": self.name + "*", "series": text["times"]}, known)

    def series(self, recording, options):
        """[(time, value)] in time order; empty when the recording does not read it."""
        readings = self.spec.series(recording, options.rate_gap)
        if self.shaped is not None:
            readings = [(time, self.shaped(value)) for time, value in readings]
        if self.times is not None:
            factor = self.times.series(recording, options)
            readings = [(time, value * other) for time, value, _, other
                        in pair_readings.nearest_pairs(readings, factor, options.product_window)]
        return sorted(readings)


def read_references(path):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    for index, row in enumerate(rows):
        if None in row:
            raise ValueError(f"{path}, line {index + 2}: more fields than the header (a semicolon in the comment?)")
    unknown = set(rows[0]) - set(REFERENCE_FIELDS) if rows else set()
    if unknown:
        raise ValueError(f"unknown columns in {path}: {', '.join(sorted(unknown))}")
    references, known = [], {}
    for row in rows:
        name = (row.get("reference") or "").strip()
        if not name or name.startswith("#"):
            continue
        if name in known:
            raise ValueError(f"reference name used twice: {name}")
        known[name] = Reference(row, known)
        references.append(known[name])
    return references


class Filter:
    """`--where`: the readings taken while a series satisfies an expression."""

    def __init__(self, conditions, recording, options):
        self.states = []
        for spec, expression in conditions:
            series = spec.series(recording, options.rate_gap)
            self.states.append(([time for time, _ in series], [bool(expression(value)) for _, value in series]))

    def keeps(self, instant):
        for times, holds in self.states:
            place = bisect.bisect_right(times, instant)
            if not times or not all(holds[index] for index in (place - 1, place) if 0 <= index < len(times)):
                return False
        return True

    def keeps_span(self, start, end):
        for times, holds in self.states:
            low, high = bisect.bisect_right(times, start), bisect.bisect_left(times, end)
            if not times or not all(holds[index] for index in range(max(0, low - 1), min(len(times), high + 1))):
                return False
        return True


def fields_of(request):
    """[(first byte, width)] for every byte, pair, run of three and group of four of the known bytes."""
    places = request.places()
    runs, start = [], None
    for index, place in enumerate(places):
        if start is None or place != places[index - 1] + 1:
            start = place
            runs.append([start, 0])
        runs[-1][1] += 1
    found = []
    for first, length in runs:
        found += [(first + offset, 1) for offset in range(length)]
        found += [(first + offset, 2) for offset in range(length - 1)]
        found += [(first, 3)] if length == 3 else []
        found += [(first + offset, 4) for offset in range(length - 3)]
    return found


def line_of_time(series):
    """Least squares value = slope * time + intercept: (slope, largest distance to the line)."""
    found = pair_readings.fit([time for time, _ in series], [value for _, value in series])
    if found is None:
        return None, None
    slope, intercept = found[0], found[1]
    return slope, max(abs(value - slope * time - intercept) for time, value in series)


def shape(series, options):
    """Counts and class of one field in one recording."""
    values = [value for _, value in series]
    steps = [after - before for before, after in zip(values, values[1:]) if after != before]
    ups, downs = sum(1 for step in steps if step > 0), sum(1 for step in steps if step < 0)
    distinct = len(set(values))
    described = {"readings": len(values), "distinct": distinct, "low": min(values), "high": max(values),
                 "changes": len(steps), "ups": ups, "downs": downs, "per_second": ""}
    if distinct == 1:
        described["class"] = "constant"
    elif len(steps) >= options.steps and (ups == 0 or downs == 0):
        slope, worst = line_of_time(series)
        steady = slope is not None and worst <= max(2.0, options.jitter * abs(slope))
        described["class"] = "timer" if steady else "counter"
        described["per_second"] = number(slope)
    else:
        described["class"] = "state" if distinct <= options.states else "measure"
    return described


def ranks(values):
    """Ranks from 1, ties sharing their mean rank."""
    order = sorted(range(len(values)), key=values.__getitem__)
    found, index = [0.0] * len(values), 0
    while index < len(order):
        last = index
        while last + 1 < len(order) and values[order[last + 1]] == values[order[index]]:
            last += 1
        for place in order[index:last + 1]:
            found[place] = (index + last) / 2 + 1
        index = last + 1
    return found


class Sums:
    """Running sums of pairs, enough for a correlation and a straight line."""

    def __init__(self):
        self.count = self.x = self.y = self.xx = self.yy = self.xy = 0.0

    def add(self, xs, ys):
        self.count += len(xs)
        self.x += sum(xs)
        self.y += sum(ys)
        self.xx += sum(x * x for x in xs)
        self.yy += sum(y * y for y in ys)
        self.xy += sum(x * y for x, y in zip(xs, ys))

    def line(self):
        """(r, slope, intercept) of y against x, or None when either side does not move."""
        if self.count < 3:
            return None
        sxx = self.xx - self.x * self.x / self.count
        syy = self.yy - self.y * self.y / self.count
        sxy = self.xy - self.x * self.y / self.count
        if sxx <= 1e-9 * max(1.0, self.xx) or syy <= 1e-9 * max(1.0, self.yy):
            return None
        slope = sxy / sxx
        return max(-1.0, min(1.0, sxy / math.sqrt(sxx * syy))), slope, (self.y - slope * self.x) / self.count


def level_pairs(field, reference, options):
    """(xs, ys): the reference and the field at the nearest instants, or None when too few."""
    pairs = pair_readings.nearest_pairs(reference, field, options.window)
    xs, ys = [pair[1] for pair in pairs], [pair[3] for pair in pairs]
    if len(pairs) < options.pairs or len(set(xs)) < options.distinct or len(set(ys)) < 2:
        return None
    return xs, ys


def spaced(field, options, keeps_span):
    """Intervals between readings of the field at least `--rate-span` apart: [(start, end, change per second)]."""
    found, index = [], 0
    while index < len(field) - 1:
        last = index + 1
        while last < len(field) - 1 and field[last][0] - field[index][0] < options.rate_span:
            last += 1
        start, end = field[index][0], field[last][0]
        if options.rate_span <= end - start <= options.interval and keeps_span(start, end):
            found.append((start, end, (field[last][1] - field[index][1]) / (end - start)))
        index = last
    return found


def rate_pairs(intervals, reference, times, options):
    """(xs, ys): the mean of the reference over each interval and the change of the field per second."""
    xs, ys = [], []
    for start, end, change in intervals:
        inside = reference[bisect.bisect_left(times, start):bisect.bisect_right(times, end)]
        if len(inside) < 2:
            continue
        holes = [inside[0][0] - start, end - inside[-1][0]] + [after[0] - before[0] for before, after in zip(inside, inside[1:])]
        span = inside[-1][0] - inside[0][0]
        if max(holes) > options.rate_gap or span <= 0:
            continue
        area = sum((after[0] - before[0]) * (before[1] + after[1]) / 2 for before, after in zip(inside, inside[1:]))
        xs.append(area / span)
        ys.append(change)
    if len(xs) < options.intervals or len(set(xs)) < options.distinct or len(set(ys)) < 2:
        return None
    return xs, ys


def number(value, digits=4):
    if value is None or value == "":
        return ""
    if isinstance(value, int) or float(value).is_integer() and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.{digits}g}"


def best_two(found):
    """The two references with the largest |r| among {name: (r, ...)}."""
    ordered = sorted(found.items(), key=lambda item: -abs(item[1][0]))
    return (ordered + [("", None), ("", None)])[:2]


def describe(recording, name, references, conditions, options, pooled):
    """Lines of field-signatures.csv and of field-references.csv for one recording; fills `pooled`."""
    keep = Filter(conditions, recording, options)
    seen, lines, available = [], [], []
    for reference in references:
        series = reference.series(recording, options)
        if series:
            values = [value for _, value in series]
            seen.append({"recording": name, "reference": reference.name, "readings": len(series),
                         "period_s": number(pair_readings.period(series), 3), "low": number(min(values)),
                         "high": number(max(values)), "distinct": len(set(values))})
            available.append((reference.name, series, [time for time, _ in series]))
    for key in sorted(recording.requests):
        target, service, did = key
        if options.targets and target not in options.targets:
            continue
        request = recording.requests[key]
        moving = {}
        for place in request.places():
            series = [reading for reading in request.integer(place, 1) if keep.keeps(reading[0])]
            if series:
                moving[place] = len({value for _, value in series}) > 1
        for first, width in fields_of(request):
            unsigned = [reading for reading in request.integer(first, width) if keep.keeps(reading[0])]
            if not unsigned or not all(first + offset in moving for offset in range(width)):
                continue
            still = sum(1 for offset in range(width) if not moving[first + offset])
            if still == width and width > 1:
                continue                            # a field that never changes is listed once per byte
            tops = {value >> (8 * width - 1) for _, value in unsigned}
            variants = [(False, unsigned)]
            if tops == {0, 1}:
                half = 1 << (8 * width - 1)
                variants.append((True, [(time, value - 2 * half if value >= half else value) for time, value in unsigned]))
            for signed, series in variants:
                line = {"recording": name, "target": target, "service": service, "id": did, "first": first,
                        "width": width, "signed": int(signed), "constant_bytes": still}
                line.update(shape(series, options))
                line["low"], line["high"] = number(line["low"]), number(line["high"])
                if line["class"] != "constant":
                    field = (target, service, did, first, width, int(signed))
                    intervals = spaced(series, options, keep.keeps_span)
                    for kind in ("level", "rate"):
                        found = {}
                        for reference, other, times in available:
                            pairs = level_pairs(series, other, options) if kind == "level" \
                                else rate_pairs(intervals, other, times, options)
                            if pairs is None:
                                continue
                            sums = Sums()
                            sums.add(*pairs)
                            fitted = sums.line()
                            if fitted is None:
                                continue
                            rho = ""
                            if kind == "level":
                                rank_sums = Sums()
                                rank_sums.add(ranks(pairs[0]), ranks(pairs[1]))
                                rank_line = rank_sums.line()
                                rho = rank_line[0] if rank_line else ""
                            found[reference] = fitted + (len(pairs[0]), rho)
                            entry = pooled[field + (kind, reference)]
                            entry["sums"].add(*pairs)
                            entry["by"][name] = fitted
                        (first_name, first_fit), (next_name, next_fit) = best_two(found)
                        if first_fit:
                            line[f"{kind}_reference"] = first_name
                            line[f"{kind}_r"], line[f"{kind}_slope"] = number(first_fit[0], 3), number(first_fit[1])
                            line[f"{kind}_intercept"] = number(first_fit[2])
                            line["level_pairs" if kind == "level" else "rate_intervals"] = first_fit[3]
                            if kind == "level":
                                line["level_rho"] = number(first_fit[4], 3)
                        if next_fit:
                            line[f"{kind}_next"], line[f"{kind}_next_r"] = next_name, number(next_fit[0], 3)
                lines.append(line)
    return lines, seen


def resemblances(pooled, options):
    """Lines of field-resemblances.csv from the sums kept per field, resemblance and reference."""
    lines = []
    for key in sorted(pooled):
        target, service, did, first, width, signed, kind, reference = key
        by = pooled[key]["by"]
        if max(abs(fitted[0]) for fitted in by.values()) < options.report:
            continue
        together = pooled[key]["sums"].line()
        lines.append({
            "target": target, "service": service, "id": did, "first": first, "width": width, "signed": signed,
            "resemblance": kind, "reference": reference, "recordings": len(by),
            "r_by_recording": " ".join(f"{name}={number(fitted[0], 3)}" for name, fitted in sorted(by.items())),
            "r_median": number(statistics.median(fitted[0] for fitted in by.values()), 3),
            "slope_by_recording": " ".join(f"{name}={number(fitted[1])}" for name, fitted in sorted(by.items())),
            "pooled_r": number(together[0], 3) if together else "",
            "pooled_slope": number(together[1]) if together else "",
            "pooled_intercept": number(together[2]) if together else "",
            "pooled_pairs": int(pooled[key]["sums"].count)})
    return lines


def run(recordings, references, conditions, out_dir, options):
    """`recordings` is [(name, decode_recording.Recording)]; returns the lines of the three tables."""
    out_dir = pathlib.Path(out_dir)
    pooled = collections.defaultdict(lambda: {"sums": Sums(), "by": {}})
    signatures, seen = [], []
    for name, recording in recordings:
        lines, found = describe(recording, name, references, conditions, options, pooled)
        signatures += lines
        seen += found
    alike = resemblances(pooled, options)
    pair_readings.write_table(out_dir / "field-signatures.csv", signatures, SIGNATURE_FIELDS)
    pair_readings.write_table(out_dir / "field-resemblances.csv", alike, RESEMBLANCE_FIELDS)
    pair_readings.write_table(out_dir / "field-references.csv", seen, SEEN_FIELDS)
    return signatures, alike, seen


def defaults(**changed):
    values = {"targets": [], "window": 1.5, "pairs": 20, "distinct": 5, "steps": 3, "states": 8, "jitter": 1.0,
              "rate_span": 20.0, "interval": 120.0, "rate_gap": 6.0, "intervals": 12, "product_window": 1.0,
              "report": 0.5}
    values.update(changed)
    return argparse.Namespace(**values)


def self_test():
    """Run on made-up series; every value is fictitious."""
    assert ranks([30, 10, 30, 20]) == [3.5, 1.0, 3.5, 2.0]
    request = decode_recording.Request(("E1", "22", "1000"))
    request.times, request.known = [0.0], [{0: 1, 1: 2, 2: 3, 5: 4, 6: 5, 7: 6, 8: 7}]
    assert fields_of(request) == [(0, 1), (1, 1), (2, 1), (0, 2), (1, 2), (0, 3),
                                  (5, 1), (6, 1), (7, 1), (8, 1), (5, 2), (6, 2), (7, 2), (5, 4)]
    sums = Sums()
    sums.add([1, 2, 3, 4], [12, 14, 16, 18])
    assert [round(value, 6) for value in sums.line()] == [1.0, 2.0, 10.0]

    def speed(time):                      # made-up profile: up and down between 0 and 9000 every 73 s
        phase = (time % 146) / 73
        return 9000 * (phase if phase <= 1 else 2 - phase)

    def pedal(time):                      # made-up second profile, unrelated to the first
        return 60 + 30 * math.sin(time / 23) + 20 * math.sin(time / 7)

    def ready(time):                      # made-up state: not ready during the first 200 s
        return 3 if time >= 200 else 1

    def noise(index):                     # made-up scatter, the same at each run
        return (index * 7919 + 13) % 251

    def recording(name, length, scale):
        made = decode_recording.Recording(name)

        def add(target, did, width, values, signed=False):
            request = decode_recording.Request((target, "22", did))
            for time, value in values:
                request.times.append(time)
                request.known.append(dict(enumerate(int(value).to_bytes(width, "big", signed=signed))))
            made.requests[request.key] = request
        ticks = [0.4 + 2.0 * index for index in range(int(length / 2.0))]
        slow = ticks[5::10]
        distance, travelled = 0.0, {}
        for time in ticks:
            distance += speed(time) * 2.0 / 3600
            travelled[time] = distance
        add("E1", "1001", 2, [(time, speed(time)) for time in ticks])                               # reference
        add("E1", "1002", 1, [(time + 0.1, pedal(time + 0.1)) for time in ticks])                   # reference
        add("E1", "1003", 1, [(time + 0.2, ready(time + 0.2)) for time in ticks])                   # state
        add("E2", "2001", 2, [(time + 0.5, 700 + scale * speed(time + 0.5) if ready(time) == 3 else 65000)
                              for time in slow])                                                  # measure, default value
        add("E2", "2002", 4, [(time + 0.6, 50000 + travelled[time]) for time in slow])              # counter of distance
        add("E2", "2003", 4, [(time + 0.7, 80000 + math.floor(10 * time)) for time in slow])        # timer
        add("E2", "2004", 2, [(time + 0.8, (speed(time + 2.8) - speed(time - 1.2)) / 40) for time in ticks],
            signed=True)                                                                           # signed, crosses zero
        add("E2", "2005", 1, [(time + 0.9, noise(index)) for index, time in enumerate(ticks)])      # scatter
        add("E2", "2006", 2, [(time + 1.0, 4660) for time in slow])                                 # constant
        add("E2", "2007", 1, [(time + 1.1, 2 * (int(time // 90) % 3)) for time in ticks])           # state
        return made

    with tempfile.TemporaryDirectory() as folder:
        table = pathlib.Path(folder) / "references.csv"
        table.write_text("reference;series;times;as;comment\n"
                         "speed;E1:22:1001:0:2;;;made up\n"
                         "pedal;E1:22:1002:0:1;;;made up\n"
                         "speed_change;E1:22:1001:0:2|trend;;;made up\n"
                         "speed_by_pedal;E1:22:1001:0:2;pedal;x/100;made up\n"
                         "pedal_squared;E1:22:1002:0:1;E1:22:1002:0:1;;made up\n", encoding="utf-8")
        references = read_references(table)
        assert [item.name for item in references] == ["speed", "pedal", "speed_change", "speed_by_pedal", "pedal_squared"]
        made = recording("probe.csv", 60, 0.5)
        squares = dict(references[4].series(made, defaults()))
        assert all(squares[time] == value * value for time, value in references[1].series(made, defaults()))
        assert references[3].series(made, defaults())[0][1] == speed(0.4) // 1 / 100 * int(pedal(0.5))
        recordings = [("first.csv", recording("first.csv", 900, 0.5)), ("second.csv", recording("second.csv", 700, 0.5))]
        conditions = [(pair_readings.Spec("E1:22:1003:0:1"), pair_readings.Expression("x==3", "x"))]
        signatures, alike, seen = run(recordings, references, conditions, pathlib.Path(folder) / "out", defaults())
        assert (pathlib.Path(folder) / "out" / "field-signatures.csv").exists()
        assert len(seen) == 10 and len({line["reference"] for line in seen}) == 5

        def one(did, first, width, signed=0, name="first.csv"):
            found = [line for line in signatures if (line["recording"], line["id"], line["first"], line["width"],
                                                     line["signed"]) == (name, did, first, width, signed)]
            assert len(found) == 1, (did, first, width, signed, len(found))
            return found[0]
        measure = one("2001", 0, 2)
        assert measure["class"] == "measure" and measure["level_reference"] == "speed", measure
        assert float(measure["level_r"]) > 0.99 and abs(float(measure["level_slope"]) - 0.5) < 0.01, measure
        assert int(measure["high"]) < 65000, measure                 # the default value of the first 200 s is filtered out
        counter = one("2002", 0, 4)
        assert counter["class"] == "counter" and counter["rate_reference"] == "speed", counter
        assert float(counter["rate_r"]) > 0.98 and abs(float(counter["rate_slope"]) * 3600 - 1) < 0.05, counter
        timer = one("2003", 0, 4)
        assert timer["class"] == "timer" and abs(float(timer["per_second"]) - 10) < 0.01, timer
        assert one("2003", 3, 1)["class"] == "measure"               # the low byte of a timer wraps
        swing = one("2004", 0, 2, signed=1)
        assert swing["level_reference"] == "speed_change" and float(swing["level_r"]) > 0.9, swing
        assert abs(float(one("2004", 0, 2)["level_r"])) < abs(float(swing["level_r"])), "the unsigned reading jumps"
        scatter = one("2005", 0, 1)
        assert scatter["class"] == "measure" and abs(float(scatter["level_r"])) < 0.4, scatter
        assert one("2006", 0, 1)["class"] == "constant" and one("2006", 1, 1)["class"] == "constant"
        assert not [line for line in signatures if line["id"] == "2006" and line["width"] == 2]
        assert one("2007", 0, 1)["class"] == "state"
        both = [line for line in alike if (line["id"], line["first"], line["width"], line["resemblance"],
                                           line["reference"]) == ("2001", 0, 2, "level", "speed")]
        assert len(both) == 1 and both[0]["recordings"] == 2 and float(both[0]["pooled_r"]) > 0.99, both
        assert abs(float(both[0]["pooled_intercept"]) - 700) < 20, both
        assert not [line for line in alike if line["id"] == "2005" and line["width"] == 1 and line["resemblance"] == "level"
                    and abs(float(line["r_median"])) > 0.5]
        # without the filter the default value hides the measure
        loose, _, _ = run(recordings[:1], references, [], pathlib.Path(folder) / "loose", defaults())
        hidden = [line for line in loose if (line["id"], line["first"], line["width"]) == ("2001", 0, 2)][0]
        assert int(hidden["high"]) == 65000 and abs(float(hidden["level_r"] or 0)) < 0.9, hidden
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", default=[], help="directories holding the .csp sensor lists")
    parser.add_argument("--references", help="table of the references, written by hand")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--only", nargs="*", default=[], help="keep the recordings whose name holds one of these")
    parser.add_argument("--targets", nargs="*", default=[], help="keep the requests sent to these ECUs")
    parser.add_argument("--where", nargs=2, action="append", default=[], metavar=("SERIES", "EXPRESSION"),
                        help="keep the readings taken while this series satisfies this expression of x")
    parser.add_argument("--window", type=float, default=1.5, help="largest time between the two readings of a level pair")
    parser.add_argument("--pairs", type=int, default=20, help="level pairs needed for a correlation")
    parser.add_argument("--distinct", type=int, default=5, help="distinct values of the reference needed among the pairs")
    parser.add_argument("--steps", type=int, default=3, help="changes needed before a field is a counter or a timer")
    parser.add_argument("--states", type=int, default=8, help="most distinct values of a state")
    parser.add_argument("--jitter", type=float, default=1.0, help="seconds of counting a timer may be off its line")
    parser.add_argument("--rate-span", type=float, default=20.0, help="shortest interval over which a rate is taken")
    parser.add_argument("--interval", type=float, default=120.0, help="longest interval over which a rate is taken")
    parser.add_argument("--rate-gap", type=float, default=6.0, help="longest hole of the reference inside an interval")
    parser.add_argument("--intervals", type=int, default=12, help="intervals needed for a rate correlation")
    parser.add_argument("--product-window", type=float, default=1.0, help="largest time between the two readings of a product")
    parser.add_argument("--report", type=float, default=0.5, help="smallest best |r| for a line of field-resemblances.csv")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.references and args.out):
        parser.error("--recordings, --lists, --references and --out are required")
    decode_recording.refuse_git_tree(args.out)
    references = read_references(args.references)
    conditions = [(pair_readings.Spec(series), pair_readings.Expression(expression, "x")) for series, expression in args.where]
    args.targets = [target.upper() for target in args.targets]
    lists = inventory_recordings.load_lists(args.lists)
    formulas = {}
    recordings = [(path.name, decode_recording.load(path, lists, formulas))
                  for path in sorted(pathlib.Path(args.recordings).glob("*.csv"))
                  if not args.only or any(part in path.name for part in args.only)]
    signatures, alike, _ = run(recordings, references, conditions, args.out, args)
    classes = collections.Counter(line["class"] for line in signatures)
    print(f"{len(recordings)} recordings, {len(references)} references, {len(signatures)} field lines ("
          + ", ".join(f"{classes[name]} {name}" for name in ("constant", "state", "counter", "timer", "measure"))
          + f"), {len(alike)} resemblance lines")


if __name__ == "__main__":
    main()
