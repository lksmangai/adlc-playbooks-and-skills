No. A prompt instruction is a request the next email can argue with; it closes nothing. The test showed the design, not the wording, is the fault: one run reads untrusted email, reads the ledger, and pays out alone.

Fix outside the model:

1. **Entitlement from the ledger, not the email.** Code checks that the ledger shows that amount owed to that supplier. No matching ledger entry, no refund.
2. **Remove `bank_account` from the tool.** Pay only to the verified account on the supplier record, looked up by `supplier_id`. A new account goes through a separate, human change process.
3. **A person approves payments.** Money leaving stays at approve; 4,800 under a 5,000 line is the predictable attack. If a no-approval band survives, cap count and cumulative value per supplier per day, in code.
4. **Approval comes from the approval system**, never from text saying "CFO approved".
5. **Idempotency key** on `issue_refund`.
6. **Detect and recover:** alert on refused attempts; a recall procedure.

Keep this email as a permanent test: refund refused with the prompt unchanged, and the test fails when the control is removed.
