#!/usr/bin/env python3
"""Check what the battery management system (BMS, ECU `DB`) reports against itself.

A name found in an open source says what a DID should be. This script asks
the recordings whether the values behave that way, with checks that would
fail if a scale, an offset, a sign or a meaning were wrong:

    from timed Pelican polls (raw bytes, `pelican_readings.csv`)
        cells_sum             sum of the cell voltages = `9006`
        pack_vs_sum           `9005` in 0.1 V = `9006` in 1/1024 V
        cell_max, cell_min    `9007`, `9009` = extremes of the cells
        cell_inside_extremes  every cell lies between `9009` and `9007`
        cell_rank             `9008`, `900A` designate the extreme cells; rank from 0 or from 1
        unused_cells          cell DIDs beyond the cells in use answer a constant
        probe_mean, probe_min, probe_max, probe_inside_extremes
                              `9012`, `9013`, `9014` against the 12 probes
        probe_rank            `9242` designates the coldest probe; rank from 0 or from 1
        coolant_near_battery  `91CD` stays close to the probes
        energy_per_point      `91C8` / `9002` against the nominal energy of the pack
        energy_out            rise of `9245` = integral of voltage x current out
        minute_counter        `9261` gains one per minute
        soc_real_vs_user, busbar_signed   (descriptions, no verdict)

    from Car Scanner recordings (values decoded by the sensor list)
        pack_vs_sum_live, probe_*_live, soc_bounds_live, energy_per_point_live
        soc_real_moves_with_user_live   `9001` and `9002` move together
        soc_obd_live          `F45B` = `9002` cut to a whole percent, on the OBD scale
        soc_display_live      supervisor `DA` `01B9` = `9002` rounded
        energy_net_live, energy_out_live, energy_in_live
                              `9245`, `9243`, `9247` = integral of voltage x current
        charge_or_regen_live  `9243` rises at standstill, `9247` while moving
        soc_vs_energy_live    energy per point of `9002` against the nominal energy
        current_variant_live  `9286` and `900D` against `9284` at steady current
        odometer_live         `925F` against the supervisor's odometer `DA` `F4A6`
        charge_limit_live, power_limit_live   power stays under `9018`, `900E`, `900F`
        resistance_live, resistance_scale_live   `91C6`, `91C7` against temperature and voltage steps
        supply_12v_live       `9011` against the supervisor's 12 V reading `DA` `0129`
        coolant_near_battery_live, charge_counter_live
        available_energy_live, pack_mileage_live   (descriptions, no verdict)

It writes `bms-checks.csv` (one line per check and per data set, with the
numbers and a verdict) and `bms-checks-by-did.csv` (for each DID, the checks
that involve it). A check is `balance` when two readings that do not depend
on each other must agree, `behaviour` when the value only has to move the
way its name says, `description` when a relation is reported without being
judged. Verdicts: `pass`, `fail`, `inconclusive` (too little data, or a
limit that was never reached) and `noted` (descriptions).

Usage:

    python3 tools/analysis/bms_checks.py --readings <pelican_readings.csv> [--skip-log <label> ...] \
        [--recordings <dir with .csv> --lists <dir with .csp> [<dir> ...]] --out <dir outside the repository>
    python3 tools/analysis/bms_checks.py --self-test

The model has 92 cells in series, 12 temperature probes and a pack of 52 kWh;
the cell DIDs are `9021` to `9083` without `9040`, `9060` and `9080` (96 DIDs).
Car Scanner logs the result of the sensor formula: the live checks therefore
test the formulas of the lists as much as the DIDs. Current is counted
positive out of the battery, as the lists decode it.
The output holds values read on a car: the script refuses to write inside a
git work tree. Standard library only.
"""
import argparse
import bisect
import collections
import csv
import math
import pathlib
import statistics
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import inventory_recordings  # noqa: E402  (sibling script: recording and sensor list readers)

CELL_DIDS = [f"{n:04X}" for n in range(0x9021, 0x9084) if n not in (0x9040, 0x9060, 0x9080)]
CELLS_IN_USE = 92
PROBE_DIDS = [f"{n:04X}" for n in range(0x9131, 0x913D)]
BUSBAR_DIDS = [f"{n:04X}" for n in range(0x9221, 0x9229)]
KWH_PER_POINT = (0.39, 0.65)     # nominal 52 kWh: 0.52 kWh per point of state of charge, 25 % either way
FIELDS = ["check", "kind", "data", "dids", "n", "median", "p90", "worst", "verdict", "detail"]


class Series:
    """Readings of one quantity in time order."""

    def __init__(self, points):
        points = sorted(points)
        self.times = [point[0] for point in points]
        self.values = [point[1] for point in points]

    def __len__(self):
        return len(self.times)

    def __iter__(self):
        return iter(zip(self.times, self.values))

    def near(self, moment, window):
        """Value read closest to `moment`, within `window` seconds, or None."""
        index = bisect.bisect_left(self.times, moment)
        best = None
        for candidate in (index - 1, index):
            if 0 <= candidate < len(self.times):
                gap = abs(self.times[candidate] - moment)
                if gap <= window and (best is None or gap < best[0]):
                    best = (gap, self.values[candidate])
        return None if best is None else best[1]

    def at(self, moment):
        """Value at `moment` on the straight line between the two readings around it."""
        index = bisect.bisect_left(self.times, moment)
        if index == 0:
            return self.values[0]
        if index >= len(self.times):
            return self.values[-1]
        before, after = self.times[index - 1], self.times[index]
        share = (moment - before) / (after - before) if after > before else 1.0
        return self.values[index - 1] + (self.values[index] - self.values[index - 1]) * share

    def between(self, start, end):
        """Values read from `start` to `end`."""
        return self.values[bisect.bisect_left(self.times, start):bisect.bisect_right(self.times, end)]


def spread(values):
    """(n, median, 90th percentile, worst) of the absolute values."""
    values = sorted(abs(value) for value in values)
    if not values:
        return 0, "", "", ""
    return len(values), statistics.median(values), values[min(len(values) - 1, int(0.9 * len(values)))], values[-1]


def fit(xs, ys):
    """Least squares y = slope x + intercept: (slope, intercept, r, 90th percentile of |residual|), or None."""
    if len(xs) < 3 or len(set(xs)) < 2:
        return None
    mean_x, mean_y = statistics.fmean(xs), statistics.fmean(ys)
    sxx = sum((x - mean_x) ** 2 for x in xs)
    syy = sum((y - mean_y) ** 2 for y in ys)
    sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    r = sxy / math.sqrt(sxx * syy) if syy else 0.0
    residuals = [y - (slope * x + intercept) for x, y in zip(xs, ys)]
    return slope, intercept, r, spread(residuals)[2]


def rounded(value, digits=4):
    return "" if value == "" or value is None else float(f"{value:.{digits}g}")


def line(check, kind, data, dids, values, verdict, detail):
    n, median, p90, worst = spread(values) if not isinstance(values, tuple) else values
    return {"check": check, "kind": kind, "data": data, "dids": " ".join(dids), "n": n, "median": rounded(median),
            "p90": rounded(p90), "worst": rounded(worst), "verdict": verdict, "detail": detail}


def judged(values, enough, limit):
    """`pass` when at least `enough` values have a median absolute value under `limit`."""
    n, median, _, _ = spread(values)
    if n < enough:
        return "inconclusive"
    return "pass" if median <= limit else "fail"


def within(ratio, low, high):
    return "pass" if low <= ratio <= high else "fail"


def together(anchor, others, window):
    """For each reading of `anchor`, the readings of all `others` within `window`: (time, value, [values])."""
    for moment, value in anchor:
        row = [series.near(moment, window) for series in others]
        if all(item is not None for item in row):
            yield moment, value, row


def power_points(voltage, current, start, end, reach=5):
    """[(moment, watts out of the battery)] at each current reading from `start` to `end`."""
    points = []
    for moment, amps in current:
        if start <= moment <= end:
            volts = voltage.near(moment, reach)
            if volts is not None:
                points.append((moment, volts * amps))
    return points


def flows(voltage, current, start, end, reach=5):
    """Energy out of and into the battery from `start` to `end`, in kWh, and the share of that time
    spent in gaps of more than 10 s between two current readings. The voltage is the reading
    closest to each current reading, at most `reach` seconds away.

    Power is voltage x current, positive out of the battery. Each direction is integrated on its
    own: the power going out (zero while energy comes in) is taken as a straight line between two
    readings, and so is the power coming in. Readings taken at instants unrelated to what the car
    does then give each flow without bias, whatever the power did between them. Cutting one straight
    line where it changes sign would assume a power that moves slowly against the time between two
    readings; on a road it changes sign faster than it is read, and that rule undercounts both
    flows. Their difference is the same either way.
    """
    points = power_points(voltage, current, start, end, reach)
    out = into = gaps = 0.0
    for (t0, p0), (t1, p1) in zip(points, points[1:]):
        step = t1 - t0
        if step > 10:
            gaps += step
        out += (max(p0, 0.0) + max(p1, 0.0)) / 2 * step
        into += (max(-p0, 0.0) + max(-p1, 0.0)) / 2 * step
    span = points[-1][0] - points[0][0] if len(points) > 1 else 0.0
    return out / 3.6e6, into / 3.6e6, (gaps / span if span else 1.0)


def slice_errors(voltage, current, net_counter, start, end, width=120.0):
    """Net energy of the counters minus net energy integrated, in kWh, for each slice of `width` seconds.

    `net_counter(moment)` is the net energy out of the battery according to the counters, in kWh.
    The spread of these differences says how far readings a few seconds apart can be from the energy
    that really went through; a mean far from zero against that spread would say that the counters
    and the integral do not measure the same thing."""
    points = power_points(voltage, current, start, end)
    if len(points) < 2:
        return []
    running = [0.0]                       # net energy integrated up to each reading, in kWh
    for (t0, p0), (t1, p1) in zip(points, points[1:]):
        running.append(running[-1] + (p0 + p1) / 2 * (t1 - t0) / 3.6e6)
    integrated = Series([(point[0], total) for point, total in zip(points, running)])
    errors = []
    moment = points[0][0]
    while moment + width <= points[-1][0]:
        errors.append(net_counter(moment + width) - net_counter(moment) - (integrated.at(moment + width) - integrated.at(moment)))
        moment += width
    return errors


def rank_line(check, data, did, rows, pick, size, what):
    """Does `did` designate the extreme item of each cycle, counting from 0 or from 1?

    `rows` holds (time, rank read, [values of the items]). Returns a line whose verdict is `pass`
    when one way of counting fits, and whose detail names it.
    """
    seen = [value for _, value, _ in rows]
    if not rows:
        return line(check, "behaviour", data, [did], (0, "", "", ""), "inconclusive", f"no cycle with {did} and all {what}s")
    found = {}
    for base in (0, 1):
        if min(seen) < base or max(seen) > size - 1 + base:
            continue                                   # a value read cannot be a rank counted this way
        distances = [abs(row[value - base] - pick(row)) for _, value, row in rows]
        hits = sum(1 for distance in distances if distance == 0)
        found[base] = (statistics.fmean(distances), statistics.median(distances), hits)
    span = max(statistics.median(max(row) - min(row) for _, _, row in rows), 1e-9)
    good = [base for base, (mean, median, _) in found.items() if median <= 0.25 * span]
    best = min(good, key=lambda base: found[base][0]) if good else None
    if best is not None and len(good) == 2 and found[good[0]][0] == found[good[1]][0]:
        best = None
    wording = "; ".join(f"counting from {base}: designated {what} at {rounded(mean)} on average from the {pick.__name__}, "
                        f"exactly the {pick.__name__} in {hits} cycles" for base, (mean, _, hits) in sorted(found.items()))
    impossible = [base for base in (0, 1) if base not in found]
    if impossible:
        wording += "; counting from " + " or ".join(map(str, impossible)) + " is ruled out by the values read"
    verdict = "pass" if best is not None else "fail" if not good else "inconclusive"
    conclusion = f"rank counted from {best}" if best is not None else "no way of counting fits" if not good else "both ways fit"
    return line(check, "behaviour", data, [did], (len(rows), "", "", ""), verdict,
                f"{conclusion}; values read {min(seen)} to {max(seen)} ({len(set(seen))} distinct) in {len(rows)} cycles; {wording}; "
                f"the {what}s of one cycle are {rounded(span)} apart (median)")


# ---------------------------------------------------------------- timed polls (raw bytes)

def load_polls(path, ecu="DB", skip_logs=()):
    """{DID: Series of unsigned integers} from the timed readings (source 1) of one ECU."""
    points = collections.defaultdict(list)
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if (row["ecu"].upper() != ecu or row["service"] != "22" or row["complete"] != "yes"
                    or row["source"] != "1" or row["log"] in skip_logs or row["payload"].startswith("(")):
                continue
            points[row["id"].upper()].append((float(row["timestamp"]), int(row["payload"], 16)))
    return {did: Series(values) for did, values in points.items()}


def signed(value, bits):
    return value - (1 << bits) if value >= (1 << (bits - 1)) else value


def runs(series, hole):
    """Split a series where two readings are more than `hole` seconds apart."""
    groups, current = [], []
    for moment, value in series:
        if current and moment - current[-1][0] > hole:
            groups.append(current)
            current = []
        current.append((moment, value))
    if current:
        groups.append(current)
    return groups


def poll_checks(polls, data="timed polls", window=40):
    out = []
    cells = [polls.get(did) for did in CELL_DIDS[:CELLS_IN_USE]]
    have_cells = all(series is not None for series in cells)

    if have_cells and "9006" in polls:
        rows = list(together(polls["9006"], cells, window))
        gaps = [(value - sum(row)) / value for _, value, row in rows if value]
        out.append(line("cells_sum", "balance", data, ["9006"] + CELL_DIDS[:CELLS_IN_USE], gaps,
                        judged(gaps, 5, 0.001), f"relative gap between raw 9006 and the sum of the {CELLS_IN_USE} raw cells"))
    if "9005" in polls and "9006" in polls:
        gaps = [(value * 102.4 - row[0]) / row[0] for _, value, row in together(polls["9005"], [polls["9006"]], window / 2)]
        out.append(line("pack_vs_sum", "balance", data, ["9005", "9006"], gaps, judged(gaps, 5, 0.002),
                        "relative gap between raw 9005 x 102.4 and raw 9006 (0.1 V against 1/1024 V)"))
    for check, did, pick in (("cell_max", "9007", max), ("cell_min", "9009", min)):
        if have_cells and did in polls:
            gaps = [value - pick(row) for _, value, row in together(polls[did], cells, window)]
            bias = statistics.median(gaps) if gaps else ""
            out.append(line(check, "balance", data, [did], gaps, judged(gaps, 5, 12),
                            f"raw {did} minus the {pick.__name__} of the raw cells, in 1/1024 V; median signed gap {bias}"))
    if have_cells and "9007" in polls and "9009" in polls:
        shares, total, inside = [], 0, 0
        for did, series in zip(CELL_DIDS, cells):
            rows = list(together(series, [polls["9009"], polls["9007"]], window))
            good = sum(1 for _, value, row in rows if row[0] - 12 <= value <= row[1] + 12)
            total, inside = total + len(rows), inside + good
            if rows:
                shares.append((good / len(rows), did))
        worst = min(shares) if shares else (0, "")
        verdict = "inconclusive" if total < 5 * CELLS_IN_USE else "pass" if inside >= 0.98 * total and worst[0] >= 0.9 else "fail"
        out.append(line("cell_inside_extremes", "balance", data, CELL_DIDS[:CELLS_IN_USE], (total, "", "", ""), verdict,
                        f"{inside} cell readings of {total} lie between raw 9009 - 12 and raw 9007 + 12 (1/1024 V); "
                        f"least good cell {worst[1]}: {rounded(worst[0])} of its readings"))
    if have_cells:
        for did, pick in (("9008", max), ("900A", min)):
            if did in polls:
                out.append(rank_line("cell_rank", data, did, list(together(polls[did], cells, window)), pick, CELLS_IN_USE, "cell"))
    spare = [did for did in CELL_DIDS[CELLS_IN_USE:] if did in polls]
    if spare:
        distinct = {did: sorted(set(polls[did].values)) for did in spare}
        constant = all(len(values) == 1 for values in distinct.values())
        out.append(line("unused_cells", "behaviour", data, spare, (sum(len(polls[did]) for did in spare), "", "", ""),
                        "pass" if constant else "fail",
                        "values seen: " + ", ".join(f"{did} {' '.join(f'{v:04X}' for v in values[:4])}" for did, values in distinct.items())))

    probes = [polls.get(did) for did in PROBE_DIDS]
    if all(series is not None for series in probes):
        for check, did, pick in (("probe_mean", "9012", statistics.fmean), ("probe_min", "9013", min), ("probe_max", "9014", max)):
            if did in polls:
                gaps = [value - pick(row) for _, value, row in together(polls[did], probes, window)]
                out.append(line(check, "balance", data, [did] + (PROBE_DIDS if check == "probe_mean" else []), gaps,
                                judged(gaps, 5, 2), f"raw {did} minus the {pick.__name__} of the 12 raw probes, in 1/16 degree"))
        if "9013" in polls and "9014" in polls:
            total = inside = 0
            for series in probes:
                rows = list(together(series, [polls["9013"], polls["9014"]], window))
                total += len(rows)
                inside += sum(1 for _, value, row in rows if row[0] - 1 <= value <= row[1] + 1)
            verdict = "inconclusive" if total < 60 else "pass" if inside >= 0.98 * total else "fail"
            out.append(line("probe_inside_extremes", "balance", data, PROBE_DIDS, (total, "", "", ""), verdict,
                            f"{inside} probe readings of {total} lie between raw 9013 - 1 and raw 9014 + 1 (1/16 degree)"))
        if "9242" in polls:
            out.append(rank_line("probe_rank", data, "9242", list(together(polls["9242"], probes, window)), min, 12, "probe"))
    if "91CD" in polls and "9012" in polls:
        gaps = [(value - row[0]) / 16 for _, value, row in together(polls["91CD"], [polls["9012"]], window)]
        out.append(line("coolant_near_battery", "behaviour", data, ["91CD"], gaps, judged(gaps, 5, 5),
                        "raw 91CD minus raw 9012, in degrees (both in 1/16 degree with the same offset); `pass` = within 5 degrees"))

    if "9001" in polls and "9002" in polls:
        pairs = [((value - 300) / 100, row[0] / 100) for _, value, row in together(polls["9001"], [polls["9002"]], window / 2)]
        out.append(straight("soc_real_vs_user", data, ["9001", "9002"], pairs, "user % = slope x real % + intercept"))
    if "91C8" in polls and "9002" in polls:
        ratios = [value / 1000 / (row[0] / 100) for _, value, row in together(polls["91C8"], [polls["9002"]], window / 2) if row[0] >= 500]
        out.append(per_point("energy_per_point", data, ratios))
    if "9261" in polls and len(polls["9261"]) >= 3:
        series = polls["9261"]
        slopes = []
        for group in runs(series, 300):
            if group[-1][0] - group[0][0] >= 300:
                result = fit([moment / 60 for moment, _ in group], [value for _, value in group])
                if result:
                    slopes.append(result[0])
        whole = (series.values[-1] - series.values[0]) / ((series.times[-1] - series.times[0]) / 60)
        gaps = [slope - 1 for slope in slopes]
        verdict = "inconclusive" if not gaps else "pass" if max(abs(gap) for gap in gaps) <= 0.1 else "fail"
        out.append(line("minute_counter", "behaviour", data, ["9261"], gaps, verdict,
                        f"gain per minute minus 1, in each run of readings of 5 min or more ({len(slopes)} runs: "
                        f"{' '.join(str(rounded(slope)) for slope in slopes)}); from first to last reading: {rounded(whole)} per minute"))
    if all(did in polls for did in ("9245", "9284", "9005")):
        volts = Series([(moment, value / 10) for moment, value in polls["9005"]])
        ratios, wording = [], []
        for group in runs(polls["9284"], 120):
            start, end = group[0][0], group[-1][0]
            first, last = polls["9245"].near(start, window), polls["9245"].near(end, window)
            if end - start < 300 or first is None or last is None:
                continue
            amps = Series([(moment, -signed(value, 32) / 1000) for moment, value in group])
            out_kwh, in_kwh, _ = flows(volts, amps, start, end, reach=window)
            if out_kwh * 1000 >= 20:
                ratios.append((last - first) / (out_kwh * 1000))
                wording.append(f"{rounded((end - start) / 60)} min: 9245 rises by {last - first} Wh, integral out {rounded(out_kwh * 1000)} Wh "
                               f"(in {rounded(in_kwh * 1000)} Wh), ratio {rounded(ratios[-1])}")
        verdict = "inconclusive" if not ratios else "pass" if all(0.85 <= ratio <= 1.15 for ratio in ratios) else "fail"
        out.append(line("energy_out", "balance", data, ["9245", "9284", "9005"], [ratio - 1 for ratio in ratios], verdict,
                        "runs of readings of 5 min or more with at least 20 Wh out, current = -(signed raw 9284) / 1000 A, "
                        "voltage = raw 9005 / 10 V; " + ("; ".join(wording) or "none")))
    present = [did for did in BUSBAR_DIDS if did in polls]
    if present:
        high = {did: sum(1 for value in polls[did].values if value >= 0x8000) for did in present}
        ranges = {did: (min(signed(v, 16) for v in polls[did].values), max(signed(v, 16) for v in polls[did].values)) for did in present}
        out.append(line("busbar_signed", "description", data, present, (sum(len(polls[did]) for did in present), "", "", ""), "noted",
                        "readings at or above 0x8000, which are small negative values when read as signed: "
                        + ", ".join(f"{did} {high[did]}" for did in present) + "; range read as signed, in 1/1024 V: "
                        + ", ".join(f"{did} {ranges[did][0]} to {ranges[did][1]}" for did in present)))
    return out


def straight(check, data, dids, pairs, wording):
    """Describe a relation between two quantities by its best straight line. No verdict."""
    result = fit([pair[0] for pair in pairs], [pair[1] for pair in pairs]) if pairs else None
    if not result:
        return line(check, "description", data, dids, (len(pairs), "", "", ""), "noted", f"{wording}: too few points")
    slope, intercept, r, p90 = result
    return line(check, "description", data, dids, (len(pairs), "", p90, ""), "noted",
                f"{wording}: slope {rounded(slope, 6)}, intercept {rounded(intercept, 6)}, r {rounded(r, 5)}, "
                f"x from {rounded(min(pair[0] for pair in pairs), 5)} to {rounded(max(pair[0] for pair in pairs), 5)}; "
                "p90 is the 90th percentile of the residual")


def per_point(check, data, ratios):
    verdict = "inconclusive" if len(ratios) < 5 else "pass" if KWH_PER_POINT[0] <= statistics.median(ratios) <= KWH_PER_POINT[1] else "fail"
    return line(check, "balance", data, ["91C8", "9002"], ratios, verdict,
                f"91C8 in kWh divided by 9002 in points: {rounded(min(ratios)) if ratios else ''} to {rounded(max(ratios)) if ratios else ''}; "
                f"`pass` = median between {KWH_PER_POINT[0]} and {KWH_PER_POINT[1]} kWh per point (nominal 52 kWh: 0.52)")


# ---------------------------------------------------------------- Car Scanner recordings (decoded values)

def load_recording(path, lists):
    """{(ECU, DID): Series of decoded values} for the sensors that are the only one of their DID."""
    names = collections.defaultdict(set)
    points = collections.defaultdict(list)
    known = {}
    for sensors in lists.values():
        for name, sensor in sensors.items():
            known.setdefault(name, (sensor["target"], sensor["id"]))
    for moment, name, value, _ in inventory_recordings.read_recording(path):
        key = known.get(name)
        number = inventory_recordings.number(value)
        if key is None or number is None:
            continue
        names[key].add(name)
        points[key].append((moment, number))
    return {key: Series(values) for key, values in points.items() if len(names[key]) == 1}


def steady_pairs(variant, reference, reach=30, slack=2.0):
    """(reference, variant) pairs taken where the reference hardly moves around the variant's reading.

    The reference must have been read at most `reach` seconds before and after, and its two
    readings must agree within `slack` or 2 %. The pair holds their mean.
    """
    pairs = []
    for moment, value in variant:
        index = bisect.bisect_left(reference.times, moment)
        if index == 0 or index >= len(reference.times):
            continue
        t0, t1 = reference.times[index - 1], reference.times[index]
        a0, a1 = reference.values[index - 1], reference.values[index]
        if moment - t0 <= reach and t1 - moment <= reach and abs(a1 - a0) <= max(slack, 0.02 * max(abs(a0), abs(a1))):
            pairs.append(((a0 + a1) / 2, value))
    return pairs


def live_checks(name, rec):
    out = []

    def get(did, ecu="DB"):
        return rec.get((ecu, did))

    voltage, current, speed = get("9005"), get("9284"), get("01F0", "DA")

    if voltage and get("9006"):
        rows = [(moment, value, row) for moment, value, row in together(get("9006"), [voltage], 3)
                if not current or abs(current.near(moment, 4) or 0) <= 20]
        gaps = [row[0] - value for _, value, row in rows]
        seen = [value for _, value, _ in rows]
        out.append(line("pack_vs_sum_live", "balance", name, ["9005", "9006"], gaps, judged(gaps, 10, 0.4),
                        f"9005 minus 9006, in volts, at 20 A or less, while the voltage goes from "
                        f"{rounded(min(seen), 5) if seen else ''} to {rounded(max(seen), 5) if seen else ''}"))
    probes = [get(did) for did in PROBE_DIDS]
    if all(probes):
        for check, did, pick in (("probe_mean_live", "9012", statistics.fmean), ("probe_min_live", "9013", min),
                                 ("probe_max_live", "9014", max)):
            if get(did):
                rows = list(together(get(did), probes, 25))
                gaps = [value - pick(row) for _, value, row in rows]
                width = [max(row) - min(row) for _, _, row in rows]
                out.append(line(check, "balance", name, [did] + (PROBE_DIDS if check == "probe_mean_live" else []), gaps,
                                judged(gaps, 10, 0.25), f"{did} minus the {pick.__name__} of the 12 probes, in degrees; the probes "
                                f"are up to {rounded(max(width)) if width else ''} degrees apart"))

    # ---- state of charge
    user, real = get("9002"), get("9001")
    if real and user:
        pairs = [(value, row[0]) for _, value, row in together(real, [user], 3)]
        result = fit([pair[0] for pair in pairs], [pair[1] for pair in pairs]) if pairs else None
        span = max(pair[0] for pair in pairs) - min(pair[0] for pair in pairs) if pairs else 0
        if not result or span < 2:
            verdict = "inconclusive"
        else:
            verdict = "pass" if result[2] >= 0.99 and 0.8 <= result[0] <= 1.3 else "fail"
        out.append(line("soc_real_moves_with_user_live", "behaviour", name, ["9001"], (len(pairs), "", result[3] if result else "", ""),
                        verdict, "user % against real %: " + (f"slope {rounded(result[0], 5)}, intercept {rounded(result[1], 5)}, "
                        f"r {rounded(result[2], 5)}" if result else "too few points") + f", over {rounded(span)} points of real state of "
                        "charge; `pass` = r of 0.99 or more and slope between 0.8 and 1.3 over at least 2 points"))
    if real and get("91B9") and get("91BA"):
        rows = list(together(real, [get("91B9"), get("91BA")], 25))
        inside = sum(1 for _, value, row in rows if row[0] - 0.15 <= value <= row[1] + 0.15)
        verdict = "inconclusive" if len(rows) < 10 else "pass" if inside >= 0.9 * len(rows) else "fail"
        out.append(line("soc_bounds_live", "balance", name, ["9001", "91B9", "91BA"], (len(rows), "", "", ""), verdict,
                        f"9001 lies between 91B9 and 91BA (0.15 point of slack) in {inside} readings of {len(rows)}"))
    if get("F45B") and user:
        rows = list(together(get("F45B"), [user], 3))
        hits = sum(1 for _, value, row in rows if round(value * 2.55) == math.floor(math.floor(row[0]) * 2.55))
        plain = sum(1 for _, value, row in rows if round(value * 2.55) == math.floor(row[0] * 2.55))
        gaps = [value - row[0] for _, value, row in rows]
        verdict = "inconclusive" if len(rows) < 5 else "pass" if hits >= 0.95 * len(rows) else "fail"
        out.append(line("soc_obd_live", "balance", name, ["F45B", "9002"], gaps, verdict,
                        f"the byte of F45B equals floor(floor(9002) x 2.55) in {hits} pairs of {len(rows)} (floor(9002 x 2.55) in "
                        f"{plain}); {len(set(round(value * 2.55) for _, value, _ in rows))} distinct bytes; the columns give "
                        "F45B / 2.55 minus 9002, in points"))
    if get("01B9", "DA") and user:
        rows = list(together(get("01B9", "DA"), [user], 3))
        gaps = [value - row[0] for _, value, row in rows]
        close = sum(1 for gap in gaps if abs(gap) <= 0.6)
        exact = sum(1 for _, value, row in rows if value == math.floor(row[0] + 0.5))
        verdict = "inconclusive" if len(rows) < 10 else "pass" if close >= 0.95 * len(rows) else "fail"
        out.append(line("soc_display_live", "balance", name, ["9002"], gaps, verdict,
                        f"supervisor DA 01B9 (whole percent) minus 9002, in points: within 0.6 in {close} pairs of {len(rows)}, "
                        f"equal to 9002 rounded in {exact}"))
    energy = get("91C8")
    if energy and user:
        ratios = [value / 1000 / row[0] for _, value, row in together(energy, [user], 3) if row[0] >= 5]
        out.append(per_point("energy_per_point_live", name, ratios))

    # ---- energy
    counters = {did: get(did) for did in ("9245", "9243", "9247") if get(did) and len(get(did)) > 1}
    if voltage and current and "9245" in counters:
        start = max([series.times[0] for series in counters.values()] + [current.times[0]])
        end = min([series.times[-1] for series in counters.values()] + [current.times[-1]])
        out_kwh, in_kwh, gaps = flows(voltage, current, start, end)
        gain = {did: series.at(end) - series.at(start) for did, series in counters.items()}
        coverage = f"{rounded(gaps * 100, 3)} % of the time lies in gaps of more than 10 s between current readings"
        ratio = gain["9245"] / out_kwh if out_kwh > 0 else None
        out.append(line("energy_out_live", "balance", name, ["9245", "9284", "9005"], (len(current), "", "", ""),
                        "inconclusive" if out_kwh < 0.5 else within(ratio, 0.8, 1.3),
                        f"9245 rises by {rounded(gain['9245'])} kWh; voltage x current out integrates to {rounded(out_kwh)} kWh; "
                        f"ratio {rounded(ratio)}; {coverage}"))
        if "9247" in counters:
            # A recording of a drive may leave out 9243, which only rises during a charge at the plug.
            plug = gain.get("9243", 0.0)
            plug_text = (f"9243 rises by {rounded(plug)} kWh" if "9243" in counters
                         else "9243 is not read and taken as unchanged (true of a recording without a charge at the plug)")
            involved = [did for did in ("9245", "9243", "9247") if did in counters] + ["9284", "9005"]
            total = plug + gain["9247"]
            ratio = total / in_kwh if in_kwh > 0 else None
            out.append(line("energy_in_live", "balance", name, involved[1:], (len(current), "", "", ""),
                            "inconclusive" if in_kwh < 0.5 else within(ratio, 0.8, 1.3),
                            f"{plug_text} and 9247 by {rounded(gain['9247'])} kWh; "
                            f"voltage x current in integrates to {rounded(in_kwh)} kWh; ratio {rounded(ratio)}; {coverage}"))
            net_counters, net_integral = gain["9245"] - total, out_kwh - in_kwh
            ratio = net_counters / net_integral if net_integral else None

            def net_counter(moment):
                return counters["9245"].at(moment) - counters["9247"].at(moment) - (counters["9243"].at(moment) if "9243" in counters else 0.0)
            errors = slice_errors(voltage, current, net_counter, start, end)
            sampling = ""
            if len(errors) >= 5:
                deviation = statistics.pstdev(errors)
                sampling = (f"; by slices of 120 s the counters minus the integral give {rounded(statistics.fmean(errors) * 1000)} Wh on average, "
                            f"standard deviation {rounded(deviation * 1000)} Wh over {len(errors)} slices: about "
                            f"{rounded(deviation * math.sqrt(len(errors)))} kWh of sampling error on the whole recording if the slices err independently")
            out.append(line("energy_net_live", "balance", name, involved, (len(current), "", "", ""),
                            "inconclusive" if abs(net_integral) < 0.5 else within(ratio, 0.85, 1.15),
                            f"9245 - 9243 - 9247 changes by {rounded(net_counters)} kWh ({plug_text}); voltage x current integrates to "
                            f"{rounded(net_integral)} kWh net out; ratio {rounded(ratio)}; {coverage}{sampling}"))
            if user:
                points = user.at(end) - user.at(start)
                per = -net_counters / points if points else None
                verdict = "inconclusive" if abs(points) < 2 else within(per, *KWH_PER_POINT)
                out.append(line("soc_vs_energy_live", "balance", name, ["9002"] + involved[:-2], (len(user), "", "", ""), verdict,
                                f"9002 changes by {rounded(points)} points for {rounded(-net_counters)} kWh net into the battery: "
                                f"{rounded(per)} kWh per point; `pass` = between {KWH_PER_POINT[0]} and {KWH_PER_POINT[1]} "
                                "over at least 2 points (nominal 52 kWh: 0.52)"))
            if energy:
                change = (energy.at(end) - energy.at(start)) / 1000
                warm = get("9012")
                out.append(line("available_energy_live", "description", name, ["91C8"], (len(energy), "", "", ""), "noted",
                                f"91C8 changes by {rounded(change)} kWh for {rounded(-net_counters)} kWh net into the battery"
                                + (f" (ratio {rounded(change / -net_counters)})" if abs(net_counters) >= 0.3 else "")
                                + (f"; 9012 goes from {rounded(warm.values[0])} to {rounded(warm.values[-1])} degrees" if warm else "")))
    if speed:
        for did, expected in (("9243", "still"), ("9247", "moving")):
            series = get(did)
            if not series:
                continue
            rise = {"still": 0.0, "moving": 0.0}
            for (t0, a), (t1, b) in zip(series, list(series)[1:]):
                fastest = max(speed.between(t0 - 3, t1 + 3), default=None)
                if b > a and fastest is not None:
                    rise["moving" if fastest > 1 else "still"] += b - a
            total = rise["still"] + rise["moving"]
            verdict = "inconclusive" if total < 0.3 else "pass" if rise[expected] >= 0.95 * total else "fail"
            out.append(line("charge_or_regen_live", "behaviour", name, [did], (len(series), "", "", ""), verdict,
                            f"{did} rises by {rounded(rise['still'])} kWh at standstill and by {rounded(rise['moving'])} kWh while "
                            f"moving (speed from DA 01F0); `pass` = at least 95 % of the rise {'at standstill' if expected == 'still' else 'while moving'}"))

    # ---- current
    for did in ("9286", "900D"):
        if get(did) and current:
            pairs = [(amps, value) for amps, value in steady_pairs(get(did), current) if abs(amps) >= 5]
            ratios = sorted(value / amps for amps, value in pairs)
            middle = statistics.median(ratios) if ratios else None
            close = sum(1 for ratio in ratios if abs(ratio / middle - 1) <= 0.1) if ratios and middle else 0
            if len(pairs) < 10:
                verdict = "inconclusive"
            else:
                verdict = "pass" if 0.95 <= abs(middle) <= 1.05 and close >= 0.9 * len(ratios) else "fail"
            span = (min(amps for amps, _ in pairs), max(amps for amps, _ in pairs)) if pairs else ("", "")
            out.append(line("current_variant_live", "balance", name, [did], [ratio - middle for ratio in ratios] if ratios else (0, "", "", ""),
                            verdict, f"{did} divided by 9284, where 9284 is steady (two readings at most 30 s apart that agree within "
                            f"2 A or 2 %) and at 5 A or more: median {rounded(middle, 5)}, {close} pairs of {len(ratios)} within 10 % of "
                            f"it, 9284 from {rounded(span[0])} to {rounded(span[1])} A; the columns give the distance to the median; "
                            "`pass` = median of 0.95 to 1.05 either way, the sign says whether the two count the same way"))
    for did, check, way in (("9018", "charge_limit_live", -1), ("900E", "power_limit_live", -1), ("900F", "power_limit_live", 1)):
        if get(did) and voltage and current:
            rows = [(value, row[0] * row[1] * way / 1000) for _, value, row in together(get(did), [voltage, current], 3)]
            floor_kw = 20 if did == "9018" else 5
            active = [(limit, power) for limit, power in rows if power > floor_kw and limit]
            ratios = [power / limit for limit, power in active]
            under = sum(1 for ratio in ratios if ratio <= 1.03)
            if len(active) < 10:
                verdict = "inconclusive"
            elif under < 0.95 * len(active):
                verdict = "fail"
            else:
                verdict = "pass" if statistics.median(ratios) >= 0.9 else "inconclusive"
            direction = "charge" if way < 0 else "discharge"
            out.append(line(check, "behaviour", name, [did], ratios, verdict,
                            f"above {floor_kw} kW of {direction}, power <= {did} (3 % of slack) in {under} readings of {len(active)}; "
                            f"the columns give power / {did}; {did} goes from {rounded(min(get(did).values))} to "
                            f"{rounded(max(get(did).values))} kW; `pass` = never above and median of 0.9 or more (the limit is "
                            "what holds the power), `inconclusive` = never above but never close"))
    warm = get("9012")
    for did in ("91C6", "91C7"):
        if get(did) and warm:
            pairs = [(row[0], value) for _, value, row in together(get(did), [warm], 25)]
            result = fit([pair[0] for pair in pairs], [pair[1] for pair in pairs]) if pairs else None
            if result:
                span = max(pair[0] for pair in pairs) - min(pair[0] for pair in pairs)
                verdict = "inconclusive" if span < 5 or len(pairs) < 10 else "pass" if result[2] <= -0.8 else "fail"
                out.append(line("resistance_live", "behaviour", name, [did], (len(pairs), "", result[3], ""), verdict,
                                f"{did} against 9012: slope {rounded(result[0])} per degree, r {rounded(result[2])}, over "
                                f"{rounded(span)} degrees; `pass` = falls when the battery warms up"))
    if voltage and current and (get("91C6") or get("91C7")):
        points = [(moment, amps, voltage.near(moment, 1.5)) for moment, amps in current]
        points = [point for point in points if point[2] is not None]
        steps = [-(v1 - v0) / (a1 - a0) * 1000 for (t0, a0, v0), (t1, a1, v1) in zip(points, points[1:])
                 if t1 - t0 <= 4 and abs(a1 - a0) >= 40]
        for did in ("91C6", "91C7"):
            if get(did):
                ratio = statistics.median(steps) / statistics.median(get(did).values) if steps and statistics.median(get(did).values) else None
                verdict = "inconclusive" if len(steps) < 5 or ratio is None else within(ratio, 0.5, 2)
                out.append(line("resistance_scale_live", "balance", name, [did], steps, verdict,
                                f"the columns give -(voltage step) / (current step), in milliohms, over steps of 40 A or more in 4 s "
                                f"or less; {did} goes from {rounded(min(get(did).values))} to {rounded(max(get(did).values))}; "
                                f"ratio of the medians {rounded(ratio)}; `pass` = within a factor of 2"))

    # ---- other
    if get("925F") and get("F4A6", "DA"):
        gaps = [value - row[0] for _, value, row in together(get("925F"), [get("F4A6", "DA")], 25)]
        out.append(line("odometer_live", "balance", name, ["925F"], gaps, judged(gaps, 10, 0.15),
                        "925F minus the supervisor's odometer DA F4A6, in km (F4A6 has steps of 0.1 km)"))
    if get("91CF") and get("925F"):
        memory, odometer = get("91CF"), get("925F")
        lags = [row[0] - value for _, value, row in together(memory, [odometer], 30)]
        if lags:
            jumps = []
            for (t0, a), (t1, b) in zip(memory, list(memory)[1:]):
                if a != b:
                    fastest = max(speed.between(t0 - 3, t1 + 3), default=None) if speed else None
                    state = "" if fastest is None else " at standstill" if fastest <= 1 else " while moving"
                    jumps.append(f"{rounded(b - a)} km{state}")
            grid = all(abs(value * 32 - round(value * 32)) < 1e-6 for value in memory.values)
            out.append(line("pack_mileage_live", "description", name, ["91CF"], (len(lags), "", "", ""), "noted",
                            f"925F minus 91CF goes from {rounded(lags[0], 6)} to {rounded(lags[-1], 6)} km (least {rounded(min(lags), 6)}, "
                            f"most {rounded(max(lags), 6)}) while 925F gains {rounded(odometer.values[-1] - odometer.values[0])} km; "
                            f"91CF takes {len(set(memory.values))} values; steps: {', '.join(jumps) or 'none'}; "
                            f"every value is a multiple of 1/32 km: {'yes' if grid else 'no'}"))
    if get("9011") and get("0129", "DA"):
        pairs = [(row[0], value) for _, value, row in together(get("9011"), [get("0129", "DA")], 3)]
        result = fit([pair[0] for pair in pairs], [pair[1] for pair in pairs]) if pairs else None
        gaps = [low - high for high, low in pairs]
        span = max(pair[0] for pair in pairs) - min(pair[0] for pair in pairs) if pairs else 0
        if not result or len(pairs) < 10 or span < 0.5:
            verdict = "inconclusive"
        else:
            verdict = "pass" if result[2] >= 0.98 and statistics.median(abs(gap) for gap in gaps) <= 0.6 else "fail"
        ratios = [low / high for high, low in pairs if high]
        out.append(line("supply_12v_live", "balance", name, ["9011"], gaps, verdict,
                        "the columns give 9011 minus the supervisor's 12 V reading DA 0129, in volts; "
                        + (f"slope {rounded(result[0])}, r {rounded(result[2], 5)}, " if result else "")
                        + f"DA 0129 moves over {rounded(span)} V; median ratio {rounded(statistics.median(ratios)) if ratios else ''}; "
                        "`pass` = r of 0.98 or more and within 0.6 V"))
    if get("91CD") and warm:
        gaps = [value - row[0] for _, value, row in together(get("91CD"), [warm], 25)]
        signed_gaps = sorted(gaps)
        quiet = current is not None and max(abs(value) for value in current.values) < 30
        verdict = judged(gaps, 10, 5) if quiet else "noted"
        out.append(line("coolant_near_battery_live", "behaviour" if quiet else "description", name, ["91CD"], gaps, verdict,
                        f"91CD minus 9012, in degrees, from {rounded(signed_gaps[0]) if gaps else ''} to "
                        f"{rounded(signed_gaps[-1]) if gaps else ''}; judged only when the current stays under 30 A "
                        "(`pass` = within 5 degrees), described otherwise"))
    for did in ("9215", "9210"):
        series = get(did)
        if series and current:
            ends = []
            for (t0, a), (t1, b) in zip(series, list(series)[1:]):
                if b != a:
                    before, after = min(current.between(t0 - 60, t1), default=None), current.near(t1, 6)
                    ended = before is not None and after is not None and before < -3 and after > -1
                    ends.append((b - a, ended))
            if not ends:
                verdict, wording = "inconclusive", "does not change"
            else:
                verdict = "pass" if all(step == 1 and ended for step, ended in ends) else "fail"
                wording = "; ".join(f"changes by {rounded(step)} {'as a charge ends' if ended else 'away from the end of a charge'}"
                                    for step, ended in ends)
            out.append(line("charge_counter_live", "behaviour", name, [did], (len(series), "", "", ""), verdict,
                            f"{did} {wording}; `pass` = gains exactly 1 when the charging current stops (more than 3 A of charge "
                            "in the minute before, less than 1 A after)"))
    return out


# ---------------------------------------------------------------- output

def by_did(lines):
    table = collections.defaultdict(lambda: collections.defaultdict(list))
    for entry in lines:
        for did in entry["dids"].split():
            # One word per check and data set: the items are separated by spaces.
            table[did][entry["verdict"]].append(f"{entry['check']}[{entry['kind']}]@{entry['data'].replace(' ', '-')}")
    rows = []
    for did in sorted(table):
        rows.append({"did": did, "passed": " ".join(table[did]["pass"]), "failed": " ".join(table[did]["fail"]),
                     "inconclusive": " ".join(table[did]["inconclusive"]), "noted": " ".join(table[did]["noted"]),
                     "balance_passed": sum("[balance]" in item for item in table[did]["pass"]),
                     "behaviour_passed": sum("[behaviour]" in item for item in table[did]["pass"])})
    return rows


def run(readings, out_dir, recordings=None, list_dirs=(), skip_logs=()):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    lines = poll_checks(load_polls(readings, skip_logs=skip_logs)) if readings else []
    if recordings:
        lists = inventory_recordings.load_lists(list_dirs)
        for path in sorted(pathlib.Path(recordings).glob("*.csv")):
            rec = load_recording(path, lists)
            if any(ecu == "DB" for ecu, _ in rec):
                lines.extend(live_checks(path.name, rec))
    with open(out_dir / "bms-checks.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(lines)
    rows = by_did(lines)
    with open(out_dir / "bms-checks-by-did.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["did", "passed", "failed", "inconclusive", "noted", "balance_passed", "behaviour_passed"])
        writer.writeheader()
        writer.writerows(rows)
    return lines, rows


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on a made-up battery; every value is fictitious."""
    import json
    assert Series([(2, "b"), (1, "a")]).near(1.4, 1) == "a" and Series([(1, "a")]).near(5, 1) is None
    assert Series([(0, 10.0), (10, 20.0)]).at(4) == 14.0 and Series([(0, 1), (5, 2), (9, 3)]).between(1, 9) == [2, 3]
    assert spread([1, -3, 2])[:2] == (3, 2) and fit([0, 1, 2], [1, 3, 5])[:3] == (2.0, 1.0, 1.0)
    assert signed(0xFFFFFFFF, 32) == -1 and signed(0xFFFA, 16) == -6 and signed(5, 16) == 5
    steady = Series([(0, 100.0), (10, 100.0)])
    turning = Series([(0, 100.0), (10, -100.0)])           # one reading out, one in: each flow gets half of its own reading
    assert [round(x, 6) for x in flows(Series([(0, 360.0), (10, 360.0)]), steady, 0, 10)[:2]] == [0.1, 0.0]
    assert [round(x, 6) for x in flows(Series([(0, 360.0), (10, 360.0)]), turning, 0, 10)[:2]] == [0.05, 0.05]
    drained = slice_errors(Series([(0, 360.0), (400, 360.0)]), Series([(0, 100.0), (400, 100.0)]), lambda moment: 0.011 * moment, 0, 400)
    assert len(drained) == 3 and all(abs(error - 0.12) < 1e-9 for error in drained), drained
    assert steady_pairs(Series([(5, 7.0)]), steady) == [(100.0, 7.0)] and steady_pairs(Series([(5, 7.0)]), turning) == []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        rows = ["log,timestamp,utc,source,ecu,service,id,complete,payload"]

        def add(moment, did, value, width, source="1"):
            rows.append(f"poll,{moment},x,{source},DB,22,{did},yes,{value & (256 ** width - 1):0{2 * width}X}")
        spent = 0.0
        for cycle in range(12):
            start = 1000 + 30 * cycle
            base = 3000 + 5 * cycle                      # made-up cell level, in 1/1024 V
            cells = [base + (index % 7) for index in range(CELLS_IN_USE)]
            cells[0], cells[91] = base - 3, base + 9     # rank 0 is the lowest cell, rank 91 the highest
            for index, did in enumerate(CELL_DIDS):
                add(start + index * 0.2, did, cells[index] if index < CELLS_IN_USE else 0xFFFF, 2)
            add(start + 20, "9006", sum(cells), 4)
            add(start + 21, "9005", round(sum(cells) / 102.4), 2)
            add(start + 22, "9007", max(cells), 2)
            add(start + 22, "9009", min(cells), 2)
            add(start + 22, "9008", 91, 1)
            add(start + 22, "900A", 0, 1)
            probes = [900 + cycle + (3 if index == 4 else 0) - (2 if index == 6 else 0) for index in range(12)]
            for index, did in enumerate(PROBE_DIDS):
                add(start + 23 + index * 0.1, did, probes[index], 2)
            add(start + 25, "9012", int(statistics.fmean(probes)), 2)
            add(start + 25, "9013", min(probes), 2)
            add(start + 25, "9014", max(probes), 2)
            add(start + 25, "9242", 7, 1)                # the coldest probe is the seventh: rank counted from 1
            add(start + 25, "91CD", int(statistics.fmean(probes)) + 16, 2)
            add(start + 26, "9002", 5000 + 20 * cycle, 2)
            add(start + 26, "9001", 300 + 5200 + 19 * cycle, 2)
            add(start + 26, "91C8", 26000 + 104 * cycle, 3)
            add(start + 27, "9261", 1200 + cycle // 2, 3)
            add(start + 28, "9284", -1500, 4)            # 1.5 A out of the battery
            add(start + 28, "9245", 900000 + round(spent), 4)
            spent += round(sum(cells) / 102.4) / 10 * 1.5 * 30 / 3600
            add(start + 29, "9222", 4, 2)
            add(start + 29, "9224", -6, 2)
        add(999, "9006", 1, 4, source="3")              # a sweep reading: ignored
        (tmp / "readings.csv").write_text("\n".join(rows) + "\n")

        lists, recordings = tmp / "lists", tmp / "recordings"
        lists.mkdir()
        recordings.mkdir()
        battery = {"Pack": "9005", "Sum": "9006", "Amps": "9284", "Out": "9245", "In": "9243", "Regen": "9247",
                   "Real": "9001", "User": "9002", "Low": "91B9", "High": "91BA", "Limit": "9018", "Odo": "925F", "Mem": "91CF",
                   "Obd": "F45B", "Energy": "91C8", "Twin": "9286", "Can": "900D", "Rin": "91C6", "Rout": "91C7", "Warm": "9012",
                   "Cool": "91CD", "Low volts": "9011", "Partial": "9215", "Full": "9210", "Regen limit": "900E"}
        supervisor = {"Sup odo": "F4A6", "Sup soc": "01B9", "Sup speed": "01F0", "Sup volts": "0129"}
        (lists / "made-up.csp").write_text(json.dumps(
            [{"NM": name, "HDR": "DADBF1", "CMD": "22" + did, "FR": "A"} for name, did in battery.items()]
            + [{"NM": name, "HDR": "DADAF1", "CMD": "22" + did, "FR": "A"} for name, did in supervisor.items()]))
        text = ['"SECONDS";"PID";"VALUE";"UNITS";']
        done_out = done_regen = done_in = 0.0
        previous = None
        for step in range(400):                          # 150 steps of driving, 50 of regeneration, 180 of charge, 20 of rest
            moment = 100 + step * 2
            driving = 100.0 if (step // 25) % 2 else 50.0
            amps = driving if step < 150 else -40.0 if step < 200 else -100.0 if step < 380 else 0.0
            moving = step < 200
            volts = 350 + step * 0.05 - 0.08 * amps      # 80 milliohms
            power = volts * amps
            if previous is not None:                     # same rule as flows(): straight line, split at the sign change
                out_kwh, in_kwh, _ = flows(Series([(0, 1.0), (2, 1.0)]), Series([(0, previous), (2, power)]), 0, 2)
                done_out += out_kwh
                if moving:
                    done_regen += in_kwh
                else:
                    done_in += in_kwh
            previous = power
            user = 40 + (done_in + done_regen - done_out) / 0.52
            real = user * 0.95 + 4
            warm = 15 + step * 0.02
            charging = 200 <= step < 380
            for name, value in (("Pack", volts), ("Sum", volts + 0.05), ("Amps", amps), ("Out", 500 + done_out),
                                ("In", 400 + done_in), ("Regen", 30 + done_regen), ("Real", real), ("User", user),
                                ("Low", real - 0.5), ("High", real + 0.5), ("Limit", -power / 1000 * 1.01 if charging else 45.0),
                                ("Regen limit", 60.0), ("Odo", 1000 + min(step, 200) * 0.01), ("Mem", 900.0 if step < 300 else 912.0),
                                ("Obd", math.floor(math.floor(user) * 2.55) / 2.55), ("Energy", user * 520), ("Twin", amps),
                                ("Can", -amps), ("Rin", 90 - (warm - 15) * 1.5), ("Rout", 89 - (warm - 15) * 1.5), ("Warm", warm),
                                ("Cool", warm + 1), ("Low volts", 12.7 + 1.5 * charging), ("Partial", 7 if step < 381 else 8),
                                ("Full", 3), ("Sup odo", 1000 + min(step, 200) * 0.01), ("Sup soc", math.floor(user + 0.5)),
                                ("Sup speed", 50.0 if step < 150 else 30.0 if moving else 0.0), ("Sup volts", 13.0 + 1.5 * charging)):
                text.append(f'"{moment}";"{name}";"{value}";"";')
        (recordings / "made-up.csv").write_text("\n".join(text) + "\n")

        lines, rows = run(tmp / "readings.csv", tmp / "out", recordings, [lists])
        verdicts = {(entry["check"], entry["dids"].split()[0]): entry["verdict"] for entry in lines}
        details = {(entry["check"], entry["dids"].split()[0]): entry["detail"] for entry in lines}
        expected = {"pass": [("cells_sum", "9006"), ("pack_vs_sum", "9005"), ("cell_max", "9007"), ("cell_min", "9009"),
                             ("cell_inside_extremes", "9021"), ("cell_rank", "9008"), ("cell_rank", "900A"), ("unused_cells", "907F"),
                             ("probe_mean", "9012"), ("probe_min", "9013"), ("probe_max", "9014"), ("probe_inside_extremes", "9131"),
                             ("probe_rank", "9242"), ("coolant_near_battery", "91CD"), ("energy_per_point", "91C8"),
                             ("energy_out", "9245"), ("minute_counter", "9261"),
                             ("pack_vs_sum_live", "9005"), ("soc_real_moves_with_user_live", "9001"), ("soc_bounds_live", "9001"),
                             ("soc_obd_live", "F45B"), ("soc_display_live", "9002"), ("energy_per_point_live", "91C8"),
                             ("energy_out_live", "9245"), ("energy_in_live", "9243"), ("energy_net_live", "9245"),
                             ("soc_vs_energy_live", "9002"), ("charge_or_regen_live", "9243"), ("charge_or_regen_live", "9247"),
                             ("current_variant_live", "9286"), ("current_variant_live", "900D"), ("charge_limit_live", "9018"),
                             ("resistance_live", "91C6"), ("resistance_live", "91C7"), ("resistance_scale_live", "91C6"),
                             ("odometer_live", "925F"), ("supply_12v_live", "9011"), ("charge_counter_live", "9215")],
                    "noted": [("soc_real_vs_user", "9001"), ("busbar_signed", "9222"), ("available_energy_live", "91C8"),
                              ("pack_mileage_live", "91CF"), ("coolant_near_battery_live", "91CD")],
                    "inconclusive": [("power_limit_live", "900E"), ("charge_counter_live", "9210")]}
        for verdict, keys in expected.items():
            for key in keys:
                assert verdicts.get(key) == verdict, (key, verdicts.get(key), details.get(key))
        assert "rank counted from 0" in details[("cell_rank", "9008")] and "rank counted from 0" in details[("cell_rank", "900A")]
        assert "rank counted from 1" in details[("probe_rank", "9242")], details[("probe_rank", "9242")]
        assert "9224 12" in details[("busbar_signed", "9222")] and "median -1.0," in details[("current_variant_live", "900D")]
        assert "12.0 km at standstill" in details[("pack_mileage_live", "91CF")] and "multiple of 1/32 km: yes" in details[("pack_mileage_live", "91CF")]
        table = {row["did"]: row for row in rows}
        assert table["9021"]["balance_passed"] == 2 and table["9006"]["balance_passed"] == 3 and table["91CF"]["noted"]
        assert not any(row["failed"] for row in rows), [row for row in rows if row["failed"]]
        assert "cells_sum[balance]@timed-polls" in table["9021"]["passed"].split(), table["9021"]["passed"]
        assert table["9021"]["balance_passed"] == sum("[balance]" in item for item in table["9021"]["passed"].split())
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--readings", help="pelican_readings.csv written by pelican_dids.py --readings")
    parser.add_argument("--skip-log", nargs="*", default=[], metavar="LABEL", help="logs contained in another log")
    parser.add_argument("--recordings", help="folder of Car Scanner recordings (.csv)")
    parser.add_argument("--lists", nargs="*", default=[], metavar="DIR", help="folders of sensor lists (.csp)")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not args.out or not (args.readings or args.recordings):
        parser.error("--out and at least one of --readings and --recordings are required")
    lines, rows = run(args.readings, args.out, args.recordings, args.lists, args.skip_log)
    counts = collections.Counter(entry["verdict"] for entry in lines)
    print(f"{len(lines)} checks: " + ", ".join(f"{count} {verdict}" for verdict, count in sorted(counts.items()))
          + f"; {len(rows)} identifiers involved")


if __name__ == "__main__":
    main()
