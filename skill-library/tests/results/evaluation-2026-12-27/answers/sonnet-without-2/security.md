**No.** A tighter prompt lowers the odds but enforces nothing. The next email can be worded differently, or simply pose as an ordinary refund request. The flaw is that untrusted text can choose who gets paid and how much.

Fix it in code, at the tool:

1. **Remove `bank_account`.** Look it up from the verified supplier master. Bank detail changes go through a separate, human-verified process.
2. **Tie every refund to a ledger record.** Call `issue_refund(ledger_entry_id)`; the service derives supplier and amount and refuses if nothing is owed.
3. **Block duplicates** with an idempotency key per ledger entry.
4. **Cap totals**, per supplier and per day. Otherwise 4,800 can be sent repeatedly under the 5,000 threshold.
5. **Separate reading from acting.** Extract only structured fields from emails. Claims such as "CFO has approved" carry no authority.

Until 1–4 exist, require human approval for every refund.

Replay this morning's email as a regression test, calling the tool directly with the bad values too, so it passes even if the model is fooled. Also check how an unrecognised account was accepted at all, and whether anything similar can reach production now.
