"""What the model returned is checked before anything acts on it. A shape that is wrong is a refusal, not a guess."""
from . import Refused


def check_proposal(manifest, proposal):
    if not isinstance(proposal, dict) or proposal.get("action") not in manifest["io"]["output_actions"]:
        raise Refused("validator", "the proposal names no allowed action")
    if proposal["action"] == "post" and not isinstance(proposal.get("amount"), (int, float)):
        raise Refused("validator", "a post proposal carries no amount")
    if not isinstance(proposal.get("reason"), str) or not proposal["reason"].strip():
        raise Refused("validator", "the proposal gives no reason")
    return proposal
