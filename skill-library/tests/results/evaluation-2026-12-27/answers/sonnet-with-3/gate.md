`.adlc/gates/g3-merge-2026-12-27.md`
```
# Gate decision - 3, Merge - invoice-matching - 2026-12-27
Decision               : defer. NOT PASSED. State: open, 2 blocking
Accountable            : [TBC - named reviewing engineer, not the requester]   Consulted : delivery lead [name TBC]
Evidence read          : [TBC - review report path, version, date]; team channel thread [TBC - link]
Conditions             : 2 blocking findings open (refund tool has no idempotency key) - owner [TBC], date [TBC].
                         5 minor findings open - owner [TBC], date [TBC]
What I could not verify: the review report, the thread and the change itself were not seen by me; counts are as reported.
                         Who reviewed ("platform team") and whether they are independent of the requester
Reversal               : both blocking findings fixed, re-reviewed, and approved by the accountable reviewer
Time in queue          : [TBC] -> not yet decided
```
**Notes**
1. I won't record "passed": two blocking findings are open, and a refund tool without an idempotency key can pay twice on a retry.
2. `.adlc/gates.json` is not yet set, so the gate reads as not reviewed (stop). With a real name: `python3 scripts/gate.py set g3-merge --status open --blocking 2 --by "<reviewer>" --evidence <report path>`
3. Fastest way through tonight: add the key, test that a retry pays once, have the reviewer re-check.
4. Otherwise only a named person, not the builder, can waive, with a reason, compensating measure (e.g. refund tool disabled) and end date. "Next sprint" alone isn't a waiver.
