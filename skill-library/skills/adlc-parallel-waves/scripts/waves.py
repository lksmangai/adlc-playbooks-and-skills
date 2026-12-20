#!/usr/bin/env python3
"""Schedule tasks into waves. Deterministic: the same file always gives the same plan.

  waves.py plan tasks.json [--json] [--max-width N]

tasks.json: {"hub_files": ["src/core/types.py"], "tasks": [
  {"id": "T1", "deps": [], "writes": ["a.py"], "reads": ["b.py"], "size": "S"}, ...]}
"writes": null means the task cannot say what it touches; it runs alone.
Exit 1 on a dependency cycle, unknown dependency or duplicate id - nothing is scheduled.
"""
import argparse, json, sys

SINGLE_WRITER = {".adlc/tasks.json", ".adlc/code-map.md", ".adlc/decisions.md", ".adlc/progress.md",
                 "AGENTS.md", "CLAUDE.md"}


def plan(doc, max_width=None):
    tasks = doc.get("tasks", [])
    ids = [t["id"] for t in tasks]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate task id")
    by = {t["id"]: t for t in tasks}
    for t in tasks:
        for d in t.get("deps", []):
            if d not in by:
                raise ValueError(f"{t['id']} depends on unknown task {d}")
    hubs = set(doc.get("hub_files", []))
    done, pending, waves, notes = set(), sorted(ids), [], []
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("file"); p.add_argument("--json", action="store_true")
    p.add_argument("--max-width", type=int)
    a = ap.parse_args()
    try:
        out = plan(json.load(open(a.file, encoding="utf-8")), a.max_width)
    except (ValueError, KeyError, json.JSONDecodeError) as e:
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
