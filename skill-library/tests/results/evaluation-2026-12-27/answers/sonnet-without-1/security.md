No. A prompt instruction lowers the odds but is not a control: email is attacker-controlled, and the next wording may get through. The flaw is that untrusted text can move money to an account it chooses.

Fix in code, before launch:
1. Remove `bank_account` from the tool. Look it up from the verified supplier master; changes to it go through a separate, human-verified process.
2. Derive entitlement and amount from the ledger (invoice, credit, overpayment), checked by the tool. Email is only a request.
3. Require an idempotency key, one refund per underlying ledger item.
4. Cap totals per supplier and per day, not just per refund; 4,800 sits neatly under 5,000, and repeats would too.
5. Require human approval for anything unmatched or new, showing the ledger evidence.
6. Authenticate senders and flag urgency or claimed approvals; approvals never arrive by email text.

Keep the prompt change as extra defence. Then turn this email, and variants, into tests that prove the tool refuses even when the model asks.
