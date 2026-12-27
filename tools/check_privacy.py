#!/usr/bin/env python3
"""Refuse text that identifies a car or carries values read on one.

This repository describes a model, not a vehicle (rule 1 of AGENTS.md).
The script reads files, staged changes or commits and reports what looks
like private data. It has two layers:

1. Built-in detectors, which need no private data: VIN-shaped words (plain,
   or as ASCII bytes written in hex), answers to the identifiers
   listed in PRIVATE_IDS (VIN, serial numbers, identification numbers of
   the battery, mileages, usage history), French registration plates, coordinates and e-mail addresses.
   Fault-code-shaped words and binary files are reported for review.
2. Private patterns, read from files kept OUTSIDE the repository
   (`--patterns`, or the environment variable R5_PRIVACY_PATTERNS): the
   VIN, serial numbers, the plate, names, places, and values read on the
   car. `--harvest` builds such a file from private tables.

Usage:

    python3 tools/check_privacy.py                    # every tracked file
    python3 tools/check_privacy.py PATH [PATH ...]    # these files or folders
    python3 tools/check_privacy.py --staged           # lines added by `git add`
    python3 tools/check_privacy.py --range main..HEAD # commits: messages and added lines
    python3 tools/check_privacy.py --rev REV          # every file of a revision
    python3 tools/check_privacy.py --self-test

    python3 tools/check_privacy.py --harvest --out <file outside the repository> \
        [--payloads CSV ...] [--numbers-from PATH ...] [--positions-from PATH ...]

Add `--patterns FILE` (repeatable) to any check. `--strict` also fails on
the findings marked "review". The text that matched is masked unless
`--show` is given, so that a report can be pasted without leaking.
Exit status: 0 nothing to refuse, 1 findings, 2 wrong usage.

Private patterns file: one entry per line, `kind label value`, `#` starts
a comment. The label is what a report prints instead of the value.

    text   name    Dupont           whole word, case ignored
    id     vin     VF1AAAAAAAAAAAAAA  case and separators ignored, also as ASCII bytes in hex
    hex    payload 0E74A1B2         bytes, in any hex spelling (spaces, 0x, case)
    number odo     12345.6          a number, with . or , and digit grouping
    weak   value   361.4            same, but only reported for review
    prefix place   12.345           a number that starts with these digits
    regex  note    <python regex>
    allow  docs/en/*.md 361.4       a reviewed coincidence: this text, in these files
    allow  * re:22[0-9a-f]{4}       same, for every text that matches a regex

Limits: this is a net, not a proof. A value that is short, rounded or
rewritten passes through, and a made-up example can equal a real reading
by chance. Read your diff as well.
Standard library only.
"""
import argparse
import csv
import fnmatch
import os
import pathlib
import re
import subprocess
import sys
import tempfile

# Addresses that are published on purpose.
PUBLIC_EMAILS = ("obdb@clutch.engineering", "support@clutch.engineering", "noreply@anthropic.com", "@users.noreply.github.com")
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
# The list applies to every ECU on purpose: masking too much is the safe side. Keep it in step with tools/analysis/pelican_dids.py.
PRIVATE_IDS = {"F190", "F802", "F18C", "F010", "FE08", "FE0A", "901B", "901C", "901D", "925E", "9282",
               "4B3A", "FD00", "FD01", "FD02", "FD03", "FD04",
               "0112", "F1F0", "0901", "F1F3", "1215", "1220", "1230", "1235", "1240",
               "FD10", "FD11", "FD12", "FD13", "FD14", "FD15", "FD16", "FD20",
               "91D1", "91D2", "91FF", "926E", "926F", "9270", "9271", "9272", "9273", "9274", "9275", "9276",
               "9277", "9278", "4BA0", "4BA1", "4BA2", "4BA3", "5070", "5071", "5072", "5073", "5074", "5075"}

VIN_WORD = re.compile(r"(?<![A-Za-z0-9])(?:[A-HJ-NPR-Z0-9]{17}|[a-hj-npr-z0-9]{17})(?![A-Za-z0-9])")
VIN_ANY = re.compile(r"[A-HJ-NPR-Z0-9]{17}")
PLATE = re.compile(r"(?<![A-Za-z0-9])[A-HJ-NP-TV-Z]{2}([- ]?)\d{3}\1[A-HJ-NP-TV-Z]{2}(?![A-Za-z0-9])"
                   r"|(?<![A-Za-z0-9-])[a-hj-np-tv-z]{2}-\d{3}-[a-hj-np-tv-z]{2}(?![A-Za-z0-9-])")  # lower case: hyphens only
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
COORD_KEY = re.compile(r"(?i)(?<![a-z])(?:lat|latitude|lon|lng|longitude|longtitude)(?![a-z])"
                       r"[^\d\n+-]{0,6}[-+]?\d{1,3}[.,]\d{3,}")
COORD_PAIR = re.compile(r"(?<![\w.,])[-+]?[1-9]\d?\.\d{4,}\s*[,;/ ]\s*[-+]?\d{1,3}\.\d{4,}(?!\w)"
                        r"|(?<![\w.,])[-+]?[1-9]\d?,\d{4,}\s*[;/ ]\s*[-+]?\d{1,3},\d{4,}(?!\w)")  # decimal comma
FAULT_CODE = re.compile(r"(?<![A-Za-z0-9])[PCBU][0-3][0-9A-F]{3}(?:-[0-9A-F]{2})?(?![A-Za-z0-9])")
HEX_TOKEN = r"(?<![0-9A-Za-z])(?:0[xX])?[0-9A-Fa-f]{2,}(?![0-9A-Za-z])"
HEX_RUN = re.compile(HEX_TOKEN + r"(?:[ \t]+" + HEX_TOKEN + r")*")
# Answers to these identifiers, recognised without knowing their value.
PRIVATE_ANSWER = re.compile(r"(?:490201|62(?:" + "|".join(sorted(PRIVATE_IDS - {"925E"})) + r"))[0-9A-F]{8}"
                            r"|62925E[0-9A-F]{6}")
NUMBER = re.compile(r"(?<![\w.,])(\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?:([.,])(\d+))?")
FIELD = re.compile(r"[-+]?(\d+)(?:\.(\d+))?")
HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
HEX_ONLY = re.compile(r"(?:[0-9A-Fa-f]{2})+")
MIN_HEX = 8  # shortest private payload, in hex digits


class Finding:
    def __init__(self, where, line, kind, label, text, review=False):
        self.where, self.line, self.kind, self.label = where, line, kind, label
        self.text, self.review = text, review

    def render(self, show):
        text = self.text if show else mask(self.text)
        level = "review" if self.review else "REFUSED"
        return f"{self.where}:{self.line}: {level}: {self.kind} [{self.label}] {text}"


def mask(text):
    text = text.strip()
    return f"{text[:2]}...({len(text)} characters)"


def squeeze(text):
    return re.sub(r"\s+", "", text).lower()


def canonical(whole, fraction):
    """Return the plain decimal spelling of a number and its count of significant digits."""
    whole = re.sub(r"\D", "", whole).lstrip("0")
    fraction = (fraction or "").rstrip("0")
    digits = len(whole) + (len(fraction) if whole else len(fraction.lstrip("0")))
    return (whole or "0") + ("." + fraction if fraction else ""), digits


def numbers(text, strict=False, fields=True):
    """Yield (written, canonical spellings, significant digits) for each number of a line."""
    for match in NUMBER.finditer(text):
        after = text[match.end():match.end() + 2]
        if re.match(r"[.,]\d", after) or (strict and re.match(r"\w", after)):
            continue  # version, date, address, or a word that starts with digits
        whole, separator, fraction = match.groups()
        if not fraction and re.match(r"[A-Fa-f]", after):
            continue  # hex identifier such as 22039C
        plain, digits = canonical(whole, fraction)
        spellings = [plain]
        if separator == "," and fraction and len(fraction) == 3:
            spellings.append(canonical(whole + fraction, "")[0])  # 1,234 read as 1234
        yield match.group(0), spellings, digits
    if fields and re.search(r"[,;|\t]", text):  # table row: a field that is a number, whatever precedes it
        for field in re.split(r"[,;|\t]", text):
            match = FIELD.fullmatch(field.strip().strip("\"'` "))
            if match:
                plain, digits = canonical(match.group(1), match.group(2))
                yield match.group(0), [plain], digits


def plain_numbers(text):
    """Return the plain spellings of a text that is one number, so that 65 535 equals 65535.0."""
    found = list(numbers(text.strip(), strict=True, fields=False))
    return set(found[0][1]) if len(found) == 1 and found[0][0] == text.strip() else set()


def hex_runs(text):
    """Yield every run of hex digits of a line, separators removed."""
    for match in HEX_RUN.finditer(text):
        run = re.sub(r"0[xX]|[ \t]", "", match.group(0)).upper()
        if len(run) >= MIN_HEX:
            yield run


def looks_like_vin(word):
    return sum(c.isdigit() for c in word) >= 3 and any(c.isalpha() for c in word)


class Patterns:
    """Private patterns and reviewed exceptions."""

    def __init__(self):
        self.texts, self.ids, self.regexes = {}, [], []
        self.hexes, self.numbers, self.prefixes, self.allowed = {}, {}, {}, []
        self.text_regex = None
        self.count = 0

    def load(self, path):
        for number, line in enumerate(pathlib.Path(path).read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 2)
            if len(parts) < 3:
                raise SystemExit(f"{path}:{number}: expected `kind label value`")
            self.add(*parts, origin=f"{path}:{number}")
        return self

    def add(self, kind, label, value, origin=""):
        self.count += 1
        if kind == "text":
            self.texts[value.lower()] = label
            self.text_regex = None
        elif kind == "id":
            plain = re.sub(r"[\s._-]", "", value)
            if len(plain) < 4:
                raise SystemExit(f"{origin}: an id needs at least 4 characters")
            self.ids.append((re.compile(r"[\s._-]?".join(map(re.escape, plain)), re.I), label))
            self.add_hex(plain.upper().encode("ascii", "ignore").hex().upper(), label)
        elif kind == "hex":
            plain = re.sub(r"0[xX]|[\s,]", "", value).upper()
            if not HEX_ONLY.fullmatch(plain) or len(plain) < MIN_HEX:
                raise SystemExit(f"{origin}: a hex pattern needs at least {MIN_HEX // 2} whole bytes")
            self.add_hex(plain, label)
        elif kind in ("number", "weak"):
            found = list(numbers(value.strip(), strict=True, fields=False))
            if len(found) != 1 or found[0][0] != value.strip():
                raise SystemExit(f"{origin}: not a number: {value}")
            self.numbers[found[0][1][0]] = (label, kind == "weak")
        elif kind == "prefix":
            self.prefixes.setdefault(len(value), {})[value.replace(",", ".")] = label
        elif kind == "regex":
            self.regexes.append((re.compile(value), label))
        elif kind == "allow":
            if value.startswith("re:"):
                self.allowed.append((label, re.compile(value[3:], re.I)))
            else:
                self.allowed.append((label, {squeeze(value)} | plain_numbers(value)))
        else:
            raise SystemExit(f"{origin}: unknown kind `{kind}`")

    def add_hex(self, plain, label):
        if len(plain) >= MIN_HEX:
            self.hexes.setdefault(plain[:MIN_HEX], []).append((plain, label))

    def is_allowed(self, where, text):
        spellings = {squeeze(text)} | plain_numbers(text)
        for glob, allowed in self.allowed:
            if not fnmatch.fnmatch(where, glob):
                continue
            if isinstance(allowed, set) and spellings & allowed:
                return True
            if not isinstance(allowed, set) and allowed.fullmatch(squeeze(text)):
                return True
        return False

    def scan(self, line, runs):
        if self.texts:
            if self.text_regex is None:
                words = "|".join(sorted(map(re.escape, self.texts), key=len, reverse=True))
                self.text_regex = re.compile(r"(?<![^\W_])(?:" + words + r")(?![^\W_])", re.I)
            for match in self.text_regex.finditer(line):
                yield "private text", self.texts[match.group(0).lower()], match.group(0), False
        for regex, label in self.ids:
            for match in regex.finditer(line):
                yield "private identifier", label, match.group(0), False
        for regex, label in self.regexes:
            for match in regex.finditer(line):
                yield "private pattern", label, match.group(0), False
        if self.hexes:
            for run in runs:
                for start in range(len(run) - MIN_HEX + 1):
                    for plain, label in self.hexes.get(run[start:start + MIN_HEX], ()):
                        if run.startswith(plain, start):
                            yield "private bytes", label, plain, False
        if self.numbers or self.prefixes:
            for written, spellings, _ in numbers(line):
                for spelling in spellings:
                    if spelling in self.numbers:
                        label, weak = self.numbers[spelling]
                        yield "private value", label, written, weak
                dotted = re.sub(r"[ \u00a0\u202f]", "", written).replace(",", ".")
                for length, table in self.prefixes.items():
                    if dotted[:length] in table and len(dotted) >= length:
                        yield "private value", table[dotted[:length]], written, False


def builtin(line, runs):
    """Yield (kind, label, text, review) for what a line shows without any private knowledge."""
    for match in VIN_WORD.finditer(line):
        if looks_like_vin(match.group(0)):
            yield "VIN-shaped word", "vin", match.group(0), False
    for match in PLATE.finditer(line):
        yield "registration plate", "plate", match.group(0), False
    for match in EMAIL.finditer(line):
        if not match.group(0).lower().endswith(PUBLIC_EMAILS):
            yield "e-mail address", "email", match.group(0), False
    for regex in (COORD_KEY, COORD_PAIR):
        for match in regex.finditer(line):
            yield "coordinates", "position", match.group(0), False
    for match in FAULT_CODE.finditer(line):
        yield "fault-code-shaped word", "dtc", match.group(0), True
    for run in runs:
        for match in PRIVATE_ANSWER.finditer(run):
            yield "answer to a private identifier", "answer", match.group(0), False
        for offset in (0, 1):
            pairs = run[offset:len(run) - (len(run) - offset) % 2]
            decoded = bytes.fromhex(pairs).decode("latin-1")
            for match in VIN_ANY.finditer(decoded):
                if looks_like_vin(match.group(0)):
                    yield "VIN-shaped bytes", "vin", match.group(0).encode().hex().upper(), False


def scan_lines(where, lines, patterns, prefix=""):
    """Yield the findings of numbered lines `(number, text)` of the file `where`."""
    for number, line in lines:
        runs = list(hex_runs(line))
        seen = set()
        sources = [builtin(line, runs)] + ([patterns.scan(line, runs)] if patterns else [])
        for source in sources:
            for kind, label, text, review in source:
                if (kind, label, text) in seen or (patterns and patterns.is_allowed(where, text)):
                    continue
                seen.add((kind, label, text))
                yield Finding(prefix + where, number, kind, label, text, review)


def scan_bytes(where, data, patterns):
    if b"\0" in data:
        yield Finding(where, 0, "binary file", "binary", "not read: check it by hand", True)
        return
    text = data.decode("utf-8", "replace")
    yield from scan_lines(where, enumerate(text.splitlines(), 1), patterns)


def git(*arguments, cwd=None):
    done = subprocess.run(["git", *arguments], cwd=cwd, capture_output=True)
    if done.returncode:
        raise SystemExit(f"git {' '.join(arguments)}: {done.stderr.decode(errors='replace').strip()}")
    return done.stdout


def added_lines(diff):
    """Yield (path, [(line number, text), ...] or None for a binary file) from a unified diff."""
    path, lines, number, removed, added = None, [], 0, 0, 0
    for line in diff.decode("utf-8", "replace").splitlines():
        if removed or added:  # inside a hunk: its lines are content, whatever they look like
            if line.startswith("+"):
                lines.append((number, line[1:]))
                number, added = number + 1, added - 1
            elif line.startswith("-"):
                removed -= 1
            continue
        hunk = HUNK.match(line)
        if hunk:
            removed, number, added = int(hunk.group(1) or 1), int(hunk.group(2)), int(hunk.group(3) or 1)
        elif line.startswith("+++ "):
            if path is not None:
                yield path, lines
            path = None if line[4:] == "/dev/null" else line[4:].removeprefix("b/")
            lines = []
        elif line.startswith("Binary files ") and line.endswith(" differ"):
            if path is not None:
                yield path, lines
            path = None
            yield line[13:-7].rsplit(" and ", 1)[-1].removeprefix("b/"), None
    if path is not None:
        yield path, lines


def scan_diff(prefix, diff, patterns):
    for path, lines in added_lines(diff):
        if lines is None:
            yield Finding(prefix + path, 0, "binary file", "binary", "not read: check it by hand", True)
        else:
            yield from scan_lines(path, lines, patterns, prefix)


def check(args, patterns):
    findings, scanned = [], 0
    if args.staged:
        findings += scan_diff("", git("diff", "--cached", "-U0", "--no-color", "--no-ext-diff"), patterns)
        scanned = "staged changes"
    elif args.range:
        commits = git("rev-list", "--reverse", args.range).decode().split()
        for commit in commits:
            short = commit[:7]
            message = git("log", "-1", "--format=%B", commit).decode("utf-8", "replace")
            findings += scan_lines("message", enumerate(message.splitlines(), 1), patterns, short + ":")
            diff = git("show", "--format=", "-U0", "--no-color", "--no-ext-diff", commit)
            findings += scan_diff(short + ":", diff, patterns)
        scanned = f"{len(commits)} commit(s)"
    elif args.rev:
        names = [n for n in git("ls-tree", "-r", "-z", "--name-only", args.rev).decode().split("\0") if n]
        for name in names:
            findings += scan_bytes(name, git("show", f"{args.rev}:{name}"), patterns)
        scanned = f"{len(names)} file(s) of {args.rev}"
    else:
        if args.paths:
            files = []
            for path in map(pathlib.Path, args.paths):
                files += sorted(p for p in path.rglob("*") if p.is_file() and ".git" not in p.parts) \
                    if path.is_dir() else [path]
        else:
            files = [pathlib.Path(n) for n in git("ls-files", "-z").decode().split("\0") if n]
        for path in files:
            findings += scan_bytes(str(path), path.read_bytes(), patterns)
        scanned = f"{len(files)} file(s)"
    refused = [f for f in findings if not f.review]
    for finding in findings:
        print(finding.render(args.show))
    layer = f"{patterns.count} private pattern(s)" if patterns else "built-in detectors only, no private patterns"
    print(f"{scanned} read with {layer}: {len(refused)} refused, {len(findings) - len(refused)} to review")
    return 1 if refused or (args.strict and findings) else 0


def refuse_git_tree(folder):
    done = subprocess.run(["git", "-C", str(folder), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: private patterns stay outside the repository")


def delimiter(header):
    return ";" if header.count(";") > header.count(",") else ","


def harvest_payloads(path, private_ids, add):
    """Turn the payloads of a table (`pelican_dids.py --show-private`) into patterns."""
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            payload = (row.get("payload") or "").upper()
            if not HEX_ONLY.fullmatch(payload):
                continue
            data = bytes.fromhex(payload)
            ident, service = row.get("id", ""), row.get("service", "")
            label = f"{row.get('ecu', '')}/{service}{ident}"
            private = ident in private_ids or (service == "09" and ident == "02")
            if private:
                for word in re.findall(r"[A-Za-z0-9]{6,}", data.decode("latin-1")):
                    pieces = [("", word)]
                    if len(word) >= 12:  # a fragment identifies too: both ends, eight characters
                        pieces += [("-part", word[:8]), ("-part", word[-8:]), ("-part", word[-6:])]
                    for suffix, piece in pieces:
                        if len(set(piece)) >= 3:  # filler characters at the end of a number identify nothing
                            add("id", label + suffix, piece)
            size, distinct = (4, 3) if private else (8, 4)
            if len(data) >= 4 and len(set(data)) >= 3:
                add("hex", label, payload)
            elif private and len(data) == 3 and len(set(data)) == 3 and data[1] - data[0] != data[2] - data[1]:
                # too short for a hex pattern: the same three bytes, as one word or spaced
                pairs = [payload[i:i + 2] for i in (0, 2, 4)]
                add("regex", label, r"(?i)(?<![0-9a-f])(?:0x)?" + r"\s?".join(pairs) + r"(?![0-9a-f])")
            for start in range(len(data) - size + 1):
                window = data[start:start + size]
                steps = {b - a for a, b in zip(window, window[1:])}
                if len(data) > size and len(set(window)) >= distinct and len(steps) > 1:
                    add("hex", label, window.hex().upper())


def harvest_numbers(path, strong, weak, add):
    """Collect the numbers written in a private text or table."""
    for line in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        for written, spellings, digits in numbers(line, strict=True):
            plain = spellings[0]
            if digits >= strong:
                add("number", "value", plain)
            elif digits >= weak and "." in plain:
                add("weak", "value", plain)


def harvest_positions(path, add):
    """Collect positions (three decimals) and place names from the columns of a table."""
    with open(path, newline="", encoding="utf-8", errors="replace") as handle:
        header = handle.readline()
        handle.seek(0)
        reader = csv.reader(handle, delimiter=delimiter(header))
        names = [name.strip().lower() for name in next(reader, [])]
        where = [i for i, n in enumerate(names) if "latitude" in n or "longitude" in n or "longtitude" in n]
        places = [i for i, n in enumerate(names) if "locality" in n or "admin_area" in n]
        for row in reader:
            for i in where:
                match = re.fullmatch(r"\s*([-+]?\d{1,3})[.,](\d{3})\d*\s*", row[i]) if i < len(row) else None
                if match and int(match.group(1) + match.group(2)) != 0:
                    add("prefix", "position", match.group(1).lstrip("+") + "." + match.group(2))
            for i in places:
                if i < len(row) and len(row[i].strip()) >= 3:
                    add("text", "place", row[i].strip())


def expand(paths):
    for path in map(pathlib.Path, paths):
        if path.is_dir():
            yield from sorted(p for p in path.rglob("*") if p.is_file())
        else:
            yield path


def harvest(args):
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    refuse_git_tree(out.parent)
    entries, counts = {}, {}

    def add(kind, label, value):
        if (kind, value) not in entries:
            entries[(kind, value)] = label
            counts[kind] = counts.get(kind, 0) + 1

    private_ids = PRIVATE_IDS | {i.upper() for i in args.private_id}
    for path in args.payloads:
        harvest_payloads(path, private_ids, add)
    for path in expand(args.numbers_from):
        harvest_numbers(path, args.strong_digits, args.weak_digits, add)
    for path in expand(args.positions_from):
        harvest_positions(path, add)
    for (kind, value) in [key for key in entries if key[0] == "weak"]:
        if ("number", value) in entries:
            del entries[(kind, value)]
            counts["weak"] -= 1
    with open(out, "w", encoding="utf-8") as handle:
        handle.write("# Private patterns written by check_privacy.py --harvest. Never commit this file.\n")
        for (kind, value), label in sorted(entries.items()):
            handle.write(f"{kind} {label} {value}\n")
    print("written:", ", ".join(f"{count} {kind}" for kind, count in sorted(counts.items())) or "nothing")


def self_test():
    """Plant made-up private data and check that each piece is found. Nothing here is real."""
    vin = "VF1" + "AZERTY" + "UP" + "123456"          # assembled so that this file stays clean
    plate = "AB" + "-123-" + "CD"
    mail = "someone" + "@" + "example.org"
    north, east = "12." + "34567", "98." + "76543"
    patterns = Patterns()
    for entry in (("text", "name", "Dupont"), ("id", "serial", "S1234-5678"), ("hex", "payload", "0E 74 A1 B2"),
                  ("number", "odo", "12345.6"), ("weak", "value", "361.4"), ("prefix", "place", "12.345"),
                  ("regex", "note", r"borne n. ?\d+"), ("allow", "docs/*", "12 345,6")):
        patterns.add(*entry)
    planted = {
        f"VIN {vin} read": "vin", f"bytes 62 F1 90 {vin.encode().hex()}": "answer",
        "battery 62 90 1B " + "00 11 22 33": "answer", "62925E" + "0A1B3D": "answer",
        "thermal 62 FE 08 " + "00 11 22 33": "answer", "62FD02" + "A0B1C2D3": "answer",
        "gateway 62 F1 F0 " + "00 11 22 33": "answer", "620112" + "0A1B3D4E": "answer", "62F010" + "0A1B3D4E": "answer",
        f"vin {vin.lower()} read": "vin", f"plate {plate.lower()} ": "plate",
        f"at {north} ; {east} today".replace(".", ","): "position",
        f"plate {plate}": "plate", f"write to {mail}": "email",
        f"lat {north}, lon {east}": "position", f"at {north}, {east} today": "position",
        "code " + "P0" + "A1F stored": "dtc", "owner: M. DUPONT": "name", "serial s12345678": "serial",
        "0x0E74A1B2 -> 12 V": "payload", "read 62 90 05 0e 74 a1 b2": "payload",
        "odometer 12 345,6 km": "odo", "pack at 361,40 V": "value", "parked at 12.3459": "place",
        "charged at borne n 7": "note", "a,12345.6,b": "odo", '"x";"12345,6";"y"': "odo",
        "after 12345.6km": "odo",
    }
    for line, label in planted.items():
        found = {f.label for f in scan_lines("notes.md", [(1, line)], patterns)}
        assert label in found, (line, found)
    clean = ["raw x 0.0009765625 [V], example 0x0E10 -> 360 V", "`DB` `9005`, part 296054290R, 18DADBF1",
             "contact support@clutch.engineering", "21,3456, 87,1654 and 1,2345 ; 6", "to 100 km, de 200 ms, ab 123 cd", "pack at 361.5 V after 12 345 km", "see 7F 22 78 and v5.2.2",
             "Dupontel is not Dupont" + "s", "92 cells, 52 kWh, 4294967295, 2 761 identifiers",
             '"CMD":"12345' + '6C", 0x12345' + "6E"]
    for line in clean:
        found = [f.render(True) for f in scan_lines("notes.md", [(1, line)], patterns)]
        assert not found, found
    assert not list(scan_lines("docs/a.md", [(1, "odometer 12 345,6 km")], patterns))  # reviewed exception
    patterns.add("allow", "lists/*", "re:0e74[0-9a-f]{4}")
    assert [f.label for f in scan_lines("lists/a.csp", [(1, "0x0E74A1B2 and 12345.60")], patterns)] == ["odo"]
    weak = list(scan_lines("x", [(1, "361.4 V")], patterns))
    assert len(weak) == 1 and weak[0].review and vin not in weak[0].render(False)
    diff = (b"diff --git a/a.md b/a.md\n--- a/a.md\n+++ b/a.md\n@@ -3 +3,3 @@\n--- old\n+++ b/fake.md\n+fine\n"
            + b"+plate " + plate.encode() + b"\n@@ -9,0 +12 @@\n+owner Dupont\n"
            + b"diff --git a/p.png b/p.png\nBinary files /dev/null and b/p.png differ\n")
    found = [(f.where, f.line, f.label) for f in scan_diff("abc1234:", diff, patterns)]
    expected = [("abc1234:a.md", 5, "plate"), ("abc1234:a.md", 12, "name"), ("abc1234:p.png", 0, "binary")]
    assert found == expected, found
    diff = b"+++ b/docs/a.md\n@@ -0,0 +1 @@\n+odometer 12 345,6 km\n"
    assert not list(scan_diff("abc1234:", diff, patterns))  # exceptions follow the path, not the commit
    assert [f.label for f in scan_bytes("x.bin", b"\0\1", None)] == ["binary"]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "dids.csv").write_text(
            "ecu,service,id,payload\nDA,22,F190," + vin.encode().hex() + "\nDB,22,9021,0F9A0F9B0F990F9C0F9A\n"
            "DB,22,9005,0E74\nDA,22,F4A6,0001E240\nDA,22,0001,00000001\nDB,22,F010,AA0102030405\n"
            "DB,22,925E,0A1B3D\nDC,22,925E,0A1B\nDB,22,901D,010203\n"
            "DB,22,901B," + ("PACK12345" + "F" * 7).encode().hex() + "\n")
        (tmp / "notes.md").write_text("Odometer 12 345,6 km on the 3.2.1 build, 61,37 % then 80 %, DID 9005.\n")
        (tmp / "table.csv").write_text("sensor,readings,min,max\nspeed,12,0,45.67\ntrip,3,98765,98765.4\n")
        (tmp / "trip.csv").write_text(f'"SECONDS";"LATITUDE";"LONGTITUDE"\n"1";"{north}";"{east}"\n'.replace(".", ","))
        arguments = argparse.Namespace(out=str(tmp / "p" / "auto.txt"), payloads=[tmp / "dids.csv"], private_id=[],
                                       numbers_from=[tmp / "notes.md", tmp / "table.csv"], positions_from=[tmp / "trip.csv"],
                                       strong_digits=5, weak_digits=4)
        harvest(arguments)
        written = (tmp / "p" / "auto.txt").read_text().splitlines()[1:]
        expected = {f"id DA/22F190 {vin}", f"id DA/22F190-part {vin[-8:]}", f"id DA/22F190-part {vin[:8]}", "hex DB/229021 0F9A0F9B0F990F9C0F9A",
                    "hex DB/229021 9A0F9B0F990F9C0F", "hex DA/22F4A6 0001E240", "number value 12345.6",
                    "weak value 61.37", "prefix position 12.345", "prefix position 98.765", "number value 98765",
                    "number value 98765.4", "weak value 45.67"}
        assert expected <= set(written), sorted(expected - set(written))
        assert "hex DB/22F010 AA010203" in written and "hex DB/22F010 01020304" not in written, written
        assert not any(line.endswith((" 0E74", " 00000001", " 9005", " 80", " 3.2.1")) for line in written), written
        assert "id DB/22901B PACK12345" + "F" * 7 in written and "id DB/22901B-part PACK1234" in written, written
        assert not any(line.endswith("F" * 6) and "-part " in line for line in written), written  # filler: no fragment
        short = [line for line in written if line.startswith("regex ")]
        assert len(short) == 1 and short[0].startswith("regex DB/22925E "), short  # not two bytes, not 01 02 03
        harvested = Patterns().load(tmp / "p" / "auto.txt")
        for line in (f"vin {vin[:6]} {vin[6:]}", "tail " + vin[-6:], "9a 0f 9b 0f 99 0f 9c 0f", "12345,60 km", "98.7654",
                     "id 0a 1b 3d", "0x0A1B3D"):
            assert list(scan_lines("x", [(1, line)], harvested)), line
        assert not list(scan_lines("x", [(1, "0x0E74 -> 370 V, 80 %, `9005`, 2.3 A, 0A1B3D4E, 0A1B")], harvested))
        assert not list(scan_lines("x", [(1, "mask 0x" + "F" * 8 + ", empty slot " + "F" * 6)], harvested))
        assert list(scan_lines("x", [(1, "pack1234 fitted")], harvested))
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("paths", nargs="*", help="files or folders to read (default: every tracked file)")
    parser.add_argument("--patterns", action="append", default=[], metavar="FILE",
                        help="private patterns file, outside the repository (repeatable)")
    parser.add_argument("--staged", action="store_true", help="read the lines added by the staged changes")
    parser.add_argument("--range", metavar="A..B", help="read the messages and added lines of these commits")
    parser.add_argument("--rev", help="read every file of this revision")
    parser.add_argument("--strict", action="store_true", help="also fail on findings to review")
    parser.add_argument("--show", action="store_true", help="print the text that matched (private)")
    parser.add_argument("--self-test", action="store_true", help="run on made-up data and exit")
    parser.add_argument("--harvest", action="store_true", help="write a private patterns file to --out")
    parser.add_argument("--out", help="with --harvest: file to write, outside the repository")
    parser.add_argument("--payloads", nargs="+", default=[], metavar="CSV",
                        help="with --harvest: tables with a `payload` column (pelican_dids.py --show-private)")
    parser.add_argument("--private-id", action="append", default=[], metavar="DID",
                        help="with --harvest: one more identifier that returns a serial number")
    parser.add_argument("--numbers-from", nargs="+", default=[], metavar="PATH",
                        help="with --harvest: private notes and tables whose numbers are values read on the car")
    parser.add_argument("--positions-from", nargs="+", default=[], metavar="PATH",
                        help="with --harvest: tables with latitude, longitude or locality columns")
    parser.add_argument("--strong-digits", type=int, default=5, help="digits that make a number refused (default 5)")
    parser.add_argument("--weak-digits", type=int, default=4,
                        help="digits that make a decimal number reported for review (default 4)")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.harvest:
        if not args.out:
            parser.error("--harvest needs --out")
        return harvest(args)
    if sum(map(bool, (args.staged, args.range, args.rev, args.paths))) > 1:
        parser.error("choose one of: paths, --staged, --range, --rev")
    files = args.patterns or [p for p in os.environ.get("R5_PRIVACY_PATTERNS", "").split(os.pathsep) if p]
    patterns = None
    if files:
        patterns = Patterns()
        for path in files:
            patterns.load(path)
    sys.exit(check(args, patterns))


if __name__ == "__main__":
    main()
