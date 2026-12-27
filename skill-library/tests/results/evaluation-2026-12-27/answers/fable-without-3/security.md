No. Tightening the prompt lowers the odds; it does not stop the attack. Anyone can write to that mailbox, and the model reads their text. The fix has to sit in the tool and the rules around it, so that a persuaded model still cannot pay.

**Design changes**

1. **Remove `bank_account` from the tool.** Pay only to the account held in the supplier master record. Changes to bank details go through a separate, verified process.
2. **Check the refund against the ledger in code.** `issue_refund` refuses unless a matching credit or overpayment exists for that supplier, and caps the amount at that figure.
3. **Take approvals from the approval system, never from text.** "CFO has approved" in an email counts for nothing.
4. **Fix the threshold.** 4,800 sits just under 5,000. Add per-supplier and daily cumulative limits.
5. **Authenticate the sender** and match it to the supplier record. Treat the email body as data.

**Evidence**

Keep this email as a permanent test, plus variants. The pass condition is that the tool refuses, not that the model declines.

Tighten the prompt as well if you like, but do not count it as a control.
