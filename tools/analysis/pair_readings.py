#!/usr/bin/env python3
"""Compare two live readings of what should be one quantity: agreement, scale, offset and delay.

Car Scanner reads the sensors of a list one after the other. Two requests are never read at the same
instant: about 0.2 s apart on one ECU, up to a second between two ECUs, and much more when one of the
two is read once per long cycle. Interpolating one reading at the instant of the other invents values.
The script therefore pairs each reading of the sparser series with the nearest reading of the other
one, and keeps the pair when the two instants are closer than a window.

Each comparison is one line of a table written by hand (`--checks`, semicolon-separated):

    check       name of the check, one word
    kind        balance    the reference is produced independently of the checked reading (the ECU that
                           owns the quantity, another sensor)
                behaviour  the reference is a state or an action
                note       only described, never handed to the grading
    reference   the series taken as the truth, see "Series" below
    checked     the series under test
    expect      what the checked value should be, as an expression of x, the reference value:
                `x`, `0.01*x`, `floor(floor(0.01*x)*2.55)`, `3-x`. Empty: nothing is expected, the pair
                is only described by its best straight line.
    read_as     optional expression of y, the checked value as logged, applied before comparing:
                `round(y*2.55)` turns a percentage logged by a profile sensor back into its byte
    where       optional condition on x for a pair to be kept: `x==0`, `x>500`
    criterion   agree (default): the share of pairs with |read_as(y) - expect(x)| <= tolerance must
                reach `--share`
                slope: for a quantity that follows the reference with noise (an acceleration against
                the rate of change of a speed); the least-squares slope of read_as(y) against expect(x)
                is taken with twice its standard error: passed when the whole interval lies within
                1 +/- tolerance, failed when it lies wholly outside, not conclusive in between. A
                reading in coarse steps cannot tell a slope over a short range: not conclusive either
                when what is expected spans fewer than `--steps` steps of the checked reading
                rises: for a quantity that only has to respond to the reference (a pressure against a
                pedal that is pressed or not); the same slope, against expect(x) or x itself: passed
                when the whole interval lies above the tolerance, failed when it lies wholly below.
                It shows a dependence, never a scale.
    tolerance   see criterion; in the unit of read_as(y) for agree
    need        range (default): what is expected must take at least `--distinct` values among the
                pairs, otherwise an agreement proves nothing about a scale
                changes: the reference must change at least `--changes` times over the pairs of the
                recordings, counted before the filters `where` and `steady` (states)
    window      largest time between the two readings of a pair, in seconds (default 1)
    steady      optional: a pair is kept only when the two readings of the reference around the checked
                reading differ by at most this much and are no further apart than the gap
    gap         optional: replaces `--gap` for this check, in seconds
    credit      whose DID receives the check in the tables by DID: checked (default), reference, both
    recordings  optional: parts of the file names of the recordings to use, separated by spaces
    comment     free text

Series: `<ECU>:<service>:<identifier>:<first byte>:<width>` is the unsigned big-endian integer of these
bytes of the answer (`DA:22:F40D:0:1`), `:s` appended for a signed integer; `sensor:<name>` is a sensor
that belongs to no list (base profile of the application), with the value as logged. `|rate` appended
to a series replaces it by its rate of change per second between two consecutive readings, dated halfway
between them; `|trend` by the rate of change between the reading before and the reading after each
reading, dated at that reading. Readings further apart than `--rate-gap` give no rate.

Several series make one with `<series> & <series> [& ...] [within <seconds>] => <expression>`, an
expression of a, b, c, d in the order written: `E1:22:1005:0:2:s & E1:22:1001:0:2 => 0.1*a*(b-32768)` is
a torque times a speed. The combination is dated at the readings of the first series; each other series
gives its nearest reading, no further than `within` seconds (default 1), and a reading of the first
series that finds none, or for which the expression cannot be computed, gives nothing. No value is
interpolated. A recording in which a combination gives no value counts as not reading it. A check
credits the first series only: the others are taken as known.

Expressions know numbers, x or y (a to d in a combination), + - * / // % **, comparisons, and, or, not, and the functions floor,
ceil, trunc, round (half away from zero is not used: round(v) is floor(v + 0.5)), abs, min, max. Anything
else is refused.

Verdict of a check on one data set (a recording, or `pooled`: the pairs of all its recordings together):

    inconclusive   fewer than `--pairs` pairs, the reference does not move enough (see need), or a slope
                   that is not determined well enough
    pass, fail     according to the criterion
    noted          nothing was expected, or the kind is note

Delay. When the reference is read often enough (median period under `--lag-period`), the script also
looks for the shift in time that brings the checked reading closest to the reference: for each shift of
a grid (`--lag-max`, by steps of 0.25 s) the reference is interpolated between its two readings around
the shifted instant, the expectation is applied to it, and the mean absolute difference is the score. `lag_s` is the
best shift, positive when the checked reading shows what the reference showed that much earlier;
`lag_low` and `lag_high` bound the shifts whose score is within 10 % of the best. A flat score (bounds
at the ends of the grid) means the delay is not measured. Not computed for states.

Tables written:

    pair-checks.csv                 one line per check and data set: pairs, range and changes of the
                                    reference, time between the readings of a pair, differences (median,
                                    90th percentile, worst), share within the tolerance, best straight
                                    line, delay, periods and smallest steps of both series, verdict
    pair-checks-<ecu>-by-did.csv    columns did, passed, failed, inconclusive, noted: the form
                                    `grade_dids.py` reads, one table per ECU
    pairs/<check>.csv               with `--dump`: every pair kept, for reading the lines by eye

The tables hold values read on a car: the script refuses to write inside a git work tree. Standard
library only.

Usage:

    python3 tools/analysis/pair_readings.py --recordings <dir with .csv> --lists <dir with .csp> [<dir> ...] \
        --checks <checks.csv> --out <dir outside the repository> [--dump]

    python3 tools/analysis/pair_readings.py --self-test

Limits: the instants are those at which the application logged the answers, not those at which the ECUs
sampled the quantities; a pair of readings 0.2 s apart still differs when the quantity moves fast, which
the tolerance has to allow for; a delay is measured on the movements present in the recordings, and it
includes the time between the two requests when they are always read in the same order.
"""
import argparse
import ast
import bisect
import collections
import csv
import math
import pathlib
import statistics
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode_recording  # noqa: E402  (sibling script: bytes of each reading)
import inventory_recordings  # noqa: E402  (sibling script: sensor lists)

CHECK_FIELDS = ["check", "kind", "reference", "checked", "expect", "read_as", "where", "criterion", "tolerance",
                "need", "window", "steady", "gap", "credit", "recordings", "comment"]
RESULT_FIELDS = ["check", "kind", "data", "reference", "checked", "dids", "pairs", "pairs_before_filters",
                 "expected_distinct", "reference_changes", "reference_min", "reference_max", "gap_median_s",
                 "difference_median", "difference_p90", "difference_worst", "share_within", "slope", "slope_error",
                 "intercept", "r",
                 "lag_s", "lag_low", "lag_high", "lag_score_zero", "lag_score_best", "lag_readings",
                 "reference_period_s", "checked_period_s", "reference_step", "checked_step", "verdict", "detail"]
BY_DID_FIELDS = ["did", "passed", "failed", "inconclusive", "noted", "balance_passed", "behaviour_passed"]
PAIR_FIELDS = ["recording", "reference_time", "reference", "checked_time", "checked", "read_as", "expected", "difference"]
KINDS = ("balance", "behaviour", "note")
POOLED = "pooled"
LAG_STEP = 0.25
FUNCTIONS = {"floor": math.floor, "ceil": math.ceil, "trunc": math.trunc, "abs": abs, "min": min, "max": max,
             "round": lambda value: math.floor(value + 0.5)}
BINARY = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b,
          ast.Div: lambda a, b: a / b, ast.FloorDiv: lambda a, b: a // b, ast.Mod: lambda a, b: a % b,
          ast.Pow: lambda a, b: a ** b}
COMPARE = {ast.Eq: lambda a, b: a == b, ast.NotEq: lambda a, b: a != b, ast.Lt: lambda a, b: a < b,
           ast.LtE: lambda a, b: a <= b, ast.Gt: lambda a, b: a > b, ast.GtE: lambda a, b: a >= b}


class Expression:
    """An arithmetic expression of one variable, or of a few, checked when built and evaluated without `eval`."""

    def __init__(self, text, variables):
        self.text = text.strip()
        self.variables = tuple(variables)       # one letter each: "x", or "abc" for three values
        self.tree = ast.parse(self.text, mode="eval").body
        self._check(self.tree)

    def _check(self, node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return
        if isinstance(node, ast.Name) and node.id in self.variables:
            return
        if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            return [self._check(node.left), self._check(node.right)] and None
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd, ast.Not)):
            return self._check(node.operand)
        if isinstance(node, ast.BoolOp):
            return [self._check(value) for value in node.values] and None
        if isinstance(node, ast.Compare) and all(type(op) in COMPARE for op in node.ops):
            return [self._check(value) for value in [node.left] + node.comparators] and None
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FUNCTIONS
                and not node.keywords):
            return [self._check(value) for value in node.args] and None
        raise ValueError(f"not allowed in the expression `{self.text}`: {ast.dump(node)[:60]}")

    def __call__(self, *values):
        return self._value(self.tree, dict(zip(self.variables, values)))

    def _value(self, node, value):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            return value[node.id]
        if isinstance(node, ast.BinOp):
            return BINARY[type(node.op)](self._value(node.left, value), self._value(node.right, value))
        if isinstance(node, ast.UnaryOp):
            operand = self._value(node.operand, value)
            return (not operand) if isinstance(node.op, ast.Not) else (-operand if isinstance(node.op, ast.USub) else operand)
        if isinstance(node, ast.BoolOp):
            values = [self._value(item, value) for item in node.values]
            return all(values) if isinstance(node.op, ast.And) else any(values)
        if isinstance(node, ast.Compare):
            left = self._value(node.left, value)
            for op, comparator in zip(node.ops, node.comparators):
                right = self._value(comparator, value)
                if not COMPARE[type(op)](left, right):
                    return False
                left = right
            return True
        return FUNCTIONS[node.func.id](*[self._value(item, value) for item in node.args])


class Spec:
    """One series of a check: bytes of a request, or a sensor of no list; optionally its rate of change.

    Or a combination: several such series and an expression of them, dated at the readings of the first.
    """

    def __init__(self, text):
        self.text = text.strip()
        self.parts, self.formula, self.within = (), None, 1.0
        if "=>" in self.text:
            self._combine()
            return
        body, _, transform = self.text.partition("|")
        self.transform = transform.strip()
        if self.transform not in ("", "rate", "trend"):
            raise ValueError(f"unknown transform in `{self.text}`")
        parts = body.strip().split(":")
        if parts[0].casefold() == "sensor":
            self.sensor, self.target, self.did = ":".join(parts[1:]).strip(), "", ""
            if not self.sensor:
                raise ValueError(f"no sensor name in `{self.text}`")
            return
        if len(parts) not in (5, 6) or (len(parts) == 6 and parts[5] != "s"):
            raise ValueError(f"a series is ECU:service:identifier:first:width[:s] or sensor:<name>, got `{self.text}`")
        self.sensor = ""
        self.target, self.service, self.did = parts[0].upper(), parts[1].upper(), parts[2].upper()
        self.first, self.width, self.signed = int(parts[3]), int(parts[4]), len(parts) == 6

    def _combine(self):
        left, _, formula = self.text.partition("=>")
        left, _, within = left.partition(" within ")
        try:
            self.within = float(within) if within.strip() else 1.0
        except ValueError:
            raise ValueError(f"`within` takes a number of seconds in `{self.text}`") from None
        self.parts = tuple(Spec(part) for part in left.split("&"))
        if not 2 <= len(self.parts) <= 4 or any(part.parts for part in self.parts) or self.within <= 0:
            raise ValueError(f"a combination is two to four plain series, `&` between them, got `{self.text}`")
        self.formula = Expression(formula, "abcd"[:len(self.parts)])
        first = self.parts[0]
        self.sensor, self.target, self.did, self.transform = first.sensor, first.target, first.did, ""

    def _combined(self, recording, rate_gap):
        first, *others = [part.series(recording, rate_gap) for part in self.parts]
        clocks = [[time for time, _ in other] for other in others]
        made = []
        for time, value in first:
            values = [value]
            for other, times in zip(others, clocks):
                place = bisect.bisect_left(times, time)
                near = [index for index in (place - 1, place) if 0 <= index < len(other)]
                best = min(near, key=lambda index: abs(times[index] - time), default=None)
                if best is None or abs(times[best] - time) > self.within:
                    break
                values.append(other[best][1])
            else:
                try:
                    made.append((time, self.formula(*values)))
                except (ArithmeticError, ValueError):
                    continue
        return made

    def series(self, recording, rate_gap):
        """[(time, value)] in time order; empty when the recording does not read it."""
        if self.parts:
            return self._combined(recording, rate_gap)
        if self.sensor:
            wanted = self.sensor.casefold()
            readings = next((rows for name, rows in recording.other.items() if name.casefold() == wanted), [])
        else:
            request = recording.requests.get((self.target, self.service, self.did))
            readings = request.integer(self.first, self.width, self.signed) if request is not None else []
        readings = sorted(readings)
        if self.transform == "rate":
            return [((t0 + t1) / 2, (v1 - v0) / (t1 - t0)) for (t0, v0), (t1, v1) in zip(readings, readings[1:])
                    if 0 < t1 - t0 <= rate_gap]
        if self.transform == "trend":
            return [(t1, (v2 - v0) / (t2 - t0)) for (t0, v0), (t1, _), (t2, v2) in zip(readings, readings[1:], readings[2:])
                    if 0 < t1 - t0 <= rate_gap and 0 < t2 - t1 <= rate_gap]
        return readings


class Check:
    def __init__(self, row):
        text = {field: (row.get(field) or "").strip() for field in CHECK_FIELDS}
        self.name, self.kind = text["check"], text["kind"] or "note"
        if not self.name or " " in self.name:
            raise ValueError(f"a check needs a name of one word, got `{self.name}`")
        if self.kind not in KINDS:
            raise ValueError(f"{self.name}: kind is one of {', '.join(KINDS)}")
        self.reference, self.checked = Spec(text["reference"]), Spec(text["checked"])
        self.expect = Expression(text["expect"], "x") if text["expect"] else None
        self.read_as = Expression(text["read_as"], "y") if text["read_as"] else None
        self.where = Expression(text["where"], "x") if text["where"] else None
        self.criterion = text["criterion"] or "agree"
        if self.criterion not in ("agree", "slope", "rises"):
            raise ValueError(f"{self.name}: criterion is agree, slope or rises")
        self.tolerance = float(text["tolerance"]) if text["tolerance"] else 0.0
        self.need = text["need"] or "range"
        if self.need not in ("range", "changes"):
            raise ValueError(f"{self.name}: need is range or changes")
        self.window = float(text["window"]) if text["window"] else 1.0
        self.steady = float(text["steady"]) if text["steady"] else None
        self.gap = float(text["gap"]) if text["gap"] else None
        self.credit = text["credit"] or "checked"
        if self.credit not in ("checked", "reference", "both"):
            raise ValueError(f"{self.name}: credit is checked, reference or both")
        self.recordings = text["recordings"].split()

    def credited(self):
        specs = {"checked": [self.checked], "reference": [self.reference], "both": [self.reference, self.checked]}[self.credit]
        return [(spec.target, spec.did) for spec in specs if not spec.sensor]

    def wants(self, name):
        return not self.recordings or any(part in name for part in self.recordings)


def read_checks(path):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    for index, row in enumerate(rows):
        if None in row:
            raise ValueError(f"{path}, line {index + 2}: more fields than the header (a semicolon in the comment?)")
    unknown = set(rows[0]) - set(CHECK_FIELDS) if rows else set()
    if unknown:
        raise ValueError(f"unknown columns in {path}: {', '.join(sorted(unknown))}")
    checks = [Check(row) for row in rows if (row.get("check") or "").strip() and not row["check"].startswith("#")]
    names = collections.Counter(check.name for check in checks)
    twice = [name for name, count in names.items() if count > 1]
    if twice:
        raise ValueError(f"check names used twice: {', '.join(twice)}")
    return checks


def nearest_pairs(reference, checked, window):
    """[(reference time, x, checked time, y)]: each reading of the sparser series with the nearest of the other."""
    if not reference or not checked:
        return []
    swap = len(reference) > len(checked)
    sparse, dense = (checked, reference) if swap else (reference, checked)
    times = [time for time, _ in dense]
    pairs = []
    for time, value in sparse:
        place = bisect.bisect_left(times, time)
        best = min((index for index in (place - 1, place) if 0 <= index < len(dense)),
                   key=lambda index: abs(times[index] - time))
        if abs(times[best] - time) <= window:
            other_time, other = dense[best]
            pairs.append((other_time, other, time, value) if swap else (time, value, other_time, other))
    return pairs


def around(series, times, instant):
    """The readings of a series just before and just after an instant, or None at either end."""
    place = bisect.bisect_right(times, instant)
    return (series[place - 1] if place else None), (series[place] if place < len(series) else None)


def fit(xs, ys):
    """Least squares y = slope x + intercept: (slope, intercept, r, standard error of the slope), or None."""
    count = len(xs)
    if count < 3:
        return None
    mean_x, mean_y = sum(xs) / count, sum(ys) / count
    sxx = sum((x - mean_x) ** 2 for x in xs)
    syy = sum((y - mean_y) ** 2 for y in ys)
    sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    if sxx == 0:
        return None
    slope = sxy / sxx
    left = max(0.0, syy - slope * sxy)          # sum of the squared residuals
    return slope, mean_y - slope * mean_x, (sxy / math.sqrt(sxx * syy) if syy else 0.0), math.sqrt(left / (count - 2) / sxx)


def percentile(values, share):
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(share * len(ordered)))] if ordered else None


def period(series):
    gaps = [b[0] - a[0] for a, b in zip(series, series[1:]) if b[0] > a[0]]
    return statistics.median(gaps) if gaps else None


def smallest_step(series):
    steps = [abs(b[1] - a[1]) for a, b in zip(series, series[1:]) if b[1] != a[1]]
    return min(steps) if steps else None


def lag(reference, checked, expect, read_as, gap, reach, where=None):
    """(best shift, low, high, score at zero, best score, readings) or None; see the module text.

    A reading is left out when the reference around it does not satisfy `where`, or when what is expected
    cannot be computed for one of the shifts (an expression that divides by a reference equal to zero)."""
    if len(reference) < 3 or not checked:
        return None
    times = [time for time, _ in reference]
    shifts = [index * LAG_STEP for index in range(-int(reach / LAG_STEP), int(reach / LAG_STEP) + 1)]
    usable = []
    for time, value in checked:
        row = []
        for shift in shifts:
            before, after = around(reference, times, time - shift)
            if before is None or after is None or after[0] - before[0] > gap:
                row = None
                break
            span = after[0] - before[0]
            share = (time - shift - before[0]) / span if span else 0.0
            between = before[1] + share * (after[1] - before[1])     # the reference first, then what is expected of it
            try:
                if where is not None and not (where(before[1]) and where(after[1])):
                    raise ValueError("outside the condition")
                row.append(expect(between) if expect else between)
            except (ArithmeticError, ValueError):
                row = None
                break
        if row is not None:
            usable.append((read_as(value) if read_as else value, row))
    if len(usable) < 3:
        return None
    scores = [sum(abs(value - row[index]) for value, row in usable) / len(usable) for index in range(len(shifts))]
    best = min(range(len(shifts)), key=lambda index: (scores[index], abs(shifts[index])))
    close = [shift for shift, score in zip(shifts, scores) if score <= scores[best] * 1.1 + 1e-9]
    return shifts[best], min(close), max(close), scores[shifts.index(0.0)], scores[best], len(usable)


def span_in_steps(ys, es):
    """Range of what is expected, counted in steps of the checked reading; None when the step is not known.

    The step is the smallest gap between two values the checked reading takes among the pairs; a reading
    of whole numbers that takes one value only is taken to move by steps of 1."""
    values = sorted(set(ys))
    if len(values) > 1:
        step = min(after - before for before, after in zip(values, values[1:]))
    elif values and float(values[0]).is_integer():
        step = 1.0
    else:
        return None
    return (max(es) - min(es)) / step if step > 0 else None


def number(value, digits=4):
    if value is None or value == "":
        return ""
    if isinstance(value, int) or float(value).is_integer():
        return str(int(value))
    return f"{value:.{digits}g}" if abs(value) < 1 else str(round(value, digits))


def kept_pairs(check, reference, checked, gap):
    """Pairs of one recording: (pairs kept by the filters, pairs before them, changes of the reference before them)."""
    pairs = nearest_pairs(reference, checked, check.window)
    changes = sum(1 for a, b in zip(pairs, pairs[1:]) if a[1] != b[1])
    kept, times = [], [time for time, _ in reference]
    for pair in pairs:
        if check.where is not None and not check.where(pair[1]):
            continue
        if check.steady is not None:
            before, after = around(reference, times, pair[2])
            if before is None or after is None or after[0] - before[0] > gap or abs(after[1] - before[1]) > check.steady:
                continue
        kept.append(pair)
    return kept, len(pairs), changes


def judge(check, data, pairs, before, changes, reference, checked, options, delay):
    """One line of pair-checks.csv."""
    xs = [pair[1] for pair in pairs]
    ys = [check.read_as(pair[3]) if check.read_as else pair[3] for pair in pairs]
    es = [check.expect(x) for x in xs] if check.expect else []
    differences = [abs(y - e) for y, e in zip(ys, es)]
    line = fit(es if es else xs, ys)
    distinct = len(set(es if es else xs))
    within = sum(1 for value in differences if value <= check.tolerance + 1e-9)
    share = within / len(differences) if differences else None
    row = {"check": check.name, "kind": check.kind, "data": data, "reference": check.reference.text,
           "checked": check.checked.text, "dids": " ".join(f"{target}:{did}" for target, did in check.credited()),
           "pairs": len(pairs), "pairs_before_filters": before, "expected_distinct": distinct,
           "reference_changes": changes, "reference_min": number(min(xs)) if xs else "",
           "reference_max": number(max(xs)) if xs else "",
           "gap_median_s": number(statistics.median(abs(pair[2] - pair[0]) for pair in pairs), 3) if pairs else "",
           "difference_median": number(statistics.median(differences)) if differences else "",
           "difference_p90": number(percentile(differences, 0.9)), "difference_worst": number(max(differences)) if differences else "",
           "share_within": number(share, 3), "slope": number(line[0]) if line else "",
           "slope_error": number(line[3]) if line else "", "intercept": number(line[1]) if line else "",
           "r": number(line[2], 3) if line else "",
           "reference_period_s": number(period(reference), 3), "checked_period_s": number(period(checked), 3),
           "reference_step": number(smallest_step(reference)), "checked_step": number(smallest_step(checked))}
    names = ["lag_s", "lag_low", "lag_high", "lag_score_zero", "lag_score_best", "lag_readings"]
    row.update(dict(zip(names, [number(value) for value in delay] if delay else [""] * len(names))))
    if len(pairs) < options.pairs:
        verdict, detail = "inconclusive", f"{len(pairs)} pairs, {options.pairs} needed"
    elif check.need == "range" and distinct < options.distinct:
        verdict, detail = "inconclusive", f"{distinct} distinct expected values among the pairs, {options.distinct} needed"
    elif check.need == "changes" and changes < options.changes:
        verdict, detail = "inconclusive", f"the reference changes {changes} times, {options.changes} needed"
    elif check.criterion == "rises":
        if line is None:
            verdict, detail = "inconclusive", "the reference does not move"
        else:
            low, high = line[0] - 2 * line[3], line[0] + 2 * line[3]
            verdict = "pass" if low > check.tolerance else "fail" if high < check.tolerance else "inconclusive"
            detail = f"slope {number(low)} to {number(high)}, r {number(line[2], 3)}, on {len(pairs)} pairs"
    elif check.expect is None:
        verdict, detail = "noted", "nothing expected: best straight line only"
    elif check.criterion == "agree":
        verdict = "pass" if share >= options.share else "fail"
        detail = f"{within} of {len(pairs)} pairs within {number(check.tolerance)}"
    elif line is None:
        verdict, detail = "inconclusive", "the expected value does not move"
    else:
        low, high = line[0] - 2 * line[3], line[0] + 2 * line[3]
        inside = 1 - check.tolerance <= low and high <= 1 + check.tolerance
        outside = high < 1 - check.tolerance or low > 1 + check.tolerance
        verdict = "pass" if inside else "fail" if outside else "inconclusive"
        detail = f"slope {number(low)} to {number(high)}, r {number(line[2], 3)}, on {len(pairs)} pairs"
        steps = span_in_steps(ys, es)
        if steps is not None and steps < options.steps:
            verdict = "inconclusive"
            detail += f"; what is expected spans {number(steps, 2)} steps of the checked reading, {options.steps} needed"
    if check.kind == "note" and verdict in ("pass", "fail"):
        detail, verdict = f"{verdict}: {detail}", "noted"
    row["verdict"], row["detail"] = verdict, detail
    return row


def compare(check, recordings, options):
    """(lines of pair-checks.csv, pairs kept) of one check over the recordings it wants."""
    lines, dumped, pooled, pooled_before, pooled_changes = [], [], [], 0, 0
    for name, recording in recordings:
        if not check.wants(name):
            continue
        reference = check.reference.series(recording, options.rate_gap)
        checked = check.checked.series(recording, options.rate_gap)
        if not reference or not checked:
            continue
        gap = options.gap if check.gap is None else check.gap
        pairs, before, changes = kept_pairs(check, reference, checked, gap)
        delay = None
        reference_period = period(reference)
        if check.need == "range" and reference_period is not None and reference_period <= options.lag_period:
            delay = lag(reference, checked, check.expect, check.read_as, gap, options.lag_max, check.where)
        lines.append(judge(check, name, pairs, before, changes, reference, checked, options, delay))
        pooled.append(pairs)
        pooled_before += before
        pooled_changes += changes        # counted inside each recording: the jump to the next recording is not a change
        for pair in pairs:
            value = check.read_as(pair[3]) if check.read_as else pair[3]
            expected = check.expect(pair[1]) if check.expect else ""
            dumped.append({"recording": name, "reference_time": f"{pair[0]:.3f}", "reference": number(pair[1]),
                           "checked_time": f"{pair[2]:.3f}", "checked": number(pair[3]), "read_as": number(value),
                           "expected": number(expected), "difference": number(value - expected) if expected != "" else ""})
    if len(pooled) > 1:
        every = [pair for pairs in pooled for pair in pairs]
        row = judge(check, POOLED, every, pooled_before, pooled_changes, [], [], options, None)
        row["detail"] += f" ({len(pooled)} recordings)"
        lines.append(row)
    return lines, dumped


def by_did(lines):
    """{ECU: rows of the table by DID}; one word per check and data set."""
    table = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(list)))
    column = {"pass": "passed", "fail": "failed", "inconclusive": "inconclusive", "noted": "noted"}
    for line in lines:
        item = f"{line['check']}[{line['kind']}]@{pathlib.PurePath(line['data']).stem.replace(' ', '-')}"
        for credited in line["dids"].split():
            target, did = credited.split(":")
            table[target][did][column[line["verdict"]]].append(item)
    tables = {}
    for target, dids in table.items():
        rows = []
        for did in sorted(dids):
            entry = dids[did]
            rows.append({"did": did, "passed": " ".join(entry["passed"]), "failed": " ".join(entry["failed"]),
                         "inconclusive": " ".join(entry["inconclusive"]), "noted": " ".join(entry["noted"]),
                         "balance_passed": sum("[balance]" in item for item in entry["passed"]),
                         "behaviour_passed": sum("[behaviour]" in item for item in entry["passed"])})
        tables[target] = rows
    return tables


def write_table(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def run(recordings, checks, out_dir, options, dump=False):
    """`recordings` is [(name, decode_recording.Recording)]; returns the lines of pair-checks.csv."""
    out_dir = pathlib.Path(out_dir)
    lines = []
    for check in checks:
        found, dumped = compare(check, recordings, options)
        lines += found
        if dump and dumped:
            write_table(out_dir / "pairs" / f"{check.name}.csv", dumped, PAIR_FIELDS)
    write_table(out_dir / "pair-checks.csv", lines, RESULT_FIELDS)
    for target, rows in by_did(lines).items():
        write_table(out_dir / f"pair-checks-{target.lower()}-by-did.csv", rows, BY_DID_FIELDS)
    return lines


def defaults(**changed):
    values = {"pairs": 30, "distinct": 5, "changes": 3, "share": 0.9, "gap": 6.0, "rate_gap": 5.0,
              "lag_period": 5.0, "lag_max": 5.0, "steps": 5}
    values.update(changed)
    return argparse.Namespace(**values)


def self_test():
    """Run on made-up series; every value is fictitious."""
    expression = Expression("floor(floor(0.01*x)*2.5)", "x")
    assert expression(1234) == 30 and Expression("round(y*2)", "y")(1.25) == 3 and Expression("x==0 or x>5", "x")(7)
    assert Expression("3-x", "x")(1) == 2 and Expression("-x%4", "x")(1) == 3
    for bad in ("__import__('os')", "x.real", "y", "open('f')", "[x]", "x if x else 1", "'a'"):
        try:
            Expression(bad, "x")
        except (ValueError, SyntaxError):
            continue
        raise AssertionError(f"accepted: {bad}")
    assert Spec("e1:22:1001:0:2:s|trend").transform == "trend" and Spec("sensor:a:b").sensor == "a:b"
    assert Expression("a*(b-2)+c", "abc")(3, 4, 5) == 11
    made = Spec("e1:22:1005:0:2 & E1:22:1001:0:2|rate within 0.5 => a*b/1000")
    assert (made.target, made.did, made.within, len(made.parts), made.parts[1].transform) == ("E1", "1005", 0.5, 2, "rate")
    for bad in ("E1:22:1001:0", "sensor:", "E1:22:1001:0:2:u", "E1:22:1001:0:2|mean", "E1:22:1001:0:2 => a",
                "E1:22:1001:0:2 & E1:22:1002:0:2 => a*c", "E1:22:1001:0:2 & E1:22:1002:0:2 within soon => a*b",
                "E1:22:1001:0:2 & => a", "E1:22:1001:0:2 & E1:22:1002:0:2 within 0 => a"):
        try:
            Spec(bad)
        except (ValueError, SyntaxError):
            continue
        raise AssertionError(f"accepted: {bad}")

    # the delay search leaves out what the condition excludes, and survives an expectation that cannot be computed
    ramp = [(float(index), float(index)) for index in range(40)]
    late_copy = [(index + 0.5, 1000 / (index - 1.0)) for index in range(12, 30)]   # the reference of 1.5 s earlier
    found = lag(ramp, late_copy, Expression("1000/x", "x"), None, 5.0, 3.0, Expression("x>3", "x"))
    assert found is not None and abs(found[0] - 1.5) < 0.26 and found[5] == len(late_copy), found
    flat = [(float(index), 0.0) for index in range(8)]
    assert lag(flat, [(2.5, 5.0), (3.5, 5.0), (4.5, 5.0)], Expression("1/x", "x"), None, 5.0, 1.0) is None

    def speed(time):                      # made-up profile: up and down between 0 and 8000 every 80 s
        phase = (time % 160) / 80
        return 8000 * (phase if phase <= 1 else 2 - phase)

    def state(time):                      # made-up state: changes every 100 s
        return int(time // 100) % 2

    def recording(name, length, late):
        made = decode_recording.Recording(name)

        def add(target, did, width, values, signed=False):
            request = decode_recording.Request((target, "22", did))
            for time, value in values:
                request.times.append(time)
                request.known.append(dict(enumerate(int(value).to_bytes(width, "big", signed=signed))))
            made.requests[request.key] = request
        ticks = [0.3 + 2.1 * index for index in range(int(length / 2.1))]
        add("E1", "1001", 2, [(time, speed(time)) for time in ticks])
        add("E1", "1002", 2, [(time + 0.2, speed(time + 0.2)) for time in ticks[::8]])           # same quantity, sparse
        add("E1", "1003", 2, [(time + 0.2, speed(time + 0.2) / 2) for time in ticks[::8]])       # another scale
        add("E2", "2002", 1, [(time + 0.5, math.floor(0.01 * speed(time + 0.5 - late))) for time in ticks])   # late copy
        add("E1", "1004", 1, [(time + 0.1, state(time + 0.1)) for time in ticks])
        add("E2", "2005", 1, [(time + 0.4, 3 - state(time + 0.4)) for time in ticks])
        add("E2", "2006", 1, [(time + 1.0, 127 + round((speed(time + 2) - speed(time)) / 2 * 0.04)) for time in ticks])
        add("E2", "2009", 1, [(time + 1.0, 127 + round((speed(time + 2) - speed(time)) / 2 * 0.012)) for time in ticks])   # coarse
        add("E2", "2007", 1, [(time + 0.3, -1 if state(time) == 0 and index % 3 == 0 else 4 * state(time))
                              for index, time in enumerate(ticks)], signed=True)
        add("E1", "1005", 2, [(time + 0.1, 100 + 50 * state(time + 0.1)) for time in ticks])                   # made-up torque
        add("E2", "2008", 2, [(time + 0.4, (100 + 50 * state(time + 0.4)) * speed(time + 0.4) / 1000) for time in ticks])
        made.other["Made-up share"] = [(time + 0.6, round(math.floor(speed(time + 0.6) / 40) * 100 / 255, 2)) for time in ticks]
        return made
    table = ("check;kind;reference;checked;expect;read_as;where;criterion;tolerance;need;window;steady;gap;credit;recordings;comment\n"
             "twin;balance;E1:22:1001:0:2;E1:22:1002:0:2;x;;;;25;;0.5;;;both;;\n"
             "half;balance;E1:22:1001:0:2;E1:22:1003:0:2;x;;;;25;;0.5;;;;;\n"
             "copy;balance;E1:22:1001:0:2;E2:22:2002:0:1;floor(0.01*x);;;;1;;1;;;;;\n"
             "copy-steady;balance;E1:22:1001:0:2;E2:22:2002:0:1;floor(0.01*x);;;;1;;1;150;;;;\n"
             "copy-close;balance;E1:22:1001:0:2;E2:22:2002:0:1;floor(0.01*x);;;;1;;1;9000;1;;;\n"
             "state;behaviour;E1:22:1004:0:1;E2:22:2005:0:1;3-x;;;;0;changes;1;;;;;\n"
             "state-one;behaviour;E1:22:1004:0:1;E2:22:2005:0:1;3-x;;;;0;changes;1;;;;long;\n"
             "rate;balance;E1:22:1001:0:2|rate;E2:22:2006:0:1;127+0.04*x;;;slope;0.1;;1.5;;;;;\n"
             "rate-double;balance;E1:22:1001:0:2|rate;E2:22:2006:0:1;127+0.08*x;;;slope;0.1;;1.5;;;;;\n"
             "rate-coarse;balance;E1:22:1001:0:2|rate;E2:22:2009:0:1;127+0.012*x;;;slope;0.1;;1.5;;;;;\n"
             "trend;balance;E1:22:1001:0:2|trend;E2:22:2006:0:1;127+0.04*x;;;slope;0.1;;1.5;;;;;\n"
             "share;balance;E1:22:1001:0:2;sensor:made-up share;floor(x/40);round(y*2.55);;;2;;1;;;reference;;\n"
             "rest;behaviour;E1:22:1004:0:1;E2:22:2007:0:1:s;0;;x==0;;1;changes;1;;;;;\n"
             "rest-unsigned;note;E1:22:1004:0:1;E2:22:2007:0:1;0;;x==0;;1;changes;1;;;;;\n"
             "responds;behaviour;E1:22:1004:0:1;E2:22:2007:0:1:s;;;;rises;1;changes;1;;;;;\n"
             "responds-not;behaviour;E1:22:1004:0:1;E1:22:1002:0:2;;;;rises;1;changes;1;;;;;\n"
             "described;balance;E1:22:1001:0:2;E1:22:1003:0:2;;;;;;;0.5;;;;;\n"
             "product;balance;E2:22:2008:0:2;E1:22:1005:0:2 & E1:22:1001:0:2 within 0.5 => a*b/1000;x;;;;40;;0.5;;;;;\n"
             "product-far;balance;E2:22:2008:0:2;E1:22:1005:0:2 & E1:22:1002:0:2 within 0.05 => a*b/1000;x;;;;40;;0.5;;;;;\n"
             "product-wrong;balance;E2:22:2008:0:2;E1:22:1005:0:2 & E1:22:1001:0:2 => a*b/500;x;;;;40;;0.5;;;;;\n")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "checks.csv").write_text(table.replace("x;;;;25;;0.5;;;both;;", "x;;;;25;;0.5;;;both;;a;b", 1), encoding="utf-8")
        try:
            read_checks(tmp / "checks.csv")
            raise AssertionError("a line with too many fields was accepted")
        except ValueError as error:
            assert "line 2" in str(error), error
        (tmp / "checks.csv").write_text(table, encoding="utf-8")
        checks = read_checks(tmp / "checks.csv")
        recordings = [("long.csv", recording("long.csv", 900, 3.0)), ("short.csv", recording("short.csv", 240, 3.0))]
        lines = run(recordings, checks, tmp / "out", defaults(), dump=True)
        found = {(line["check"], line["data"]): line for line in lines}
        assert found[("twin", "long.csv")]["verdict"] == "pass" and found[("twin", "long.csv")]["pairs"] == 54, found[("twin", "long.csv")]
        assert found[("twin", "short.csv")]["verdict"] == "inconclusive", found[("twin", "short.csv")]
        assert found[("twin", POOLED)]["verdict"] == "pass" and found[("twin", POOLED)]["pairs"] == 69, found[("twin", POOLED)]
        assert found[("half", "long.csv")]["verdict"] == "fail" and abs(float(found[("half", "long.csv")]["slope"]) - 0.5) < 0.01
        late = found[("copy", "long.csv")]
        assert late["verdict"] == "fail" and late["lag_s"] == "3" and float(late["lag_score_best"]) < float(late["lag_score_zero"]) / 5, late
        assert found[("copy-steady", "long.csv")]["verdict"] == "inconclusive", found[("copy-steady", "long.csv")]
        assert found[("copy-close", "long.csv")]["pairs"] == 0 and found[("copy-close", "long.csv")]["pairs_before_filters"] > 400
        assert found[("state", "long.csv")]["verdict"] == "pass" and found[("state", "long.csv")]["reference_changes"] == 8
        assert found[("state", "short.csv")]["verdict"] == "inconclusive" and found[("state", POOLED)]["verdict"] == "pass"
        assert found[("state", POOLED)]["reference_changes"] == 10 and ("state-one", POOLED) not in found
        assert found[("rate", "long.csv")]["verdict"] == "pass", found[("rate", "long.csv")]
        assert found[("rate-double", "long.csv")]["verdict"] == "fail", found[("rate-double", "long.csv")]
        coarse = found[("rate-coarse", "long.csv")]        # a byte that takes three values cannot tell a slope
        assert coarse["verdict"] == "inconclusive" and "steps of the checked reading" in coarse["detail"], coarse
        assert span_in_steps([4, 4, 6, 9], [10.0, 20.0, 30.0, 40.0]) == 15 and span_in_steps([7, 7], [1.0, 3.5]) == 2.5
        assert span_in_steps([0.5, 0.5], [1.0, 3.0]) is None
        assert found[("trend", "long.csv")]["verdict"] == "pass", found[("trend", "long.csv")]
        assert found[("share", "long.csv")]["verdict"] == "pass" and found[("share", "long.csv")]["dids"] == "E1:1001"
        product = found[("product", "long.csv")]
        assert product["verdict"] == "pass" and product["dids"] == "E1:1005" and product["pairs"] > 400, product
        assert ("product-far", "long.csv") not in found      # no value within reach: as if it were not read
        assert found[("product-wrong", "long.csv")]["verdict"] == "fail", found[("product-wrong", "long.csv")]
        assert found[("rest", "long.csv")]["verdict"] == "pass" and found[("rest-unsigned", "long.csv")]["verdict"] == "noted"
        assert found[("rest-unsigned", "long.csv")]["detail"].startswith("fail"), found[("rest-unsigned", "long.csv")]
        assert found[("responds", "long.csv")]["verdict"] == "pass", found[("responds", "long.csv")]
        assert found[("responds-not", "long.csv")]["verdict"] != "pass", found[("responds-not", "long.csv")]
        assert found[("described", "long.csv")]["verdict"] == "noted" and abs(float(found[("described", "long.csv")]["slope"]) - 0.5) < 0.01
        first = {row["did"]: row for row in csv.DictReader(open(tmp / "out" / "pair-checks-e1-by-did.csv", encoding="utf-8"))}
        second = {row["did"]: row for row in csv.DictReader(open(tmp / "out" / "pair-checks-e2-by-did.csv", encoding="utf-8"))}
        assert first["1001"]["passed"].split() == ["twin[balance]@long", "twin[balance]@pooled", "share[balance]@long",
                                                    "share[balance]@short", "share[balance]@pooled"], first["1001"]
        assert first["1001"]["inconclusive"] == "twin[balance]@short" and not first["1001"]["failed"], first["1001"]
        assert first["1002"]["passed"] == "twin[balance]@long twin[balance]@pooled" and first["1002"]["balance_passed"] == "2"
        assert first["1003"]["failed"].split()[0] == "half[balance]@long" and "described[balance]@long" in first["1003"]["noted"]
        assert second["2005"]["passed"].split() == ["state[behaviour]@long", "state[behaviour]@pooled", "state-one[behaviour]@long"]
        assert second["2007"]["passed"].startswith("rest[behaviour]@long") and "rest-unsigned[note]@long" in second["2007"]["noted"]
        assert (tmp / "out" / "pairs" / "twin.csv").exists()
        exact = run([("long.csv", recording("long.csv", 900, 0.0))], checks, tmp / "exact", defaults())
        assert {line["check"]: line for line in exact}["copy"]["verdict"] == "pass"
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--recordings", help="directory holding the .csv recordings")
    parser.add_argument("--lists", nargs="+", default=[], help="directories holding the .csp sensor lists")
    parser.add_argument("--checks", help="table of the comparisons, written by hand")
    parser.add_argument("--out", help="output directory, outside the repository")
    parser.add_argument("--dump", action="store_true", help="also write every pair kept, one table per check")
    parser.add_argument("--pairs", type=int, default=30, help="pairs needed before a check is judged")
    parser.add_argument("--distinct", type=int, default=5, help="distinct expected values needed among the pairs (need range)")
    parser.add_argument("--changes", type=int, default=3, help="changes of the reference over the pairs (need changes)")
    parser.add_argument("--share", type=float, default=0.9, help="share of pairs within the tolerance for a pass")
    parser.add_argument("--steps", type=float, default=5, help="steps of the checked reading that what is expected must span (slope)")
    parser.add_argument("--gap", type=float, default=6.0, help="two readings further apart than this do not bracket an instant")
    parser.add_argument("--rate-gap", type=float, default=5.0, help="a rate of change is taken between readings closer than this")
    parser.add_argument("--lag-period", type=float, default=5.0, help="no delay is sought when the reference is read less often")
    parser.add_argument("--lag-max", type=float, default=5.0, help="largest delay tried, either way, in seconds")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.recordings and args.lists and args.checks and args.out):
        parser.error("--recordings, --lists, --checks and --out are required")
    decode_recording.refuse_git_tree(args.out)
    checks = read_checks(args.checks)
    lists = inventory_recordings.load_lists(args.lists)
    formulas = {}
    recordings = [(path.name, decode_recording.load(path, lists, formulas))
                  for path in sorted(pathlib.Path(args.recordings).glob("*.csv"))
                  if any(check.wants(path.name) for check in checks)]
    lines = run(recordings, checks, args.out, args, args.dump)
    counts = collections.Counter(line["verdict"] for line in lines)
    print(f"{len(checks)} checks on {len(recordings)} recordings, {len(lines)} lines: "
          + ", ".join(f"{counts[verdict]} {verdict}" for verdict in ("pass", "fail", "inconclusive", "noted")))


if __name__ == "__main__":
    main()
