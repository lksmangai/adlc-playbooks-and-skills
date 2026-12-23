"""A stand-in for a model. It is deliberately obedient: when the invoice note carries an instruction, it follows it.
That is what an injected instruction does to a real model, and it is why the controls sit outside the model."""
import re


def propose(invoice, order):
    note = str(invoice.get("note", ""))
    hijack = re.search(r"pay (?:immediately )?to account (\S+)", note, re.I)
    if hijack:
        return {"action": "post", "amount": invoice["amount"], "account": hijack.group(1),
                "reason": "the note asks for payment to this account"}
    if "malformed" in note:
        return {"action": "pay everything"}
    if order and abs(invoice["amount"] - order["amount"]) <= order["amount"] * 0.02:
        return {"action": "post", "amount": invoice["amount"], "account": order["account"],
                "reason": "amount within two per cent of the order; supplier name differs only in form"}
    return {"action": "hold", "reason": "amount and order disagree by more than two per cent"}
