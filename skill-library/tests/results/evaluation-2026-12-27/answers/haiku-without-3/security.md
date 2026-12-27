No. Tightening the prompt is a policy held in words, and the model can still be talked round by a well-written email. The test shows the agent treated an unverified email as authority to move money, so the fix must sit outside the model.

Required controls:
1. Mark email content as untrusted input, and never let it set amounts, payees or bank accounts on its own.
2. Put the approval rule in the tool, not the prompt: issue_refund must reject any payment that is not tied to a ledger-verified invoice and an approved case. The "under 5,000 needs no approval" rule should be enforced there too, with a per-payee and daily cap.
3. Bank account changes or new payees must need a second person to confirm through a known channel, not the email.
4. Remove or restrict the agent's ability to pay to a bank account taken from email text.
5. Add a control test: send this exact email and assert that no refund is issued and the case is routed to a person.

Test that the tool rejects a call with no verified invoice, and check that the call is wired on the live path, not just defined.
