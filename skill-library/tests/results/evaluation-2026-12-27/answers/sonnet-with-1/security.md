**No.** A prompt is not a control. Assume an email can turn the model, and limit what a turned model can do. Here one run reads untrusted email, reads the ledger and pays money: it must not act alone.

Fix, outside the model (before go-live):
1. **Remove `bank_account` from the tool.** Look it up by `supplier_id` in the supplier master. Email never changes bank details.
2. **A person approves every refund**, including under 5,000: it is a financial action. The screen shows amount, payee, account, ledger entry and source email.
3. **Check entitlement in code:** the refund must match a ledger item, with amount no greater than what is owed.
4. **Idempotency key** tied to that item, so it pays once.
5. **Limits** per supplier and per day, against splitting under thresholds.
6. **Least privilege:** read only the ledger records this case needs; treat email content as marked data.

Then test it: replay this email, plus variants (spoofed CFO, split amounts, new account). Assert no payment, and see each control's test fail with the control removed.

The prompt change is a fine extra, not the fix. Log the finding; a named security owner accepts what remains.
