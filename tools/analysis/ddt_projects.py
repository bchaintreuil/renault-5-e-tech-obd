#!/usr/bin/env python3
"""Read the addressing plan of one vehicle project in ddt4all's `projects.json`.

ddt4all publishes one table per vehicle project: for each diagnostic address,
the name of the function expected there and the CAN identifiers used to talk
to it (11-bit pair, 29-bit pair, DoIP logical address). It does not publish
the ECU definition files themselves (the lists of requests and DIDs): those
come from a database the user must supply. So this script answers "which
ECUs does the plan reserve, and under which name", never "what does a DID
mean".

It writes two tables:

    ddt4all.csv           one line per address of the project, and one line per
                          ECU of the inventory that the plan does not hold
    ddt4all-projects.csv  one line per project of the file: how many entries,
                          and which other projects have exactly the same plan
                          (the same platform, as far as the file tells)

Columns of the first table:

    address            diagnostic address (function address), as written in the file
    name, description  what ddt4all calls the function
    request_11bit, response_11bit, request_29bit, response_29bit, doip
    generic            `same` when the generic table (`All`) has the same entry,
                       `differs`, or `project only`
    answered           request identifier of the ECU of the inventory that sits
                       there (`--ecus`), empty when nothing answered on the car
    match              how the line was paired: `request and response`,
                       `request only` (the plan gives another response
                       identifier), or `not in the plan`

A plan says what is reserved, not what is fitted: an entry without an ECU
that answered proves nothing, and two functions can share one pair of
identifiers.

Usage:

    python3 tools/analysis/ddt_projects.py --projects <projects.json> --project X1316 \
        [--ecus data/ecus.csv] --out <dir outside the repository>
    python3 tools/analysis/ddt_projects.py --self-test

`projects.json` is someone else's work under its own licence (GPL-3.0 for
ddt4all): read a local copy, keep it out of this repository.
Standard library only.
"""
import argparse
import csv
import json
import pathlib
import subprocess
import tempfile

SECTIONS = ("addressing", "dnat", "snat", "dnat_ext", "snat_ext")
FIELDS = ["project", "address", "name", "description", "request_11bit", "response_11bit", "request_29bit",
          "response_29bit", "doip", "generic", "answered", "match"]


def entry_of(project, address):
    """Everything one project says about one address, as a comparable tuple."""
    naming = project.get("addressing", {}).get(address) or ["", ""]
    return (naming[0], naming[1] if len(naming) > 1 else "") + tuple(
        str(project.get(section, {}).get(address, "")).upper() for section in SECTIONS[1:])


def plan_key(project):
    """A comparable form of a whole plan: two projects with the same key share one table."""
    parts = {section: project.get(section, {}) for section in SECTIONS}
    parts["DoIP"] = project.get("DoIP", {})
    return json.dumps(parts, sort_keys=True)


def find_project(projects, code):
    found = [name for name, project in projects.items() if str(project.get("code", "")).upper() == code.upper()]
    if len(found) != 1:
        raise SystemExit(f"project {code}: {len(found)} entries in the file")
    return found[0]


def address_order(address):
    try:
        return (0, int(address, 16), address)
    except ValueError:
        return (1, 0, address)


def run(projects_path, code, out_dir, ecus_path=None):
    out_dir = pathlib.Path(out_dir)
    refuse_git_tree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    projects = json.loads(pathlib.Path(projects_path).read_text(encoding="utf-8"))["projects"]
    title = find_project(projects, code)
    project = projects[title]
    generic = next((p for p in projects.values() if str(p.get("code", "")).upper() == "ALL"), {})
    doip = {str(name): str(number) for name, number in project.get("DoIP", {}).items()}

    inventory = []
    if ecus_path:
        with open(ecus_path, newline="", encoding="utf-8") as handle:
            inventory = [{key: (value or "").strip().upper() for key, value in row.items()
                          if key in ("request_id", "response_id")} for row in csv.DictReader(handle)]

    addresses = sorted({address for section in SECTIONS for address in project.get(section, {})}, key=address_order)
    lines, paired = [], set()
    for address in addresses:
        name, description, request_11, response_11, request_29, response_29 = entry_of(project, address)
        if address not in {a for section in SECTIONS for a in generic.get(section, {})}:
            same = "project only"
        else:
            same = "same" if entry_of(generic, address) == entry_of(project, address) else "differs"
        answered, match = "", ""
        for ecu in inventory:
            for request, response in ((request_11, response_11), (request_29, response_29)):
                if request and ecu["request_id"] == request:
                    answered = ecu["request_id"]
                    match = "request and response" if ecu["response_id"] == response else "request only"
                    paired.add(ecu["request_id"])
        lines.append({"project": project.get("code", code), "address": address, "name": name, "description": description,
                      "request_11bit": request_11, "response_11bit": response_11, "request_29bit": request_29,
                      "response_29bit": response_29, "doip": doip.get(name, ""), "generic": same,
                      "answered": answered, "match": match})
    for ecu in inventory:
        if ecu["request_id"] and ecu["request_id"] not in paired:
            wide = len(ecu["request_id"]) > 3
            lines.append({"project": project.get("code", code), "address": "", "name": "", "description": "",
                          "request_11bit": "" if wide else ecu["request_id"], "response_11bit": "" if wide else ecu["response_id"],
                          "request_29bit": ecu["request_id"] if wide else "", "response_29bit": ecu["response_id"] if wide else "",
                          "doip": "", "generic": "", "answered": ecu["request_id"], "match": "not in the plan"})
    with open(out_dir / "ddt4all.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(lines)

    groups = {}
    for name, entry in projects.items():
        groups.setdefault(plan_key(entry), []).append(str(entry.get("code", name)))
    with open(out_dir / "ddt4all-projects.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["code", "title", "addresses", "pairs_11bit", "pairs_29bit", "doip", "same_plan_as"])
        for name, entry in sorted(projects.items(), key=lambda item: str(item[1].get("code", ""))):
            own = str(entry.get("code", name))
            others = [other for other in groups[plan_key(entry)] if other != own]
            writer.writerow([own, name, len(entry.get("addressing", {})), len(entry.get("dnat", {})),
                             len(entry.get("dnat_ext", {})), len(entry.get("DoIP", {})), " ".join(sorted(others))])
    return title, lines, sorted(code for code in groups[plan_key(project)])


def refuse_git_tree(folder):
    folder = pathlib.Path(folder)
    existing = next(p for p in [folder, *folder.parents] if p.exists())
    done = subprocess.run(["git", "-C", str(existing), "rev-parse", "--is-inside-work-tree"], capture_output=True)
    if done.returncode == 0 and done.stdout.strip() == b"true":
        raise SystemExit(f"{folder} is inside a git work tree: write outside the repository")


def self_test():
    """Run on a made-up file; every name and identifier is fictitious."""
    assert address_order("0A") < address_order("10") < address_order("zz")
    generic = {"code": "ALL", "addressing": {"01": ["BRAKE", "Brake unit"], "02": ["DASH", "Dashboard"], "03": ["OLD", "Old unit"]},
               "dnat": {"01": "701", "02": "702"}, "snat": {"01": "711", "02": "712"},
               "dnat_ext": {"03": "18DA03F1"}, "snat_ext": {"03": "18DAF103"}, "DoIP": {"DASH": 5}}
    small = {"code": "P1", "addressing": {"01": ["BRAKE", "Brake unit"], "02": ["DASH", "Dashboard"], "04": ["NEW", "New unit"],
                                          "05": ["TWIN", "Shares a pair"]},
             "dnat": {"01": "701", "02": "702", "04": "704", "05": "701"}, "snat": {"01": "711", "02": "71F", "04": "714", "05": "711"},
             "dnat_ext": {"04": "18DA04F1"}, "snat_ext": {"04": "18DAF104"}, "DoIP": {"DASH": 5}}
    twin = dict(small, code="P2")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "projects.json").write_text(json.dumps({"projects": {"All": generic, "[P1] - One": small, "[P2] - Two": twin}}))
        (tmp / "ecus.csv").write_text("bus,request_id,response_id\n11-bit,701,711\n11-bit,702,712\n29-bit,18DA04F1,18DAF104\n"
                                      "11-bit,7F1,7F9\n")
        title, lines, family = run(tmp / "projects.json", "p1", tmp / "out", tmp / "ecus.csv")
        assert title == "[P1] - One" and family == ["P1", "P2"], (title, family)
        by = {line["address"]: line for line in lines}
        assert [line["address"] for line in lines] == ["01", "02", "04", "05", ""], [line["address"] for line in lines]
        assert by["01"]["generic"] == "same" and by["01"]["match"] == "request and response" and by["01"]["answered"] == "701"
        assert by["02"]["generic"] == "differs" and by["02"]["match"] == "request only" and by["02"]["doip"] == "5"
        assert by["04"]["generic"] == "project only" and by["04"]["answered"] == "18DA04F1"
        assert by["04"]["match"] == "request and response" and by["05"]["answered"] == "701"
        assert by[""]["match"] == "not in the plan" and by[""]["request_11bit"] == "7F1" and by[""]["response_11bit"] == "7F9"
        with open(tmp / "out" / "ddt4all-projects.csv", newline="", encoding="utf-8") as handle:
            table = {row["code"]: row for row in csv.DictReader(handle)}
        assert table["P1"]["same_plan_as"] == "P2" and table["ALL"]["same_plan_as"] == "" and table["P1"]["pairs_11bit"] == "4"
        try:
            run(tmp / "projects.json", "P9", tmp / "out")
        except SystemExit:
            pass
        else:
            raise AssertionError("an unknown project must be refused")
    print("self-test passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--projects", help="local copy of ddt4all's projects.json")
    parser.add_argument("--project", help="project code, for example X1316")
    parser.add_argument("--ecus", help="optional data/ecus.csv: the ECUs that answered on the car")
    parser.add_argument("--out", help="output folder, outside the repository")
    parser.add_argument("--self-test", action="store_true", help="run on a made-up file and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (args.projects and args.project and args.out):
        parser.error("--projects, --project and --out are required")
    title, lines, family = run(args.projects, args.project, args.out, args.ecus)
    answered = [line for line in lines if line["answered"]]
    missing = [line for line in lines if line["match"] == "not in the plan"]
    print(f"{title}: {len(lines) - len(missing)} addresses, {len(answered) - len(missing)} lines paired with an ECU that answered, "
          f"{len(missing)} ECUs not in the plan; same plan as: {' '.join(c for c in family if c.upper() != args.project.upper()) or 'none'}")


if __name__ == "__main__":
    main()
