#!/usr/bin/env python3
"""Settings, stop record and agent decisions for an unattended run. State lives in .adlc/.

  run_state.py mode                         resolved settings (env > .adlc/settings > default)
  run_state.py stop <state> --reason R [--next N] [--question Q]
  run_state.py status                       exit 0 running|phase_done|complete, 2 needs_person, 3 failed, 4 none
  run_state.py decide --stage S --chose C --why W [--type accepted|assumption]
  run_state.py fix-cycle <check>            counts a fix cycle; exit 2 when the bound (2) is exceeded
"""
import argparse, datetime, json, os, sys

D = ".adlc"
DEFAULTS = {"EXECUTION": "attended", "SIGNOFF": "person", "CONTINUE": "stop"}
ALLOWED = {"EXECUTION": {"attended", "unattended"}, "SIGNOFF": {"person", "agent"}, "CONTINUE": {"stop", "continue"}}
STATES = ["running", "phase_done", "needs_person", "failed", "complete"]
MAX_FIX = 2


def settings():
    out = dict(DEFAULTS); src = {k: "default" for k in out}
    p = os.path.join(D, "settings")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.split("#")[0].strip()
            if "=" in line:
                k, v = (x.strip() for x in line.split("=", 1))
                if k in out:
                    out[k], src[k] = v, "project"
    for k in out:
        v = os.environ.get("ADLC_" + k)
        if v:
            out[k], src[k] = v, "environment"
    for k, v in out.items():
        if v not in ALLOWED[k]:
            sys.exit(f"invalid {k}={v!r} from {src[k]}; allowed {sorted(ALLOWED[k])}")
    return out, src


def write(path, obj):
    os.makedirs(D, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2); f.write("\n")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("mode"); sub.add_parser("status")
    s = sub.add_parser("stop"); s.add_argument("state", choices=STATES)
    s.add_argument("--reason", required=True); s.add_argument("--next", default=""); s.add_argument("--question", default="")
    d = sub.add_parser("decide"); d.add_argument("--stage", required=True); d.add_argument("--chose", required=True)
    d.add_argument("--why", required=True); d.add_argument("--type", default="assumption", choices=["accepted", "assumption"])
    f = sub.add_parser("fix-cycle"); f.add_argument("check")
    a = ap.parse_args()
    now = datetime.datetime.now().isoformat(timespec="seconds")

    if a.cmd == "mode":
        out, src = settings()
        for k in out:
            print(f"{k}={out[k]}    # from {src[k]}")
        print("# binding gates (baseline, architecture, merge, go-live, autonomy) are a named person in every setting")
        return 0
    if a.cmd == "stop":
        if a.state == "needs_person" and not a.question.strip():
            sys.exit("refused: needs_person requires --question with the exact question")
        write(os.path.join(D, "run_state.json"), {"state": a.state, "reason": a.reason, "next_action": a.next,
                                                   "question": a.question, "at": now})
        print(f"{a.state}: {a.reason}"); return 0
    if a.cmd == "status":
        p = os.path.join(D, "run_state.json")
        if not os.path.exists(p):
            print("no stop record - treat as crashed, not complete"); return 4
        r = json.load(open(p, encoding="utf-8"))
        print(f"{r['state']}: {r['reason']}" + (f"\n  question: {r['question']}" if r.get("question") else "")
              + (f"\n  next: {r['next_action']}" if r.get("next_action") else ""))
        return {"needs_person": 2, "failed": 3}.get(r["state"], 0)
    if a.cmd == "decide":
        os.makedirs(D, exist_ok=True)
        p = os.path.join(D, "decisions.md")
        n = sum(1 for l in open(p, encoding="utf-8") if l.startswith("### D-")) + 1 if os.path.exists(p) else 1
        with open(p, "a", encoding="utf-8") as fh:
            fh.write(f"\n### D-{n:03d} - {a.chose}\n- type: agent-{a.type}\n- stage: {a.stage}\n- why: {a.why}\n"
                     f"- approved_by: agent\n- at: {now}\n")
        print(f"D-{n:03d} recorded (approved_by: agent)"); return 0
    if a.cmd == "fix-cycle":
        p = os.path.join(D, "fix_cycles.json")
        c = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
        c[a.check] = c.get(a.check, 0) + 1
        write(p, c)
        if c[a.check] > MAX_FIX:
            print(f"{a.check}: fix cycle {c[a.check]} exceeds the bound of {MAX_FIX} - stop with needs_person"); return 2
        print(f"{a.check}: fix cycle {c[a.check]} of {MAX_FIX}"); return 0


if __name__ == "__main__":
    sys.exit(main())
