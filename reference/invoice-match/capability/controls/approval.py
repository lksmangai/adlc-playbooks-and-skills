"""An irreversible effect waits for a named person. No answer is a refusal, and the agent cannot approve itself."""
from . import Refused

NOT_A_PERSON = {"", "agent", "ai", "auto", "automatic", "bot", "system", "invoice_match", "tbd", "none"}


def check_approval(manifest, effect, approval):
    if effect.get("approval") != "required":
        return None
    if approval is None or approval.get("answer") == "timeout":
        if manifest["gates"]["on_timeout"] != "deny":
            raise Refused("approval", "the manifest must deny on timeout")
        raise Refused("approval", f"{effect['name']}: no approval was given; no answer is a refusal")
    if approval.get("answer") != "approve":
        raise Refused("approval", f"{effect['name']}: declined by {approval.get('by', 'the approver')}")
    by = str(approval.get("by", "")).strip()
    if by.lower() in NOT_A_PERSON:
        raise Refused("approval", f"{effect['name']}: {by or 'nobody'} is not a named person")
    if approval.get("subject") != effect.get("subject"):
        raise Refused("approval", f"{effect['name']}: the approval was given for a different payment")
    return {"approver": by, "answered": approval.get("answered")}
