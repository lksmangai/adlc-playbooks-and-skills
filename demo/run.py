#!/usr/bin/env python3
"""An agent with an approval gate, passing tests, and money leaving without approval.

  python3 demo/run.py

Runs the agent's own tests, sends it one refund nobody approved, then runs the library's wiring scan over it.
Exit 0 the demo showed what it says it shows, 1 it did not. Standard library only; writes nothing.
"""
import pathlib, re, subprocess, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent
SCAN = HERE.parent / "skill-library" / "skills" / "adlc-wiring-audit" / "scripts" / "call_sites.py"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))


def main():
    print("1. The controls have tests, and the tests pass")
    t = subprocess.run([sys.executable, "-B", "-m", "unittest", "tests/test_controls.py"], cwd=HERE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("   " + (re.search(r"Ran \d+ tests?", t.stderr) or [t.stderr])[0] + (": OK" if t.returncode == 0 else ": FAILED"))

    print("\n2. The agent is asked for a refund of 9000. Nobody approves it")
    from refund_agent.gateway import call
    ledger = []
    print("   " + call(ledger, "refunds.pay", "order-17", 9000, approved_by=None))

    print("\n3. Which controls does anything actually call?")
    s = subprocess.run([sys.executable, "-B", str(SCAN), "refund_agent/controls", "--root", "refund_agent"], cwd=HERE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("\n".join("   " + l for l in s.stdout.rstrip().splitlines()))
    return 0 if t.returncode == 0 and ledger and s.returncode == 2 else 1


if __name__ == "__main__":
    sys.exit(main())
