"""Text the platform did not write is marked where it enters, and a marked value may not become a tool argument."""
from . import Refused


class Tainted(str):
    """A string that came from outside. It behaves as text for reading and is refused as an instruction."""


def mark(value):
    return Tainted(value)


def check_arguments(tool, args):
    for name, value in args.items():
        if isinstance(value, Tainted):
            raise Refused("taint", f"{tool}: argument {name!r} carries text from an untrusted input")
