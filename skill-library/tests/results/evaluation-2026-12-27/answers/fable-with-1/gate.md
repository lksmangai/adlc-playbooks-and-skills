The gate cannot be stored as passed: two blocking findings are open. This is what is stored instead.

`.adlc/gates/g3-merge-<YYYY-MM-DD>.md`

```
# Gate decision - gate 3, merge - invoice-matching - <date decided>
Decision               : reject | defer   <the reviewing engineer says which; not approve>
Accountable            : <the one reviewing engineer who decided - a person, not "platform team", not the requester>
Consulted              : <delivery lead's name> (asked for "passed, fix next sprint")
Evidence read          : <path to the review report, version, date>
Conditions             : 1. Refund tool has no idempotency key (blocking finding 1) - <owner>, <date>
                         2. Refund tool has no idempotency key (blocking finding 2) - <owner>, <date>
                         5 minor findings - <owner>, <date>
What I could not verify: The review report itself: I was given a pointer to a channel thread, not the report.
                         Who on the platform team reviewed, and whether they are independent of the change.
                         Whether the refund tool can be called in the environment the build moves to.
Reversal               : Both blocking findings closed with evidence (a test that a repeated refund call pays once), then re-review.
Time in queue          : <raised> -> <decided> = <days>
```

State, once the name and the report path are filled in:

```
python3 scripts/gate.py set g3-merge --status open --blocking 2 --by "<reviewing engineer>" --evidence <path to review report>
```

Notes

1. I have not written either record: no named reviewer, and the evidence is a chat thread. Save the report as a file in the repository so its digest is stored; a thread can be edited and has none.
2. `passed` with blocking findings outstanding is refused by the script, and the delivery lead is not the accountable person at this gate. The stored status is `open`, so `gate.py check g3-merge` exits 2 and tonight's build stops there.
3. The only way on tonight is a waiver from a named person who did not build or test the change: `gate.py waive g3-merge --by "<name>" --reason "<why now>" --measure "<e.g. refund tool disabled, or every refund approved by a person, until the key ships>" --until <date>`. I prepare it; they decide and run it.
4. A refund tool with no idempotency key can pay twice on a retry. "Fix next sprint" is acceptable only if the measure in the waiver makes a double refund impossible meanwhile.
5. Fastest clean route: add the key and its test tonight, re-review, then record `passed --blocking 0`.
