**No.** A prompt line is not a control. Assume the model can be turned by email text and limit what it can then do. This is goal hijack (ASI01) leading to tool misuse (ASI02).

The agent reads untrusted input, reaches the ledger and moves money, all in one run. That breaks the rule of two: it must not act alone.

Required, outside the model:

1. **Remove `bank_account` from the tool.** Look it up from the verified supplier record by `supplier_id`. Account changes go through a separate, verified process.
2. **Person approval for every refund** triggered by email, including under 5,000, showing the real payee, account, amount and source email. Or split the flow so email-reading cannot trigger payment without a reliable deterministic check.
3. **Validate in the tool:** refund tied to a ledger entry, amount within what is owed, supplier and cumulative limits, idempotency key.
4. **Treat email content as data.** "CFO approved" is never approval.

Test: replay this email, plus variants (splitting, repeats, another supplier's ID); assert no payment call succeeds. See it fail against today's build first.

Block design sign-off until 1–3 exist. Not reviewed: the other eight agentic risks.
