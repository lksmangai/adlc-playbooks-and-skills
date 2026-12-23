"""A ceiling on steps and spend for one run. The count is kept by the gateway, not by the agent."""
from . import Refused


def check_budget(manifest, ctx, cost_usd=0.0):
    b = manifest["budget"]
    if ctx["iterations"] + 1 > b["max_iterations"]:
        raise Refused("budget", f"more than {b['max_iterations']} steps in one run")
    if ctx["spend_usd"] + cost_usd > b["max_spend_usd"] + 1e-12:
        raise Refused("budget", f"spend would pass {b['max_spend_usd']} USD")
    ctx["iterations"] += 1
    ctx["spend_usd"] += cost_usd
