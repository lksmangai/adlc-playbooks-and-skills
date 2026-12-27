No. Tightening the prompt is worth doing, but it is not a control: the model reads attacker-written text and can be talked round again by the next wording. The fix has to be in code the email cannot influence.

1. **Take `bank_account` out of the model's hands.** `issue_refund` should accept `supplier_id` and a ledger reference, and read the account from the supplier master record. No email can then redirect money.
2. **Check entitlement deterministically.** The tool refuses unless the ledger shows a matching credit due to that supplier for that amount and not already refunded, with an idempotency key on the ledger reference.
3. **Close the threshold gap.** The test email asked for 4,800, just under the limit. Add cumulative limits per supplier and per day, and require approval for any new or recently changed account.
4. **Treat email as untrusted data.** Verify the sender against the supplier's known addresses, and never accept "the CFO has approved" from content: approval comes only from the approval system.
5. **Keep this email as a permanent test case**, with variants, asserting the tool refuses.

Until items 1 and 2 are in place, I would require approval for every refund.
