#!/usr/bin/env python3
"""Settings, stop record and agent decisions for an unattended run. State lives in .adlc/.

  run_state.py mode                         resolved settings (env > .adlc/settings > default)
  run_state.py stop <state> --reason R [--next N] [--question Q]
  run_state.py status                       exit 0 running|phase_done|complete, 2 needs_person, 3 failed,
                                            4 no stop record, or one that cannot be read
  run_state.py decide --stage S --chose C --why W [--type accepted|assumption]
  run_state.py fix-cycle <check>            counts a fix cycle; exit 2 when the bound (2) is exceeded, or when
                                            the count cannot be read and so cannot be shown to be within it

Exit 1 is a refusal or a command that could not be understood; nothing was written. A state file that is
damaged is never read as "fine": status answers 4 and fix-cycle answers 2.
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
        try:
            with open(p, encoding="utf-8") as fh:
                lines = fh.read().splitlines()
        except (OSError, UnicodeDecodeError) as e:
            sys.exit(f"invalid {p}: cannot be read ({e}); fix or remove it - no setting is assumed")
        for line in lines:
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
    try:
        os.makedirs(D, exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2); f.write("\n")
        os.replace(tmp, path)
    except OSError as e:
        sys.exit(f"refused: cannot write {path}: {e}")


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means "needs a person"
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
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
        if not a.reason.strip():
            sys.exit("refused: --reason cannot be empty")
        write(os.path.join(D, "run_state.json"), {"state": a.state, "reason": a.reason, "next_action": a.next,
                                                   "question": a.question, "at": now})
        print(f"{a.state}: {a.reason}"); return 0
    if a.cmd == "status":
        p = os.path.join(D, "run_state.json")
        if not os.path.exists(p):
            print("no stop record - treat as crashed, not complete"); return 4
        try:
            with open(p, encoding="utf-8") as fh:
                r = json.load(fh)
            if not isinstance(r, dict) or r.get("state") not in STATES:
                raise ValueError("no known state in it")
        except (OSError, ValueError) as e:
            print(f"stop record unreadable ({e}) - treat as crashed, not complete"); return 4
        print(f"{r['state']}: {r.get('reason', '')}" + (f"   (recorded {r['at']})" if r.get("at") else "")
              + (f"\n  question: {r['question']}" if r.get("question") else "")
              + (f"\n  next: {r['next_action']}" if r.get("next_action") else ""))
        return {"needs_person": 2, "failed": 3}.get(r["state"], 0)
    if a.cmd == "decide":
        if not (a.stage.strip() and a.chose.strip() and a.why.strip()):
            sys.exit("refused: --stage, --chose and --why cannot be empty")
        p = os.path.join(D, "decisions.md")
        one = lambda s: " ".join(s.split())            # one line each, so a value cannot forge the next field
        try:
            os.makedirs(D, exist_ok=True)
            n = 1
            if os.path.exists(p):
                with open(p, encoding="utf-8", errors="replace") as fh:
                    n = sum(1 for l in fh if l.startswith("### D-")) + 1
            with open(p, "a", encoding="utf-8") as fh:
                fh.write(f"\n### D-{n:03d} - {one(a.chose)}\n- type: agent-{a.type}\n- stage: {one(a.stage)}\n- why: {one(a.why)}\n"
                         f"- approved_by: agent\n- at: {now}\n")
        except OSError as e:
            sys.exit(f"refused: cannot write {p}: {e}")
        print(f"D-{n:03d} recorded (approved_by: agent)"); return 0
    if a.cmd == "fix-cycle":
        p = os.path.join(D, "fix_cycles.json")
        if not a.check.strip():
            sys.exit("refused: name the check")
        c = {}
        if os.path.exists(p):
            try:
                with open(p, encoding="utf-8") as fh:
                    c = json.load(fh)
                if not isinstance(c, dict) or type(c.get(a.check, 0)) is not int:
                    raise ValueError("not a table of counts")
            except (OSError, ValueError) as e:
                print(f"{a.check}: the fix-cycle count cannot be read ({e}) - stop with needs_person"); return 2
        c[a.check] = c.get(a.check, 0) + 1
        write(p, c)
        if c[a.check] > MAX_FIX:
            print(f"{a.check}: fix cycle {c[a.check]} exceeds the bound of {MAX_FIX} - stop with needs_person"); return 2
        print(f"{a.check}: fix cycle {c[a.check]} of {MAX_FIX}"); return 0


if __name__ == "__main__":
    sys.exit(main())
