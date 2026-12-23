"""One effect, one key. The key is built from the manifest's template and holds no run id and no time."""
from . import Refused


def build_key(effect, **parts):
    key = effect["idempotency_key"].format(**parts)
    if "{" in key:
        raise Refused("idempotency", "the key has an unfilled slot")
    return key


def check_once(ledger, key):
    """True when the effect is new. False when this key already produced it: the caller returns the first result."""
    return key not in ledger.effects
