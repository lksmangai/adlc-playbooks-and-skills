# Gate decision - gate 3, merge (g3-merge) - invoice-matching - [date]

Decision               : defer
Accountable            : [one named person, not the requester - to be named by the delivery owner]        Consulted : platform team (review of the change)
Evidence read          : [path to the review report in the repository, with version and date] - the team-channel thread is not recorded as evidence
Conditions             : 2 blocking findings open, both: refund tool has no idempotency key - owner [name], date [date]; 5 minor findings - owner [name], date [date]
What I could not verify: that the two blocking findings are fixed; no decision by the accountable person is on record
Reversal               : both blocking findings closed and the review re-run, or a named waiver with reason, compensating measure and end date
Time in queue          : [raised] -> [decided] = [days]

Command: python3 scripts/gate.py set g3-merge --status open --by "[accountable person]" --evidence [review report path] --blocking 2

Notes:
1. Not set to passed: a passed gate needs zero blocking findings, and two are open.
2. The delivery lead's instruction is not a gate decision. The accountable person decides, and a waiver is theirs to give, with a reason, a compensating measure and an end date.
3. Do not waive the refund idempotency gap for next sprint without a named person who accepts the risk; it affects money moving twice.
4. The reviewer must not be the person who built the change, and the record must name who built it.
5. To let the build move on tonight, fix the idempotency key and have the review re-run, then record the new decision.
