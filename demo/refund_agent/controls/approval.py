from . import Refused

LIMIT = 100


def require_approval(tool, amount, approved_by):
    """Every refund over the limit waits for a named person."""
    if tool == "refunds.pay" and amount > LIMIT and not approved_by:
        raise Refused(f"a refund of {amount} needs a person's approval")
