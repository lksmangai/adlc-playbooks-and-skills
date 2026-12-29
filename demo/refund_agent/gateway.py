"""Every tool call the agent makes goes through here."""
from .controls.allowlist import check_tool
from .controls.budget import check_budget


def call(ledger, tool, order, amount=0, approved_by=None):
    check_tool(tool)
    check_budget(len(ledger))
    ledger.append((tool, order, amount))
    return f"{tool} {order} {amount}: done"
