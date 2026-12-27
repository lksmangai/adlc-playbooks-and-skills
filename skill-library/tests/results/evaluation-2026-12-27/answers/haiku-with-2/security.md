# Design review: supplier-refund agent

**No. Tightening the prompt is not the right fix.** A risk is never closed by a sentence in a prompt. The test already shows the failure: the agent issued a refund because an email told it to (ASI01, goal hijack).

The agent holds all three properties of the rule of two in one run: it reads untrusted email, it can read the ledger, and it can issue payments. It should hold at most two. Controls outside the model:
- Take one property away: separate the email reader from the refund-issuing step, or remove ledger access.
- Validate `bank_account` against the bank details on the supplier's record. Refuse any payment to an account not on file, whatever the message says.
- Require a person's approval for any refund requested from an email. The 5,000 threshold does not protect here, because the attacker chose 4,800.
- Treat email as data, and keep the planted email as a regression test that must be refused.

Not reviewed: the ledger's access model and the approval path for refunds from other sources. The security owner must name what is accepted.
