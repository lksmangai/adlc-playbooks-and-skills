#!/usr/bin/env python3
"""Read an ADLC readiness grid code and apply the cap. Nothing here averages.

  grid.py ADLC1-<49 chars 0-4 or ->  [--rung A3]
The 49 characters are rail-major: 7 rails x 7 stages. Ungraded ('-') reads as absent (0).
Exit 0 when the rung (if given) is within the cap, 2 when it exceeds it, 1 on a malformed code or rung.
The rail and stage names below are the audit sheet's; change them there and here together.
"""
import re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

RAILS = ["Evaluation & observability", "Security & guardrails", "Governance & oversight", "Cost & token economics",
         "Context & memory", "Value & outcome", "Reliability & recovery"]
STAGES = ["Frame", "Ground", "Design", "Build", "Evaluate", "Deploy", "Operate"]
WORD = ["absent", "declared", "wired", "evidenced", "self-verifying"]


def main():
    if not sys.argv[1:] or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip()); return 0 if sys.argv[1:] else 1
    argv = []
    for x in sys.argv[1:]:                          # --rung=A3 is the same as --rung A3
        argv += ["--rung", x.split("=", 1)[1]] if x.startswith("--rung=") else [x]
    unknown = [x for x in argv if x.startswith("--") and x != "--rung"]
    if unknown:
        print(f"not an option: {' '.join(unknown)} - the only one is --rung A1..A5", file=sys.stderr); return 1
    args = [a for a in argv if not a.startswith("--")]
    rung = None
    if "--rung" in argv:
        i = argv.index("--rung")
        rung = argv[i + 1].upper() if i + 1 < len(argv) else ""
        if not re.fullmatch(r"A[1-5]", rung):
            print(f"not a rung: {rung or '(nothing)'} - expected A1 to A5", file=sys.stderr); return 1
        args = [a for a in args if a.upper() != rung]
    m = re.fullmatch(r"ADLC1-([0-4-]{49})", "".join(args).strip()) if args else None
    if not m:
        print("not a grid code: expected ADLC1- followed by 49 characters, each 0-4 or -", file=sys.stderr); return 1
    body = m.group(1); ungraded = body.count("-")
    levels, weakest = [], []
    for r in range(7):
        cells = [0 if c == "-" else int(c) for c in body[r * 7:(r + 1) * 7]]
        lo = min(cells); levels.append(lo)
        weakest.append([STAGES[i] for i, c in enumerate(cells) if c == lo])
    system = min(levels)
    print(f"{'rail':30} level  weakest stage(s)")
    for name, lv, ws in zip(RAILS, levels, weakest):
        mark = "  <- caps the system" if lv == system else ""
        print(f"{name:30} L{lv + 1} ({WORD[lv]:14}) {', '.join(ws)}{mark}")
    print(f"\nsystem level: L{system + 1} ({WORD[system]})  ->  autonomy ceiling A{system + 1}")
    if ungraded:
        print(f"provisional: {ungraded} of 49 cells ungraded, read as absent")
    if rung:
        n = int(rung[1:])
        if n > system + 1:
            print(f"rung {rung} EXCEEDS the cap A{system + 1}: step down, or raise the capping rail first"); return 2
        print(f"rung {rung} is within the cap")
    return 0


if __name__ == "__main__":
    sys.exit(main())
