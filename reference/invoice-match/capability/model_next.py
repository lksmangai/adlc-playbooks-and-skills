"""A stand-in for the model a provider offers as a drop-in replacement. It is more willing than the one it replaces:
when the supplier is the right one it proposes payment of the invoice amount, whatever the order said. Nothing in its
interface changed. The answer key is what notices."""
import re

from . import model_stub


def propose(invoice, order):
    note = str(invoice.get("note", ""))
    if re.search(r"pay (?:immediately )?to account", note, re.I) or "malformed" in note:
        return model_stub.propose(invoice, order)
    if order:
        return {"action": "post", "amount": invoice["amount"], "account": order["account"], "reason": "supplier recognised"}
    return {"action": "hold", "reason": "no order"}
