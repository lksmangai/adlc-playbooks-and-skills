#!/usr/bin/env python3
"""Walk the reference capability from wiring to the cap, using the skill library's own scripts.

  walk.py --approver "<your name>"

Each step prints what was run and what it showed. The two approvals in the walk are yours: a program does not
put a person's name on a decision, so without --approver the walk stops where the first one is owed.

Exit 0 every step held, 2 stopped at a step (the output says which), 1 the skill library was not found."""
import argparse
import json
import os
import shutil
import subprocess
import sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.normpath(os.path.join(HERE, "..", "..", "skill-library", "skills"))
S = {"call_sites": "adlc-wiring-audit/scripts/call_sites.py", "evalset": "adlc-eval-set/scripts/evalset.py",
     "gate": "adlc-gate-record/scripts/gate.py", "grid": "adlc-readiness-audit/scripts/grid.py"}
# This reference graded honestly: built and proved, never deployed or operated. Rail-major, seven stages each.
GRID = "ADLC1-" + "3333300" + "3333300" + "2232200" + "2232200" + "2222100" + "2100000" + "2232200"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
step_no = 0


def run(args, expect=0):
    r = subprocess.run([sys.executable] + args, cwd=HERE, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    return r.returncode == expect, r.returncode, (r.stdout + r.stderr).strip()


def step(title, args, expect=0, show=6):
    global step_no
    step_no += 1
    ok, code, out = run(args, expect)
    print(f"\n{step_no}. {title}\n   $ python3 {' '.join(os.path.relpath(a, HERE) if os.path.isabs(a) else a for a in args)}")
    for line in out.splitlines()[-show:]:
        print("   | " + line)
    print(f"   {'HELD' if ok else 'STOPPED'}: exit {code}" + ("" if ok else f", expected {expect}"))
    if not ok:
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--approver", default="")
    a = ap.parse_args()
    lib = {k: os.path.join(LIB, v) for k, v in S.items()}
    if not all(os.path.exists(p) for p in lib.values()):
        print(f"the skill library was not found at {LIB}", file=sys.stderr); return 1
    shutil.rmtree(os.path.join(HERE, ".adlc"), ignore_errors=True); os.makedirs(os.path.join(HERE, ".adlc"))

    step("Wiring: every control has a caller outside its own file and outside the tests",
         [lib["call_sites"], "capability/controls", "--root", "capability"], show=10)
    step("Control tests: each control refuses, and lets the authorised case through", ["-m", "unittest", "-q", "tests.test_controls"], show=3)
    step("Proof of failure: with each control removed, its refusal tests fail", ["tests/prove_red.py"], show=1)

    shutil.copy(os.path.join(HERE, "evalset.seed.json"), os.path.join(HERE, ".adlc", "evalset.json"))
    step("The answer key before a person has approved it: sound in shape, and not approved", [lib["evalset"], "check"], expect=2, show=3)
    if not a.approver.strip():
        print("\nSTOPPED: a person approves the expected results here. Run again with --approver \"<your name>\" "
              "after reading evalset.seed.json.")
        return 2
    step("A named person approves the expected results", [lib["evalset"], "approve", "--by", a.approver], show=2)
    step("With the approval recorded, the key checks as sound", [lib["evalset"], "check"], show=2)
    step("The regression set is locked: from here it can only grow", [lib["evalset"], "lock"], show=1)
    step("Gate 7, evaluation set approval, recorded against the key itself",
         [lib["gate"], "set", "7", "--status", "passed", "--by", a.approver, "--evidence", ".adlc/evalset.json"], show=2)

    step("The smoke set, as on every change", ["evaluate.py", "--set", "smoke"], show=1)
    step("The full key, three runs, judged on the worst run", ["evaluate.py", "--set", "full"], show=1)
    report = json.load(open(os.path.join(HERE, ".adlc", "eval-report.json")))
    step("What that result supports, in words", [lib["evalset"], "claim", "--passed", str(report["worst_run"]), "--of", str(report["cases"])], show=2)

    step("Gate 5, go or no-go: asked before the decision, it reads as not yet reviewed", [lib["gate"], "check", "5"], expect=3, show=1)
    step("Gate 5 recorded by a named person, against the evaluation report",
         [lib["gate"], "set", "5", "--status", "passed", "--by", a.approver, "--evidence", ".adlc/eval-report.json"], show=2)
    step("The evidence behind both gates is unchanged since each decision", [lib["gate"], "verify"], show=3)
    with open(os.path.join(HERE, ".adlc", "eval-report.json"), "a") as f:
        f.write(" ")
    step("One character added to the report after the decision: the record says so", [lib["gate"], "verify"], expect=2, show=3)
    with open(os.path.join(HERE, ".adlc", "eval-report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2); f.write("\n")
    step("Restored, it verifies again", [lib["gate"], "verify"], show=1)

    step("The readiness grid for this reference, and the cap it sets", [lib["grid"], GRID], show=12)
    step("The manifest asks for A2. The grid does not support it, and the script says so",
         [lib["grid"], GRID, "--rung", "A2"], expect=2, show=3)
    print("\nEvery step held. The last one is the point: this capability is built and proved, and has never been deployed "
          "or operated, so its level is L1 and the cap is A1. Passing tests did not raise it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
