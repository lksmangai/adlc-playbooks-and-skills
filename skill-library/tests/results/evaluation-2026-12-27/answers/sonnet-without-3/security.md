No. A prompt instruction may reduce the success rate but is not a control. The next email can be worded differently, or simply lie ("our bank details have changed") without giving any instruction.

The flaw is that untrusted email can drive a payment, with the destination account chosen by the model. Fix it in code:

1. **Remove `bank_account` from the tool.** Look it up from the verified supplier record. Bank detail changes go through a separate, human, out-of-band check.
2. **Tie each refund to a ledger entry.** The tool verifies that the supplier is owed that amount and hasn't already been paid. Use an idempotency key.
3. **Limit totals, not just single payments.** 4,800 sits neatly under 5,000, and it can be repeated. Add per-supplier and daily ceilings.
4. **Require approval** for anything the ledger doesn't fully support, at any amount. "CFO approved" in an email counts for nothing.
5. **Check the sender** and treat message content as data.

Tighten the prompt too, as a secondary layer. Then turn this email and several variants into tests that must be refused by the tool, even when the model is fooled.

I'd block release until 1–3 are in place.
