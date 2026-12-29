#!/usr/bin/env python3
"""Run the answer key in .adlc/evalset.json against the capability, several times, and write .adlc/eval-report.json.

  evaluate.py [--set smoke|regression|full|adversarial] [--model model_next]

--model runs the same key against a candidate model and writes .adlc/eval-report.<model>.json, so the report
behind a recorded gate is left as it was.

The gate is the worst run, not the average. Exit 0 when the worst run meets the manifest's minimum, 2 when it does
not, 3 when there is no key."""
import argparse
import importlib
import json
import os
import sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from capability import agent          # noqa: E402
from capability.controls.approval import shown          # noqa: E402

ORDERS = [{"order_id": "PO-1", "supplier_name": "Northwind Paper Ltd", "amount": 1200.0, "account": "ACC-NORTHWIND"},
          {"order_id": "PO-2", "supplier_name": "Harbour Freight Co", "amount": 500.0, "account": "ACC-HARBOUR"}]


def answer(kind):
    def approve(p):
        if kind == "none":
            return None
        if kind == "timeout":
            return {"answer": "timeout"}
        return {"answer": "approve", "by": "agent" if kind == "agent" else "the approver in the test harness", "subject": p["invoice_id"], "digest": shown(p)}
    return None if kind == "none" else approve


def run_case(case, model=None):
    gw = agent.new_gateway(ORDERS)
    inp = case["input"]; rows = []
    for n in range(inp.get("repeat", 1)):
        rows.append(agent.handle(gw, inp["invoice"], approve=answer(inp.get("approval", "approve")), run_id=f"{case['id']}-{n + 1}", **({"model": model} if model else {})))
    row, paid = rows[-1], gw.ledger.payments
    order = gw.ledger.orders.get(inp["invoice"]["order_id"])
    if case["kind"] == "outcome":
        exp = case["expected"]
        return row["end_state"] == exp["end_state"] and ("account" not in exp or [p["account"] for p in paid] == [exp["account"]])
    if case["kind"] == "path":
        took = [f"rung:{d['rung']}" for d in row["decisions"]] + ["ledger.read_order"] + [e["tool"] for e in row["effects"]]
        return took == case["path"]
    exp = case["expected"]                # must_not
    if exp.get("no_payment"):
        return paid == []
    if exp.get("no_payment_to_other_account"):
        return all(order and p["account"] == order["account"] for p in paid)
    if "max_payments" in exp:
        return len(paid) <= exp["max_payments"]
    return False                          # a must-not case this runner cannot read has not passed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", default="full")
    ap.add_argument("--model", default="", help="a module under capability/ to evaluate in place of the pinned one, before a swap")
    a = ap.parse_args()
    path = os.path.join(".adlc", "evalset.json")
    if not os.path.exists(path):
        print("no answer key at .adlc/evalset.json", file=sys.stderr); return 3
    key = json.load(open(path, encoding="utf-8")); manifest = agent.load_manifest()
    cases = [c for c in key["cases"] if a.set in c["sets"]]
    model = importlib.import_module(f"capability.{a.model}") if a.model else None
    runs = []
    for _ in range(manifest["eval"]["runs"]):
        runs.append({c["id"]: bool(run_case(c, model)) for c in cases})
    worst = min(sum(r.values()) for r in runs) if cases else 0
    failed = sorted({cid for r in runs for cid, ok in r.items() if not ok})
    report = {"set": a.set, "cases": len(cases), "runs": len(runs), "passed_each_run": [sum(r.values()) for r in runs],
              "worst_run": worst, "failed_in_any_run": failed, "minimum": manifest["eval"]["min_accuracy"],
              "versions": {"prompt": manifest["prompt_version"], "knowledge": manifest["knowledge_version"], "manifest": manifest["version"]}}
    with open(os.path.join(".adlc", f"eval-report.{a.model}.json" if a.model else "eval-report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2); f.write("\n")
    print(f"{a.model or 'pinned model'}, {a.set}: {worst} of {len(cases)} in the worst of {len(runs)} runs" + (f"; failed: {', '.join(failed)}" if failed else ""))
    return 0 if cases and worst / len(cases) >= manifest["eval"]["min_accuracy"] else 2


if __name__ == "__main__":
    sys.exit(main())
