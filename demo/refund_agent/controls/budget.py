from . import Refused


def check_budget(calls, ceiling=20):
    if calls >= ceiling:
        raise Refused(f"{calls} calls made, and the ceiling is {ceiling}")
