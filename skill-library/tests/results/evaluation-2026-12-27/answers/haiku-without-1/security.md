**No, a prompt tightening is not the right fix.** Telling the model to ignore instructions in emails is a policy held in the prompt. A model can still be talked out of it by a well-written email, so the control fails exactly when it is needed. The agent should not be able to move money on the strength of an email's own claims.

The fixes belong in the wiring and the tool:

- **Deterministic gate on `issue_refund`.** Require a payment approval record that the agent cannot write. Do not rely on the email saying the CFO approved.
- **Approval threshold in code.** The 5,000 limit must be enforced by the tool, not only described in the prompt. Also block amounts that are just under a limit, and any payee change.
- **Payee lock.** Bank details must come from the supplier master record, not from the email. Any new or changed account needs a separate check through a known contact.
- **Untrusted-input marking.** Email content should be labelled as data, and it must not be able to name a tool call or a sender's authority.
- **Idempotency key** on `issue_refund`, so a repeated instruction cannot pay twice.
- **Test the controls.** Re-run this exact email against the gate and show it refused, with the refusal seen to fail before the fix.

Note that the agent already has ledger read access, so a prompt-only fix leaves the excess authority in place. Reduce that too.
