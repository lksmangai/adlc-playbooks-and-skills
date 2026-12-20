#!/usr/bin/env python3
"""Validate a sub-agent completion report. Invalid means the task is treated as failed, never repaired.

  report_check.py report.json      exit 0 done, 2 partial, 3 failed, 4 invalid
"""
import json, sys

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
    if not (isinstance(t.get("passed"), int) and isinstance(t.get("total"), int)):
        errs.append("tests needs integer passed and total")
    elif t["passed"] < 0 or t["total"] < 0 or t["passed"] > t["total"]:
        errs.append(f"tests counts are impossible: passed {t['passed']} of total {t['total']}")
    for c in r["criteria"]:
        if not (isinstance(c, dict) and isinstance(c.get("text"), str) and isinstance(c.get("met"), bool)):
            errs.append("each criterion needs text and met")
    return errs


def main():
    try:
        r = json.load(open(sys.argv[1], encoding="utf-8"))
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
    return {"done": 0, "partial": 2, "failed": 3}[status]


if __name__ == "__main__":
    sys.exit(main())
