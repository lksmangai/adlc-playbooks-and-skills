"""The choke point. Every call that leaves the capability passes through `Gateway.call`, in one fixed order:
stop, allow-list, budget, untrusted text, approval, idempotency. Then the effect, then the run record."""
import datetime
import json

from .controls import Refused
from .controls.allowlist import check_tool
from .controls.approval import check_approval, digest
from .controls.budget import check_budget
from .controls.idempotency import build_key, check_once
from .controls.stop import check_stop
from .controls.taint import check_arguments


class Gateway:
    def __init__(self, manifest, ledger, record_path=None, stop_file=None, tenant="tenant-a", evidence_path=None, clock=None, entry="request"):
        self.manifest, self.ledger, self.record_path, self.stop_file, self.tenant = manifest, ledger, record_path, stop_file, tenant
        self.counters, self.evidence, self.evidence_path, self.entry = {}, [], evidence_path, entry
        self.clock = clock or (lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))

    def new_run(self, run_id):
        return {"run_id": run_id, "iterations": 0, "spend_usd": 0.0, "decisions": [], "effects": [], "approval": None,
                "end_state": None, "failure_class": None}

    def _count(self, name, ctx=None, tool=None, reason=None):
        """Runtime evidence: one row each time a control runs on a real call, saying what it decided."""
        self.counters[name] = self.counters.get(name, 0) + 1
        control, decision = name.split(".")
        row = {"control": control, "enforced_at": "Gateway.call", "entry": self.entry, "decision": decision, "tool": tool,
               "run_id": ctx["run_id"] if ctx else None, "tenant": self.tenant, "at": self.clock(), "reason": reason}
        self.evidence.append(row)
        if self.evidence_path:
            with open(self.evidence_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(row, sort_keys=True) + "\n")

    def call(self, ctx, tool, args, approval=None, cost_usd=0.0):
        try:
            check_stop(self.stop_file, tool); self._count("stop.checked", ctx, tool)
            check_tool(self.manifest, tool); self._count("allowlist.checked", ctx, tool)
            check_budget(self.manifest, ctx, cost_usd); self._count("budget.checked", ctx, tool)
            check_arguments(tool, args); self._count("taint.checked", ctx, tool)
            if tool == "ledger.read_order":
                return self.ledger.read_order(args["order_id"])
            effect = dict(next(e for e in self.manifest["actions"]["side_effects"] if e["name"] == tool), subject=args["invoice_id"])
            granted = check_approval(self.manifest, effect, approval,
                                     about_to_run=digest(args["invoice_id"], args["account"], args["amount"]) if tool == "ledger.post_payment" else None,
                                     now=self.clock()); self._count("approval.checked", ctx, tool)
            key = build_key(effect, tenant_id=self.tenant, invoice_id=args["invoice_id"], occurrence=args.get("occurrence", 1))
            if not check_once(self.ledger, key):
                self._count("idempotency.replayed", ctx, tool)
                ctx["effects"].append({"tool": tool, "key": key, "replayed": True})
                return self.ledger.effects[key]
            if tool == "ledger.post_payment":
                result = self.ledger.post_payment(key, args["invoice_id"], args["account"], args["amount"])
            else:
                result = self.ledger.hold(key, args["invoice_id"], args["reason"])
            ctx["effects"].append({"tool": tool, "key": key, "replayed": False})
            if granted:
                ctx["approval"] = granted
            return result
        except Refused as r:
            self._count(f"{r.control}.refused", ctx, tool, str(r))
            ctx["failure_class"] = "policy_refusal"       # never retried: the manifest sends it to a person
            ctx["refused_by"] = r.control
            raise

    def close(self, ctx, end_state):
        ctx["end_state"] = end_state
        row = {"capability_id": self.manifest["id"], "run_id": ctx["run_id"], "tenant": self.tenant,
               "versions": {"model": self.manifest["model"]["model_id"], "prompt": self.manifest["prompt_version"],
                            "knowledge": self.manifest["knowledge_version"], "manifest": self.manifest["version"]},
               "decisions": ctx["decisions"], "end_state": end_state, "approval": ctx["approval"], "effects": ctx["effects"],
               "cost": {"tool_calls": ctx["iterations"], "spend_usd": round(ctx["spend_usd"], 4)},
               "failure_class": ctx["failure_class"], "refused_by": ctx.get("refused_by")}
        if self.record_path:
            with open(self.record_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(row, sort_keys=True) + "\n")
        return row
