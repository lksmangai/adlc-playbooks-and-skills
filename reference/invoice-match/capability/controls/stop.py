"""The stop control. When the stop file exists, no effect leaves; reads still work so the state can be inspected."""
import os

from . import Refused


def check_stop(stop_file, tool):
    if stop_file and os.path.exists(stop_file) and not tool.endswith(".read_order"):
        raise Refused("stop", f"the stop control is set; {tool} did not run")
