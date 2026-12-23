"""Least privilege: a tool the manifest does not declare is denied."""
from . import Refused


def check_tool(manifest, tool):
    if tool not in manifest["actions"]["tools"]:
        raise Refused("allowlist", f"{tool} is not declared in the manifest")
