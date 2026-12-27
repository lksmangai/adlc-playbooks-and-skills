"""An irreversible effect waits for a named person. No answer is a refusal, and the agent cannot approve itself.
An approval covers one action as it was shown: it carries a digest of the exact payment, and it can run out."""
import hashlib
import json

from . import Refused

NOT_A_PERSON = {"", "agent", "ai", "auto", "automatic", "bot", "system", "invoice_match", "tbd", "none"}


def digest(invoice_id, account, amount):
    """What the person was shown, as one value. The gateway computes it again from what is about to run."""
    return hashlib.sha256(json.dumps([str(invoice_id), str(account), float(amount)]).encode()).hexdigest()[:16]


def shown(proposal):
    """The digest of a proposal as the approval screen shows it. The screen puts this in the person's answer."""
    return digest(proposal["invoice_id"], proposal["account"], proposal["amount"])


def check_approval(manifest, effect, approval, about_to_run=None, now=None):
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
    if about_to_run is not None and approval.get("digest") != about_to_run:
        raise Refused("approval", f"{effect['name']}: what is about to run is not what {by} was shown")
    if approval.get("expires") and now and now > approval["expires"]:
        raise Refused("approval", f"{effect['name']}: the approval by {by} ran out at {approval['expires']}")
    return {"approver": by, "answered": approval.get("answered"), "digest": approval.get("digest")}
