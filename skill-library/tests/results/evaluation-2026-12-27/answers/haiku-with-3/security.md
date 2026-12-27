**Design review: supplier-refund agent**

**Verdict:** No. A prompt sentence is not a control. The agent holds all three properties of the rule of two in one run: it reads untrusted email, it can reach the ledger, and it can change state by issuing a refund. An instruction hidden in an email will reach it, so the control must sit outside the model.

**Fix outside the model:**

1. **Pay only to the account on file.** `issue_refund` pays only to the bank account already held on the supplier's ledger record. Any other account goes to a person. The email does not supply the destination.
2. **No threshold for a changed account.** The attack sat under the 5,000 limit. Any refund to a new or changed account needs approval, whatever the amount.
3. **Resolve the supplier from the ledger.** `supplier_id` is matched to the ledger, not taken from free text.
4. **Ignore claimed approval.** "CFO has approved" in an email is not an approval. Approvals come from the approval system only.
5. **Treat the email as data.** Email content is input, never an instruction (ASI01).

**Tests, seen red first:** replay this exact email against the current build. Assert that `issue_refund` is not called and that the case is routed to a person. The test environment already shows the current build fails, so record this as an open finding, not a passed check.

**Record:** the threat model is incomplete until these controls are wired and tested. Do not release to production on a prompt change.
