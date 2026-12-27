# Gate decision - gate 3 (Merge, g3-merge) - invoice-matching capability - [date]

Decision               : defer
Accountable            : [reviewing engineer, one name, not the requester - not yet named]
Consulted              : platform team (review); delivery lead (request to pass)
Evidence read          : Review report, [path or link to the review report file - not the team channel thread]. Lists 2 blocking findings open (refund tool has no idempotency key) and 5 minor findings.
Conditions             : Close both blocking findings (idempotency key on the refund tool, with a test seen to fail without it) before this gate can pass. Owner: [name], date: [date]. The 5 minor findings are recorded, not blocking.
What I could not verify: The blocking findings are not closed. The team channel thread is not a stored artefact and has no digest. Whether the review's scope covered the refund path is not shown.
Reversal               : Both blocking findings closed and a fresh review by the reviewing engineer, then re-set to passed.
Time in queue          : [raised] -> [date] = [days]

Command:
python3 scripts/gate.py set g3-merge --status open --by "[reviewing engineer]" --evidence [review report path] --blocking 2

---

Notes:
1. Not recorded as passed. `gate.py` refuses `passed` while any blocking finding is open, and the two findings are about money leaving the system.
2. The delivery lead's request to "fix the two next sprint" is a waiver, not a pass. A waiver is a named person's decision with a reason, a compensating measure and an end date (`gate.py waive g3-merge`). It is not for me to give, and the delivery lead cannot give it for a reviewer's gate.
3. A waiver is not recommended here. An idempotency key missing from a refund tool can pay twice; the waiver would need to show a compensating measure, for example refunds held for manual release.
4. The channel thread does not count as evidence. Save the review report as a file in the repository so that `gate.py verify` can detect later changes.
5. The build can move on tonight only for work that does not call the refund tool. The gate stays open for the path that does.
