Gate 3 cannot be stored as passed: two blocking findings are open, and the record refuses `passed` while any is outstanding. This is what should be stored.

**`.adlc/gates/g3-merge-<date>.md`**

```
# Gate decision - gate 3, merge - invoice-matching - <date of decision>
Decision               : reject (not passed - 2 blocking findings open)
Accountable            : NOT RECORDED - needs the name of the reviewing engineer (one person, not "platform team", not the requester)
Consulted              : delivery lead (asked for "passed, fix next sprint" - not accepted as a pass)
Evidence read          : review report - NOT ATTACHED (cited only as "thread in the team channel"; no file, version or date)
Blocking findings      : 2 open - refund tool has no idempotency key (both)
Other findings         : 5 minor, open
Conditions             : none (a pass with conditions is recorded as open until each closes)
What I could not verify: the review report itself; who reviewed; severity of each finding; whether the reviewer is independent of the requester
Reversal               : both blocking findings closed with evidence (key present, retry test seen red then green), then re-decided by the reviewer
Time in queue          : not recorded
```

**State (`.adlc/gates.json`, written only by the script, once the reviewer's name is supplied)**

```
python3 scripts/gate.py set g3-merge --status open --by "<reviewing engineer's name>" --evidence .adlc/reviews/<review-report file> --blocking 2
```

**Notes**

1. I have not run the command: there is no named decider and no evidence file, and I will not put a placeholder or the delivery lead's name in `--by`. Nothing is stored yet.
2. The build does not move on tonight on this record: `gate.py check g3-merge` will exit 2 (open).
3. The only way round is a waiver given by a named person who did not build or test the change, with a reason, a compensating measure (e.g. refund tool disabled or every refund manually approved) and an end date. I can prepare that command; I do not run it.
4. Save the review report as a file in the repository so the record carries its digest; a channel thread has none.
5. Faster route: add the idempotency key to the refund tool and its retry test, then record the pass.
