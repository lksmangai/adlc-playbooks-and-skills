#!/usr/bin/env python3
"""Settings, stop record and agent decisions for an unattended run. State lives in .adlc/.

  run_state.py mode                         resolved settings (env > .adlc/settings > default)
  run_state.py stop <state> --reason R [--next N] [--question Q]
  run_state.py status                       exit 0 running|phase_done|complete, 2 needs_person, 3 failed,
                                            4 no stop record, or one that cannot be read
  run_state.py decide --stage S --chose C --why W [--type accepted|assumption]
  run_state.py fix-cycle <check>            counts a fix cycle; exit 2 when the bound (2) is exceeded, or when
                                            the count cannot be read and so cannot be shown to be within it
  run_state.py fix-cycle <check> --show     the count so far, and nothing counted: exit 0 another cycle is within
                                            the bound, 2 it is not or the count cannot be read
  run_state.py limits [--base <ref>]        the run's ceilings: exit 0 within them, 2 one is exceeded or cannot be
                                            measured. Set in .adlc/settings or the environment (ADLC_ prefix):
                                            LIMIT_MINUTES since the run started, LIMIT_FILES and LIMIT_LINES changed
                                            against LIMIT_BASE (or --base), .adlc/ not counted. An unset limit is
                                            not checked.

This script cannot see tokens or money. A spend ceiling is the harness's or the provider's to enforce.
Exit 1 is a refusal or a command that could not be understood; nothing was written. A state file that is
damaged is never read as "fine": status answers 4 and fix-cycle answers 2.
Run it from anywhere inside the repository: the records are read at its root.
"""
import argparse, atexit, datetime, json, os, subprocess, sys, time
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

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


def hold(path):
    """One writer at a time. The scripts read a record, change it and replace the file whole, so without this the later of
    two writers silently undoes the earlier. Taken before the read and released on exit. A lock nobody releases is
    refused, never broken: only a person knows whether its writer is still running."""
    lock = path + ".lock"
    try:
        wait = float(os.environ.get("ADLC_LOCK_SECONDS", "15"))
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    except (OSError, ValueError) as e:
        sys.exit(f"refused: cannot write {path}: its lock could not be taken: {e}")
    end = time.monotonic() + wait
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except OSError as e:
            if not isinstance(e, FileExistsError) and not (os.name == "nt" and isinstance(e, PermissionError)):   # Windows says this for a lock being removed
                sys.exit(f"refused: cannot write {path}: its lock could not be taken: {e}")
            if time.monotonic() >= end:
                sys.exit(f"refused: {lock} is held by another writer ({e.__class__.__name__}). Nothing was written. If no other run is going, remove it and try again")
            time.sleep(0.02)
    os.write(fd, str(os.getpid()).encode()); os.close(fd)

    def release():
        try:
            os.remove(lock)
        except OSError:
            pass
    atexit.register(release)


def write(path, obj):
    try:
        os.makedirs(D, exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2); f.write("\n")
        os.replace(tmp, path)
    except OSError as e:
        sys.exit(f"refused: cannot write {path}: {e}")


def limits(base):
    """Exit 0 within every ceiling that is set, 2 when one is exceeded or cannot be measured."""
    raw = {}
    p = os.path.join(D, "settings")
    if os.path.exists(p):
        try:
            with open(p, encoding="utf-8") as fh:
                for line in fh.read().splitlines():
                    line = line.split("#")[0].strip()
                    if line.startswith("LIMIT_") and "=" in line:
                        k, v = (x.strip() for x in line.split("=", 1)); raw[k] = v
                        if k not in ("LIMIT_MINUTES", "LIMIT_FILES", "LIMIT_LINES", "LIMIT_BASE"):
                            print(f"limits: {k} in {p} is not a limit this knows (LIMIT_MINUTES, LIMIT_FILES, LIMIT_LINES, LIMIT_BASE) - stop with needs_person"); return 2
        except (OSError, UnicodeDecodeError) as e:
            print(f"limits: {p} cannot be read ({e}) - stop with needs_person"); return 2
    for k in ("LIMIT_MINUTES", "LIMIT_FILES", "LIMIT_LINES", "LIMIT_BASE"):
        if os.environ.get("ADLC_" + k):
            raw[k] = os.environ["ADLC_" + k]
    base = base or raw.get("LIMIT_BASE", "")
    want, over = {}, []
    for k in ("LIMIT_MINUTES", "LIMIT_FILES", "LIMIT_LINES"):
        if k in raw:
            if not raw[k].isdigit() or int(raw[k]) < 1:
                print(f"limits: {k}={raw[k]!r} is not a whole number above zero - stop with needs_person"); return 2
            want[k] = int(raw[k])
    if not want:
        print("limits: none set (LIMIT_MINUTES, LIMIT_FILES, LIMIT_LINES in .adlc/settings)"); return 0
    if "LIMIT_MINUTES" in want:
        try:
            with open(os.path.join(D, "run_state.json"), encoding="utf-8") as fh:
                started = datetime.datetime.fromisoformat(json.load(fh)["started"])
            used = int((datetime.datetime.now() - started).total_seconds() // 60)
            print(f"minutes  {used}/{want['LIMIT_MINUTES']}")
            if used > want["LIMIT_MINUTES"]:
                over.append("minutes")
        except (OSError, ValueError, KeyError, TypeError):
            print("minutes  cannot be measured: no run start on record (run `stop running` when the run begins)"); over.append("minutes")
    if "LIMIT_FILES" in want or "LIMIT_LINES" in want:
        files = lines = None
        if base:
            g = lambda *args: subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
            d, n = g("diff", "--numstat", "--no-renames", "-z", base, "--"), g("ls-files", "--others", "--exclude-standard", "-z")
            if d.returncode == 0 and n.returncode == 0:
                mine = lambda f: f.startswith(D + "/")       # the run's own working state is not the change
                rows = [r.split("\t", 2) for r in d.stdout.split("\0") if r.count("\t") >= 2 and not mine(r.split("\t", 2)[2])]
                new = [f for f in n.stdout.split("\0") if f and not mine(f)]
                files = len(rows) + len(new)
                lines = sum(int(x) for r in rows for x in r[:2] if x.isdigit())
                for f in new:
                    try:
                        with open(f, "rb") as fh:
                            lines += fh.read().count(b"\n")
                    except OSError:
                        pass
        if files is None:
            print("diff     cannot be measured: give --base or LIMIT_BASE a ref this repository has"); over.append("diff")
        else:
            for k, used, word in (("LIMIT_FILES", files, "files"), ("LIMIT_LINES", lines, "lines")):
                if k in want:
                    print(f"{word:8} {used}/{want[k]} against {base}")
                    if used > want[k]:
                        over.append(word)
    if over:
        print(f"over the ceiling or unmeasured: {', '.join(over)} - stop with needs_person; a person raises a limit, the run does not")
        return 2
    return 0


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means "needs a person"
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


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
    sub.add_parser("mode"); sub.add_parser("status")
    s = sub.add_parser("stop"); s.add_argument("state", choices=STATES)
    s.add_argument("--reason", required=True); s.add_argument("--next", default=""); s.add_argument("--question", default="")
    d = sub.add_parser("decide"); d.add_argument("--stage", required=True); d.add_argument("--chose", required=True)
    d.add_argument("--why", required=True); d.add_argument("--type", default="assumption", choices=["accepted", "assumption"])
    f = sub.add_parser("fix-cycle"); f.add_argument("check"); f.add_argument("--show", action="store_true")
    lim = sub.add_parser("limits"); lim.add_argument("--base", default="")
    a = ap.parse_args()
    now = datetime.datetime.now().isoformat(timespec="seconds")

    if a.cmd == "limits":
        return limits(a.base)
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
        hold(os.path.join(D, "run_state.json"))
        started, fresh = now, True                   # a run starts at its first record and ends at "complete"
        try:
            with open(os.path.join(D, "run_state.json"), encoding="utf-8") as fh:
                prev = json.load(fh)
            if isinstance(prev, dict) and prev.get("state") != "complete" and isinstance(prev.get("started"), str):
                started, fresh = prev["started"], False
        except (OSError, ValueError):
            pass
        if fresh and a.state == "running":           # a new run: the fix cycles counted are the last run's
            try:
                os.remove(os.path.join(D, "fix_cycles.json"))
            except OSError:
                pass
        write(os.path.join(D, "run_state.json"), {"state": a.state, "reason": a.reason, "next_action": a.next,
                                                   "question": a.question, "at": now, "started": started, "version": 1})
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
            if type(r.get("version", 1)) is not int or r.get("version", 1) > 1:
                raise ValueError(f"it says format version {r.get('version')!r}, and this script reads up to 1")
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
        hold(p)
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
        if not a.show:
            hold(p)
        c = {}
        if os.path.exists(p):
            try:
                with open(p, encoding="utf-8") as fh:
                    c = json.load(fh)
                if not isinstance(c, dict) or type(c.get(a.check, 0)) is not int:
                    raise ValueError("not a table of counts")
            except (OSError, ValueError) as e:
                print(f"{a.check}: the fix-cycle count cannot be read ({e}) - stop with needs_person"); return 2
        if a.show:                                 # looking is not a cycle: nothing is written
            used = c.get(a.check, 0)
            print(f"{a.check}: {used} of {MAX_FIX} fix cycles used" + ("" if used < MAX_FIX else " - the bound is reached: stop with needs_person"))
            return 0 if used < MAX_FIX else 2
        c[a.check] = c.get(a.check, 0) + 1
        write(p, c)
        if c[a.check] > MAX_FIX:
            print(f"{a.check}: fix cycle {c[a.check]} exceeds the bound of {MAX_FIX} - stop with needs_person"); return 2
        print(f"{a.check}: fix cycle {c[a.check]} of {MAX_FIX}"); return 0


if __name__ == "__main__":
    sys.exit(main())
