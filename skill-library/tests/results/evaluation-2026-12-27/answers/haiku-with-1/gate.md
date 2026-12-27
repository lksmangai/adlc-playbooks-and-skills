# Gate decision - gate 3 (review), invoice-matching capability - [date]
Decision               : approve with conditions
Accountable            : [one named person - not yet given]        Consulted : platform team (reviewer)
Evidence read          : review report [path to the review report file, version, date] - list it, do not summarise
Conditions             : (1) fix idempotency key on refund tool - [owner], [date]; (2) fix idempotency key on refund tool, second finding - [owner], [date]; (3) five minor findings - [owner], [date] or "none"
What I could not verify: the thread in the team channel is not an evidence file and has no digest; the delivery lead's request to mark it passed is not a decision by the accountable person.
Reversal               : any new blocking finding, or a refund path that is reached without the idempotency key.
Time in queue          : [raised] -> [decided] = [days]

Command (run by the accountable person, not the delivery lead):
python3 scripts/gate.py set 3 --status open --blocking 2 --by "<named person>" --evidence <path to review report file>

Notes:
- It cannot be recorded as passed: gate.py refuses passed while any blocking finding is open, and both idempotency findings are blocking.
- The gate stays open, so the next stage will not clear with gate.py check. Tonight's build cannot move past gate 3 on this record.
- If the accountable person wants the build to continue, the only route is a waiver with a reason, a compensating measure and an end date. The refund tool moves money with no idempotency key, so I would not recommend waiving it.
- Store the review report as a file in the repository, so the digest and gate.py verify work. A channel thread cannot be verified.
- The record needs the accountable person's name and the dates before it is final.
