#!/usr/bin/env python3
"""Do the records in .adlc/ agree with each other?

  state.py check [--json]

Each record has its own checker, and each checker reads one file. This reads across them. It finds a gate that
is recorded as passed while the record it rests on says otherwise.

  gate 1 (requirement baseline) passed   and a discovery record exists that is not a go signed as it stands
  gate 6 (data readiness) passed         and the data register is missing or has gaps
  gate 7 (evaluation set) passed         and the answer key is missing, has gaps, or changed after approval
  gate 5 (go or no-go) passed            and gate 7 is neither passed nor under a live waiver
  gate 5 (go or no-go) passed            and no regression case is locked in the answer key
  gate 5 (go or no-go) passed            and a claims register exists that has gaps
  any gate passed                        and the evidence file behind it changed after the decision

A gate is matched by its number: `7`, `G7`, `gate-7` and `g7-evalset` are the same gate. A phase gate inside a build
(`phase-7`) is not one of the nine and is not read here. Any other name cannot be placed and is reported as a
disagreement: a gate this cannot recognise is a gate nothing was read against. A gate under a live waiver is not
"passed" here, and nothing is asked of the record behind it.

Exit 0 the records agree, 2 they disagree (each finding is listed), 3 no gate is recorded so there is nothing
to compare, 4 a record cannot be read, 1 the command could not be understood or the sibling skills are not
installed beside this one. Any exit other than 0 means stop.

It runs the other skills' own scripts and reads their exit codes, so that there is one reading of each file.
It writes nothing. It cannot tell whether a decision was right: it tells you that two records disagree.
Run it from anywhere inside the repository: the records are read at its root.
"""
import argparse, json, os, re, subprocess, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.normpath(os.path.join(HERE, "..", ".."))
SIBLINGS = {"gate": "adlc-gate-record/scripts/gate.py", "evalset": "adlc-eval-set/scripts/evalset.py",
            "discovery": "adlc-discovery/scripts/discovery.py", "data": "adlc-data-governance/scripts/data_register.py",
            "claims": "adlc-measure/scripts/claims.py"}


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means "they disagree"
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def run(name, *args):
    r = subprocess.run([sys.executable, os.path.join(SKILLS, SIBLINGS[name]), *args], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return r.returncode, r.stdout


def number(gate):
    m = re.match(r"(?:g|gate)?[\s_-]*0?([1-9])(?![0-9])", str(gate).strip().lower())   # 7, G7, gate-07, g7-evalset, "Gate 5: go/no-go"; never phase-7
    return int(m.group(1)) if m else None


def a_phase(gate):
    return bool(re.match(r"phase[\s_-]*\d+", str(gate).strip().lower()))


def to_root():
    """The records live in .adlc/ at the repository root. Run from a sub-folder, read the same records: move to the
    nearest folder at or above this one that holds .adlc, or failing that .git. With neither, stay where we are."""
    start = os.getcwd()
    for marker in (".adlc", ".git"):
        d = start
        while True:
            if os.path.exists(os.path.join(d, marker)):
                os.chdir(d); return
            up = os.path.dirname(d)
            if up == d:
                break
            d = up


def main():
    to_root()
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("--json", action="store_true")
    a = ap.parse_args()
    missing = [v for v in SIBLINGS.values() if not os.path.exists(os.path.join(SKILLS, v))]
    if missing:
        print("refused: this check runs the other skills' scripts, and these are not installed beside it: " + ", ".join(missing), file=sys.stderr)
        return 1

    code, out = run("gate", "list", "--json")
    if code != 0:
        print("the gate record cannot be read; run gate.py list to see why", file=sys.stderr); return 4
    try:
        rows = json.loads(out)
    except ValueError:
        print("the gate record cannot be read; run gate.py list to see why", file=sys.stderr); return 4
    if not rows:
        print("no gate is recorded: nothing to compare"); return 3
    gates, unnamed = {}, []
    for r in rows:
        n = number(r.get("gate"))
        if n is not None:
            gates.setdefault(n, []).append(r)
        elif not a_phase(r.get("gate")):
            unnamed.append(str(r.get("gate")))
    passed = lambda n: any(r.get("status") == "passed" for r in gates.get(n, []))
    cleared = lambda n: any(r.get("status") == "passed" or r.get("waiver_live") for r in gates.get(n, []))

    findings, unreadable = [], []
    for name in unnamed:
        findings.append(f"the gate recorded as '{name}' cannot be matched to one of the nine, so nothing was read against it. "
                        "Name it by its number (g1-baseline ... g9-autonomy), or phase-<n> for a phase gate inside a build")
    if passed(1) and os.path.exists(os.path.join(".adlc", "discovery.json")):
        code, _ = run("discovery", "status")
        if code == 4:
            unreadable.append(".adlc/discovery.json")
        elif code != 0:
            findings.append("gate 1 is recorded as passed, and the discovery record is not a go signed against the record as it stands. Run discovery.py status")
    if passed(6):
        code, _ = run("data", "check")
        if code == 4:
            unreadable.append(".adlc/data-register.json")
        elif code == 3:
            findings.append("gate 6 (data readiness) is recorded as passed, and there is no data register at .adlc/data-register.json")
        elif code != 0:
            findings.append("gate 6 (data readiness) is recorded as passed, and the data register has gaps. Run data_register.py check")
    if passed(7):
        code, _ = run("evalset", "check")
        if code == 4:
            unreadable.append(".adlc/evalset.json")
        elif code == 3:
            findings.append("gate 7 is recorded as passed, and there is no answer key at .adlc/evalset.json")
        elif code != 0:
            findings.append("gate 7 is recorded as passed, and the answer key has gaps or changed after it was approved. Run evalset.py check")
    if passed(5):
        if not cleared(7):
            findings.append("gate 5 (go or no-go) is recorded as passed, and gate 7 (evaluation set approval) is neither passed nor under a live waiver")
        key = os.path.join(".adlc", "evalset.json")
        try:
            with open(key, encoding="utf-8") as f:
                locked = json.load(f).get("locked")
            if not isinstance(locked, list) or not locked:
                findings.append("gate 5 (go or no-go) is recorded as passed, and no regression case is locked in the answer key. Run evalset.py lock")
        except FileNotFoundError:
            if cleared(7) and not passed(7):
                pass                                # gate 7 is waived: the waiver is the record
            elif not any("no answer key" in x for x in findings):
                findings.append("gate 5 (go or no-go) is recorded as passed, and there is no answer key at .adlc/evalset.json")
        except (OSError, ValueError, AttributeError):
            if ".adlc/evalset.json" not in unreadable:
                unreadable.append(".adlc/evalset.json")
        if os.path.exists(os.path.join(".adlc", "claims.json")):
            code, _ = run("claims", "check")
            if code == 4:
                unreadable.append(".adlc/claims.json")
            elif code != 0:
                findings.append("gate 5 (go or no-go) is recorded as passed, and the claims register has gaps: something said outside has no "
                                "evidence, no owner, a review date gone by, or disagrees with another line. Run claims.py check")
    code, out = run("gate", "verify")
    if code == 2:
        for line in out.splitlines():
            if "CHANGED" in line or "missing" in line.lower():
                findings.append("evidence behind a passed gate is no longer what was decided on: " + " ".join(line.split()))
        if not any(x.startswith("evidence") for x in findings):
            findings.append("evidence behind a passed gate changed after the decision. Run gate.py verify")
    elif code == 4:
        unreadable.append(".adlc/gates.json")

    if a.json:
        print(json.dumps({"agree": not findings and not unreadable, "findings": findings, "unreadable": unreadable,
                          "gates_recorded": sorted(gates)}, indent=2))
    else:
        for x in unreadable:
            print(f"UNREADABLE  {x}")
        for x in findings:
            print(f"DISAGREE    {x}")
        if not findings and not unreadable:
            print(f"the records agree: {len(rows)} gate(s) read against the discovery record, the data register, the answer key, the claims register and the evidence files")
    return 4 if unreadable else 2 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
