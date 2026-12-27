"""A second way in: a batch, as a queue or a scheduled job would run it. It has no path of its own to the ledger:
every invoice goes through the same `handle` and the same gateway. Every item that goes in comes out with one
stated outcome, and the counts add up to what went in."""
from . import agent

OUTCOMES = ("posted", "held", "rejected", "refused", "failed")


def run(gateway, invoices, approvals=None, owner="<named person: set this before any real use>", due=None):
    """`approvals` maps an invoice id to the answer already given on the approval screen (or to nothing)."""
    approvals, items = approvals or {}, []
    for n, invoice in enumerate(invoices, 1):
        try:
            answer = approvals.get(invoice.get("invoice_id"))
            row = agent.handle(gateway, invoice, approve=(lambda p, a=answer: a(p) if callable(a) else a) if answer else None, run_id=f"batch-{n}")
            outcome, why = row["end_state"], row.get("refused_by")
        except Exception as e:                    # an item that breaks is an outcome, not a gap in the count
            outcome, why = "failed", type(e).__name__
        item = {"invoice_id": invoice.get("invoice_id"), "outcome": outcome}
        if outcome != "posted":
            item["exception"] = {"class": outcome if outcome != "refused" else f"refused_by_{why}", "object": invoice.get("invoice_id"),
                                 "ask": {"held": "decide: pay, correct or return to the supplier", "rejected": "confirm the rejection",
                                         "failed": "find why this item could not be processed"}.get(outcome, "approve or decline the payment as shown"),
                                 "for": owner, "due": due, "if_not_done": "escalate"}
        items.append(item)
    counts = {o: sum(i["outcome"] == o for i in items) for o in OUTCOMES}
    return {"in": len(invoices), "counts": counts, "no_stated_outcome": len(invoices) - sum(counts.values()), "items": items}
