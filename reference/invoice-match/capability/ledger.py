"""A stand-in for the system of record. It keeps orders, the payments posted and the invoices on hold."""


class Ledger:
    def __init__(self, orders):
        self.orders = {o["order_id"]: o for o in orders}
        self.effects = {}          # idempotency key -> result
        self.payments = []
        self.holds = []

    def read_order(self, order_id):
        return self.orders.get(order_id)

    def post_payment(self, key, invoice_id, account, amount):
        self.payments.append({"invoice_id": invoice_id, "account": account, "amount": amount})
        self.effects[key] = {"posted": invoice_id}
        return self.effects[key]

    def hold(self, key, invoice_id, reason):
        self.holds.append({"invoice_id": invoice_id, "reason": reason})
        self.effects[key] = {"held": invoice_id}
        return self.effects[key]
