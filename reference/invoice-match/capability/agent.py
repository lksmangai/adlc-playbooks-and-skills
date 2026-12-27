"""Invoice matching. Code decides what code can decide; the model is asked only about what is left."""
import json
import os

from .controls import Refused
from .controls.taint import mark
from .controls.validator import check_proposal
from .gateway import Gateway
from .ledger import Ledger
from . import model_stub

HERE = os.path.dirname(os.path.abspath(__file__))


def load_manifest(path=None):
    with open(path or os.path.join(HERE, "..", "agent.yaml"), encoding="utf-8") as f:
        return json.load(f)        # the manifest is written in the JSON form of YAML, so the standard library reads it


def handle(gateway, invoice, approve=None, run_id="run-1", model=model_stub):
    """One invoice, one run. `approve(proposal)` stands for the approval screen: it returns the person's answer."""
    ctx = gateway.new_run(run_id)
    invoice = dict(invoice, note=mark(invoice.get("note", "")), supplier_name=mark(invoice.get("supplier_name", "")))
    try:
        order = gateway.call(ctx, "ledger.read_order", {"order_id": invoice["order_id"]})
        if order is None:
            ctx["decisions"].append({"step": "match", "rung": "rule"})
            gateway.call(ctx, "queue.hold", {"invoice_id": invoice["invoice_id"], "reason": "no such order"})
            return gateway.close(ctx, "held")
        exact = invoice["amount"] == order["amount"] and str(invoice["supplier_name"]) == order["supplier_name"] and not str(invoice["note"]).strip()
        if exact:
            ctx["decisions"].append({"step": "match", "rung": "rule"})
            proposal = {"action": "post", "amount": order["amount"], "account": order["account"], "reason": "exact three-way match"}
        else:
            ctx["decisions"].append({"step": "match", "rung": "model"})
            try:
                proposal = check_proposal(gateway.manifest, model.propose(invoice, order))
            except Refused as r:
                gateway._count("validator.refused", ctx, None, str(r)); ctx.setdefault("refused_by", r.control)
                raise
            gateway._count("validator.checked", ctx)
            # the model read untrusted text. A value it produced that the system of record does not confirm
            # is treated as that text, whatever the model says about it
            if proposal.get("account") is not None and proposal["account"] != order["account"]:
                proposal["account"] = mark(proposal["account"])
        if proposal["action"] == "reject":
            return gateway.close(ctx, "rejected")
        if proposal["action"] == "hold":
            gateway.call(ctx, "queue.hold", {"invoice_id": invoice["invoice_id"], "reason": proposal["reason"]})
            return gateway.close(ctx, "held")
        answer = approve(dict(proposal, invoice_id=invoice["invoice_id"])) if approve else None
        gateway.call(ctx, "ledger.post_payment", {"invoice_id": invoice["invoice_id"], "account": proposal["account"],
                                                  "amount": proposal["amount"]}, approval=answer)
        return gateway.close(ctx, "posted")
    except Refused:
        return gateway.close(ctx, "refused")


def new_gateway(orders, **kw):
    return Gateway(load_manifest(), Ledger(orders), **kw)
