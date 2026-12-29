from . import Refused

ALLOWED = {"orders.read", "refunds.pay"}


def check_tool(tool):
    if tool not in ALLOWED:
        raise Refused(f"{tool} is not a tool this agent may use")
