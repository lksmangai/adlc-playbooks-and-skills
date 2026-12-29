#!/usr/bin/env python3
"""Schedule tasks into waves. Deterministic: the same file always gives the same plan.

  waves.py plan tasks.json [--json] [--max-width N]

tasks.json: {"hub_files": ["src/core/types.py"], "tasks": [
  {"id": "T1", "deps": [], "writes": ["a.py"], "reads": ["b.py"], "size": "S"}, ...]}
"writes": null means the task cannot say what it touches; it runs alone.
A task that lists a coordinator-only file (below) in "writes" is still scheduled, with a note: the sub-agent
reports the change and the coordinator applies it once.
A wave holds at most three tasks unless --max-width says otherwise.
Exit 1 on a dependency cycle, a task depending on itself, an unknown dependency, a duplicate id, a file that
is not in the shape above or a width below 1 - nothing is scheduled.
"""
import argparse, json, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

SINGLE_WRITER = {".adlc/tasks.json", ".adlc/code-map.md", ".adlc/decisions.md", ".adlc/progress.md",
                 "AGENTS.md", "CLAUDE.md"}


def plan(doc, max_width=None):
    if not isinstance(doc, dict) or not isinstance(doc.get("tasks"), list) or not doc["tasks"]:
        raise ValueError('the file needs a "tasks" list with at least one task')
    tasks = doc["tasks"]
    for t in tasks:
        if not isinstance(t, dict):
            raise ValueError("every task is an object with an id")
        for k in ("writes", "reads", "deps"):
            if t.get(k) is not None and not (isinstance(t[k], list) and all(isinstance(x, str) for x in t[k])):
                raise ValueError(f'{t.get("id")}: "{k}" is a list of strings' + (" (or null when the task cannot say)" if k == "writes" else ""))
    if not isinstance(doc.get("hub_files", []), list):
        raise ValueError('"hub_files" is a list of paths')
    for t in tasks:
        if not isinstance(t.get("id"), str) or not t["id"].strip():
            raise ValueError("every task needs an id that is a non-empty string")
    ids = [t["id"] for t in tasks]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate task id")
    if max_width is not None and max_width < 1:
        raise ValueError("--max-width must be 1 or more (it is 3 when left out)")
    by = {t["id"]: t for t in tasks}
    for t in tasks:
        if t["id"] in t.get("deps", []):
            raise ValueError(f"{t['id']} depends on itself")
        for d in t.get("deps", []):
            if d not in by:
                raise ValueError(f"{t['id']} depends on unknown task {d}")
    hubs = set(doc.get("hub_files", []))
    done, pending, waves, notes = set(), sorted(ids), [], []
    for t in sorted(tasks, key=lambda t: t["id"]):
        for f in sorted(set(t.get("writes") or []) & SINGLE_WRITER):
            notes.append((t["id"], f"must not write {f} itself: coordinator-only, report the change instead"))
    while pending:
        ready = [i for i in pending if all(d in done for d in by[i].get("deps", []))]
        if not ready:
            raise ValueError("dependency cycle among: " + ", ".join(pending))
        wave, writes, reads, alone = [], set(), set(), None
        normal = [i for i in ready if by[i].get("writes") is not None and not (set(by[i]["writes"]) & hubs)]
        special = [i for i in ready if i not in normal]
        if not normal:  # only solo tasks are ready: unknown writes first, hub edits last
            unknown = [i for i in special if by[i].get("writes") is None]
            i = (unknown or special)[0]
            wave = [i]
            notes.append((i, "runs alone: " + ("cannot say what it writes" if by[i].get("writes") is None else "edits a hub file")))
        else:
            for i in normal:
                w = set(by[i]["writes"]) - SINGLE_WRITER; r = set(by[i].get("reads", []))
                if max_width and len(wave) >= max_width:
                    notes.append((i, f"waits: wave is at the width cap ({max_width})")); continue
                if w & writes:
                    notes.append((i, "waits: writes " + sorted(w & writes)[0] + " with an earlier task")); continue
                if r & writes:
                    notes.append((i, "waits: reads " + sorted(r & writes)[0] + " which this wave writes")); continue
                if w & reads:
                    notes.append((i, "waits: writes " + sorted(w & reads)[0] + " which this wave reads")); continue
                wave.append(i); writes |= w; reads |= r
        waves.append(wave)
        for i in wave:
            done.add(i); pending.remove(i)
    shared = sorted({f for t in tasks for f in (t.get("writes") or []) if f in SINGLE_WRITER})
    return {"waves": waves, "notes": [{"task": t, "why": w} for t, w in notes], "single_writer_files": shared}


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("file"); p.add_argument("--json", action="store_true")
    p.add_argument("--max-width", type=int, default=3)
    a = ap.parse_args()
    try:
        out = plan(json.load(open(a.file, encoding="utf-8")), a.max_width)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"error - nothing scheduled: {e}", file=sys.stderr); return 1
    if a.json:
        print(json.dumps(out, indent=2)); return 0
    for n, w in enumerate(out["waves"], 1):
        print(f"wave {n}: {', '.join(w)}")
    for x in out["notes"]:
        print(f"  {x['task']} {x['why']}")
    if out["single_writer_files"]:
        print("coordinator-only files (sub-agents report deltas): " + ", ".join(out["single_writer_files"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
