#!/usr/bin/env python3
"""Validate a sub-agent completion report. Invalid means the task is treated as failed, never repaired.

  report_check.py report.json      exit 0 done, 2 partial, 3 failed, 4 invalid, 1 no file was named

A report that says done with unmet criteria or failing tests is read as partial. One that says done with no
tests run is accepted, with a note: the coordinator decides whether that task could be done untested.
"""
import json, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

REQUIRED = {"task_id": str, "status": str, "files_modified": list, "files_created": list, "tests": dict,
            "criteria": list, "blockers": list, "decisions": list, "error": (str, type(None))}


def check(r):
    if not isinstance(r, dict):
        return ["report is not an object"]
    errs = [f"missing or wrong type: {k}" for k, t in REQUIRED.items() if k not in r or not isinstance(r[k], t)]
    if errs:
        return errs
    if r["status"] not in ("done", "partial", "failed"):
        errs.append(f"unknown status {r['status']!r}")
    t = r["tests"]
    if not (type(t.get("passed")) is int and type(t.get("total")) is int):
        errs.append("tests needs integer passed and total")
    elif t["passed"] < 0 or t["total"] < 0 or t["passed"] > t["total"]:
        errs.append(f"tests counts are impossible: passed {t['passed']} of total {t['total']}")
    for c in r["criteria"]:
        if not (isinstance(c, dict) and isinstance(c.get("text"), str) and isinstance(c.get("met"), bool)):
            errs.append("each criterion needs text and met")
    return errs


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip()); return 0 if sys.argv[1:] in (["-h"], ["--help"]) else 1
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            r = json.load(fh)
    except Exception as e:
        print(f"invalid: {e}"); return 4
    errs = check(r)
    if errs:
        print("invalid: " + "; ".join(errs)); return 4
    status = r["status"]
    unmet = [c["text"] for c in r["criteria"] if not c["met"]]
    t = r["tests"]
    if status == "done" and (unmet or t["passed"] < t["total"]):
        status = "partial"
        print("downgraded to partial: says done with " + (f"{len(unmet)} unmet criteria" if unmet else "failing tests"))
    print(f"{r['task_id']}: {status}" + ("".join(f"\n  unmet: {u}" for u in unmet)))
    if status == "done" and t["total"] == 0:
        print("  note: done with no tests run - confirm that this task had nothing to test")
    return {"done": 0, "partial": 2, "failed": 3}[status]


if __name__ == "__main__":
    sys.exit(main())
