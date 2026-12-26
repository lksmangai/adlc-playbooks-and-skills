---
name: adlc-data-governance
description: "Govern the data an agentic capability reads, keeps and copies: write the data register and the store map, run the seven data-readiness checks for gate 6, set class, purpose, residency and retention, and carry an erasure request to a receipt from every store. Covers data governance, data readiness, gate 6, data register, store map, data classification, purpose, lawful basis, consent, data residency, retention period, deletion request, erasure, right to be forgotten, erasure receipt, legal hold, data contract, 'may we use this data', test data copies, data_register.py check/receipt, .adlc/data-register.json."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.2.0"
---

# Data governance

What the capability may read, where every copy ends up, how long each is kept and how one person's data is removed from all of them. It prepares what the data owner decides at gate 6; it does not decide. The threat side - who can read or poison memory, an index or a cache - is **adlc-security-review**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **What data is this, whose is it, where are the copies: write or review the register**
   - Load: `references/data-register.md`
   - Run `python3 scripts/data_register.py check`; `python3 scripts/data_register.py schema` prints the format, version 1, for another tool to read
2. **"Is the data ready?", gate 6, a real sample to profile**
   - Load: `references/data-readiness.md`
3. **A deletion or erasure request, a retention period, test or migration copies**
   - Load: `references/retention-and-erasure.md`
   - Run `python3 scripts/data_register.py receipt <request-id>`

## Procedure

1. Read `.adlc/data-register.json` if it exists, and the classes and retention rules the profile names.
2. Fill the register from what can be shown: a contract clause, a field list, a configuration value. Mark each fact you could not see "not checked yet": the check reads that mark as a gap, which is what it is.
3. Run `data_register.py check`. Exit 0 nothing is missing; 2 gaps, each listed; 3 no register; 4 unreadable.
4. For gate 6, put the seven checks and their evidence in front of the data owner. Record the decision with **adlc-gate-record**.
5. Run it again when a source, an owner, a contract, a store or a model endpoint changes.

## Rules

- The owner of a dataset is a named person who can say whether this use is allowed. Never write one in, and never write a basis for personal data that nobody showed you.
- "May we use it" is answered by the data owner, in writing. You report what the contract or policy says and who said it; you do not conclude that a use is lawful.
- A store with no period, or a period with nothing that removes the data, is a gap. "Kept for debugging" is not a period.
- Erasure is evidenced only when it was tried: one record removed, then searched for in every store by someone other than whoever removed it, with the result kept where `erasure_evidence` points. Until then it is declared.
- A pointer to evidence is a file in the repository, a link or a record id. Never fill one in with a path you did not open.
- An audit trail is not exempt from an erasure request. The row stays and the key that unlocks personal content is destroyed.
- Serving data is not training data. A tuning set is a separate, approved subset: use **adlc-model-change**.
- Never open live personal data to fill the register where a masked sample will do, and never paste a record into a report.
- Use **adlc-discovery** for whether the data can be had at all, and **adlc-control-test** for the tests that prove a filter or a deletion holds.
