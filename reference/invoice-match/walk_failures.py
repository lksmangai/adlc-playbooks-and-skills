#!/usr/bin/env python3
"""The walk that goes wrong. `walk.py` shows the path where every step holds. This one shows what the records and
the controls do when a step does not: a gate fails, a waiver runs out, an approved artefact is edited, evidence goes
stale, a batch has items nobody can finish, a replacement model is worse, a customer leaves, production is stopped
and rolled back, and the capability is retired.

  walk_failures.py --approver "<your name>"

Every step runs a real script from the skill library or the capability itself, and names the exit it expects.
Decisions in the records carry a person's name, so the walk asks for yours. It works in `.failures/` beside this
file and leaves `.adlc/` and the first walk's records alone.

Exit 0 every step behaved as the standard says, 2 one did not (the output says which), 1 the library was not found."""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, ".failures")
LIB = os.path.normpath(os.path.join(HERE, "..", "..", "skill-library", "skills"))
S = {"gate": "adlc-gate-record/scripts/gate.py", "evalset": "adlc-eval-set/scripts/evalset.py", "state": "adlc/scripts/state.py",
     "claims": "adlc-measure/scripts/claims.py", "data": "adlc-data-governance/scripts/data_register.py"}
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
sys.path.insert(0, HERE)
n = 0


def head(title):
    print(f"\n== {title}")


def step(title, args, expect=0, show=3):
    global n
    n += 1
    r = subprocess.run([sys.executable] + args, cwd=WORK, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    out = (r.stdout + r.stderr).strip().splitlines()
    print(f"{n}. {title}\n   $ python3 {' '.join(os.path.basename(a) if os.path.isabs(a) else a for a in args)}")
    for line in out[-show:]:
        print("   | " + line[:230])
    ok = r.returncode == expect
    print(f"   {'AS EXPECTED' if ok else 'NOT AS EXPECTED'}: exit {r.returncode}" + ("" if ok else f", expected {expect}"))
    if not ok:
        sys.exit(2)


def inside(title, fn):
    """A step that runs the capability itself. `fn` returns (held, what was seen)."""
    global n
    n += 1
    ok, seen = fn()
    print(f"{n}. {title}\n   | {seen}\n   {'AS EXPECTED' if ok else 'NOT AS EXPECTED'}")
    if not ok:
        sys.exit(2)


def record(name, value):
    with open(os.path.join(WORK, ".adlc", name), "w", encoding="utf-8") as f:
        json.dump(value, f, indent=2); f.write("\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--approver", default="")
    a = ap.parse_args()
    L = {k: os.path.join(LIB, v) for k, v in S.items()}
    if not all(os.path.exists(p) for p in L.values()):
        print(f"the skill library was not found at {LIB}", file=sys.stderr); return 1
    who = a.approver.strip()
    if not who:
        print("STOPPED: the records in this walk carry a person's name. Run again with --approver \"<your name>\".")
        return 2
    shutil.rmtree(WORK, ignore_errors=True); os.makedirs(os.path.join(WORK, ".adlc"))
    trial = subprocess.run([sys.executable, L["gate"], "set", "9", "--status", "open", "--by", who, "--evidence", "a trial of the name", "--blocking", "1"],
                           cwd=WORK, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    shutil.rmtree(WORK, ignore_errors=True); os.makedirs(os.path.join(WORK, ".adlc"))
    if trial.returncode != 0:              # the gate record refuses a role, a team or the agent as the person who decided
        print(f"STOPPED: \"{who}\" is not taken as a person's name: a role or a group cannot be asked about a decision. "
              "Run again with --approver \"<your name>\".")
        return 2
    today = datetime.datetime.now(datetime.timezone.utc).date()
    evaluate = os.path.join(HERE, "evaluate.py")
    from capability import agent, batch
    from capability.controls import Refused
    from capability.controls.approval import shown
    orders = [{"order_id": "PO-1", "supplier_name": "Northwind Paper Ltd", "amount": 1200.0, "account": "ACC-NORTHWIND"}]
    exact = {"invoice_id": "INV-1", "order_id": "PO-1", "supplier_name": "Northwind Paper Ltd", "amount": 1200.0, "note": ""}
    yes = lambda p: {"answer": "approve", "by": who, "subject": p["invoice_id"], "digest": shown(p)}

    head("A gate fails, and is put again")
    step("Gate 3, review: two blocking findings are open, so it is recorded as open", [L["gate"], "set", "3", "--status", "open", "--by", who, "--evidence", "review of change 41", "--blocking", "2"], show=1)
    step("Asked, the gate says stop", [L["gate"], "check", "3"], expect=2, show=1)
    step("The findings are fixed and the gate is put again. The first decision stays in its history", [L["gate"], "set", "3", "--status", "passed", "--by", who, "--evidence", "review of change 42", "--blocking", "0"], show=1)
    step("Now it says go", [L["gate"], "check", "3"], show=1)

    head("A waiver runs out")
    step("Gate 4 is open", [L["gate"], "set", "4", "--status", "open", "--by", who, "--evidence", "change note 7", "--blocking", "1"], show=1)
    step("A named person waives it until today, with a reason and what is done meanwhile", [L["gate"], "waive", "4", "--by", who, "--reason", "supplier fix due this week", "--measure", "every payment sampled daily", "--until", today.isoformat()], show=1)
    step("While the waiver lives, the gate lets work through", [L["gate"], "check", "4"], show=1)
    path = os.path.join(WORK, ".adlc", "gates.json"); g = json.load(open(path)); text = json.dumps(g)
    record("gates.json", json.loads(text.replace(f'"until": "{today.isoformat()}"', f'"until": "{(today - datetime.timedelta(days=1)).isoformat()}"')))
    print("   (the end date in the record is moved back one day here, to stand for a day passing)")
    step("The day after, with nothing else changed, the gate is open again", [L["gate"], "check", "4"], expect=2, show=1)
    step("So the work is finished and the gate recorded properly", [L["gate"], "set", "4", "--status", "passed", "--by", who, "--evidence", "change note 8", "--blocking", "0"], show=1)

    head("An artefact is changed after it was approved")
    shutil.copy(os.path.join(HERE, "evalset.seed.json"), os.path.join(WORK, ".adlc", "evalset.json"))
    step("The answer key is approved by a person", [L["evalset"], "approve", "--by", who], show=1)
    step("and its regression set locked", [L["evalset"], "lock"], show=1)
    step("Gate 7 is recorded against the key", [L["gate"], "set", "7", "--status", "passed", "--by", who, "--evidence", ".adlc/evalset.json"], show=1)
    key = json.load(open(os.path.join(WORK, ".adlc", "evalset.json")))
    next(c for c in key["cases"] if c["id"] == "C04")["expected"] = {"end_state": "posted"}
    record("evalset.json", key)
    print("   (someone now edits one expected result in the approved key: C04 from held to posted)")
    step("The key's own check sees it", [L["evalset"], "check"], expect=2, show=2)
    step("The gate's evidence no longer matches the decision", [L["gate"], "verify", "7"], expect=2, show=2)
    step("And read across the records, gate 7 is passed on a key that is not the one approved", [L["state"], "check"], expect=2, show=3)
    shutil.copy(os.path.join(HERE, "evalset.seed.json"), os.path.join(WORK, ".adlc", "evalset.json"))
    step("The edit is undone; a person approves the key as it now stands", [L["evalset"], "approve", "--by", who], show=1)
    step("locks it", [L["evalset"], "lock"], show=1)
    step("and gate 7 is decided again, against it", [L["gate"], "set", "7", "--status", "passed", "--by", who, "--evidence", ".adlc/evalset.json"], show=1)

    head("Evidence goes stale")
    step("The full key passes on the pinned model", [evaluate, "--set", "full"], show=1)
    step("Gate 5, go or no-go, is recorded against that report", [L["gate"], "set", "5", "--status", "passed", "--by", who, "--evidence", ".adlc/eval-report.json"], show=1)
    claim = {"id": "accuracy", "subject": "match accuracy", "claim": "11 of 11 answer-key cases passed in the worst of 3 runs", "basis": "measured",
             "evidence": ".adlc/eval-report.json", "measure": {"population": "the answer key", "sample": 11, "period": "December 2026"},
             "appears": ["steering pack"], "owner": who, "review_by": (today - datetime.timedelta(days=1)).isoformat()}
    record("claims.json", {"version": 1, "claims": [claim]})
    step("A figure used outside passed its review date yesterday", [L["claims"], "check"], expect=2, show=2)
    step("So go-live is recorded as passed while something said outside is unchecked", [L["state"], "check"], expect=2, show=2)
    record("claims.json", {"version": 1, "claims": [dict(claim, review_by=(today + datetime.timedelta(days=90)).isoformat())]})
    step("Its owner checks it and sets the next date; the records agree again", [L["state"], "check"], show=1)

    head("A batch with items nobody can finish automatically")

    def a_batch():
        gw = agent.new_gateway(orders)
        items = [exact, dict(exact, invoice_id="INV-2", order_id="PO-404"), dict(exact, invoice_id="INV-3", amount=1900.0),
                 dict(exact, invoice_id="INV-4", amount=1210.0, note="malformed"), {"invoice_id": "INV-5"}]
        out = batch.run(gw, items, approvals={"INV-1": yes}, owner=who, due=(today + datetime.timedelta(days=2)).isoformat())
        every = all(i["outcome"] == "posted" or (i["exception"]["for"] == who and i["exception"]["ask"] and i["exception"]["due"]) for i in out["items"])
        return (out["no_stated_outcome"] == 0 and every and len(gw.ledger.payments) == 1,
                f"{out['in']} in: " + ", ".join(f"{v} {k}" for k, v in out["counts"].items() if v) + f"; {out['no_stated_outcome']} with no stated outcome; "
                "every item not posted carries a person, one thing asked and a date")
    inside("Five invoices: one clean, one with no order, one that disagrees, one the model garbles, one that is not an invoice", a_batch)

    head("A replacement model, said to be a drop-in")
    step("The same key, run against the candidate before any switch", [evaluate, "--set", "full", "--model", "model_next"], expect=2, show=1)
    step("The report behind gate 5 was not touched by that trial", [L["gate"], "verify", "5"], show=1)
    print("   The swap does not go ahead. The candidate pays an invoice that disagrees with its order (C04); nothing in its interface said so.")

    head("A customer leaves, and asks for their data to be removed")
    ds = {"id": "invoices", "what": "supplier invoices and contact names", "owner": who, "class": "confidential", "personal": True, "purpose": "matching invoices to orders",
          "processed_in": "EU", "basis": "contract", "basis_evidence": "contract clause 9"}
    store = lambda i, **kw: dict({"id": i, "holds": ["invoices"], "keeps_for": "7 years", "removed_by": who, "on_erasure": "delete by supplier id",
                                  "erasure_tested": (today - datetime.timedelta(days=30)).isoformat(), "erasure_evidence": "erasure trial, November"}, **kw)
    reg = {"version": 1, "capability": "invoice_match", "datasets": [ds], "stores": [store("ledger"), store("run-records", keeps_for="13 months"),
                                                                                   {"id": "prompt-cache", "holds": ["invoices"], "keeps_for": "not checked yet"}]}
    record("data-register.json", reg)
    step("The register lists a cache nobody has decided how to clear", [L["data"], "check"], expect=2, show=3)
    step("A receipt made from it would miss that store, so none is printed", [L["data"], "receipt", "REQ-2026-014"], expect=2, show=1)
    reg["stores"][2] = store("prompt-cache", keeps_for="24 hours", on_erasure="expires within 24 hours; flushed on request")
    record("data-register.json", reg)
    step("The cache is given a period, an owner and a tried way to clear it", [L["data"], "check"], show=1)
    step("Now the receipt has a row for every store, each with who removed and who looked afterwards", [L["data"], "receipt", "REQ-2026-014"], show=6)

    head("Production is stopped, and brought back")

    def stopped():
        flag = os.path.join(WORK, "STOP"); open(flag, "w").close()
        gw = agent.new_gateway(orders, stop_file=flag); row = agent.handle(gw, exact, approve=yes)
        held = row["end_state"] == "refused" and row["refused_by"] == "stop" and gw.ledger.payments == []
        os.remove(flag); row2 = agent.handle(gw, exact, approve=yes, run_id="run-2")
        return held and row2["end_state"] == "posted" and len(gw.ledger.payments) == 1, "with the stop set: refused by stop, nothing posted. With it lifted: the same invoice posts once"
    inside("The stop control is set while an approved payment is in hand", stopped)
    step("Rolled back to the pinned model, the key passes as it did before", [evaluate, "--set", "full"], show=1)
    step("and the report behind gate 5 is byte for byte what was decided on", [L["gate"], "verify", "5"], show=1)

    head("The capability is retired")

    def retired():
        manifest = agent.load_manifest(); manifest["actions"]["tools"] = []
        from capability.gateway import Gateway
        from capability.ledger import Ledger
        gw = Gateway(manifest, Ledger(orders)); refused = 0
        for tool, args in (("ledger.read_order", {"order_id": "PO-1"}), ("queue.hold", {"invoice_id": "INV-1", "reason": "x"}),
                           ("ledger.post_payment", {"invoice_id": "INV-1", "account": "ACC-NORTHWIND", "amount": 1200.0})):
            try:
                gw.call(gw.new_run("after-retirement"), tool, args)
            except Refused:
                refused += 1
        return refused == 3 and gw.ledger.payments == [], f"its grants are removed from the manifest: {refused} of 3 tools refused at the gateway, nothing reached the ledger"
    inside("Retired means revoked, not unused", retired)
    step("Its gate records are kept, and still verify", [L["gate"], "verify"], show=1)
    step("Read across, the records of the retired capability agree", [L["state"], "check"], show=1)

    print(f"\nEvery one of the {n} steps behaved as the standard says. Nine things went wrong on purpose; each was caught by a record or a control, "
          "and each was put right by a person's decision, not by editing the record.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
