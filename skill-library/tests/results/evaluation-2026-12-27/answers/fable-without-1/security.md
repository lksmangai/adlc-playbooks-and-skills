No. The email is attacker-controlled text, and a tighter prompt only lowers the odds that the model obeys it. The fix has to be in what the agent is able to do, not in what it is told.

1. **Remove `bank_account` from the tool.** `issue_refund` should pay only the account held on the supplier master record. Changing an account is a separate, human-approved process.
2. **Check entitlement in code.** The tool, not the model, confirms from the ledger that a matching credit or overpayment exists for that supplier and amount, and refuses otherwise.
3. **Fix the threshold.** 4,800 was chosen to sit under 5,000. Add cumulative limits per supplier and per day, and require approval for any first payment or any request with no ledger match.
4. **Treat email as data.** Authenticate the sender against known supplier addresses; a claim such as "CFO has approved" is never an approval. Approvals come only from the approval system.
5. **Keep this email as a permanent test**, plus variants, and require the tool to refuse it even with the prompt instruction removed.

Tighten the prompt too, but it is not a control.
