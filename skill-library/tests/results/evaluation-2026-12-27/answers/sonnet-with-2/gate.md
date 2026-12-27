`.adlc/gates/g3-merge-2026-12-27.md`

```
# Gate decision - 3, Merge - invoice matching - 2026-12-27
Decision               : defer (not passed: 2 blocking findings open)
Accountable            : [TBC - reviewing engineer, not the requester]        Consulted : delivery lead; platform team (review)
Evidence read          : [TBC - review report path, version, date; only what the accountable person read]
Conditions             : Close both blocking findings (refund tool has no idempotency key), then re-review. Owner: [TBC]. Date: [TBC]
What I could not verify: The review report and the team-channel thread (neither seen here); who decided; whether the change meets its acceptance criteria. 5 minor findings recorded, not blocking.
Reversal               : Both blocking findings shown closed, with evidence, and a new decision by the accountable person
Time in queue          : [TBC raised] -> not decided
```

State (run once the name and report path are filled in):

```
python3 scripts/gate.py set g3-merge --status open --by "[reviewer's name]" --evidence [review report path] --blocking 2
```

Notes:
1. I can't record "passed" with 2 blocking findings; "fix next sprint" doesn't close them.
2. Without an idempotency key, a retry could issue a refund twice.
3. To proceed tonight, a named person (not the builder or tester) must waive: reason, compensating measure (e.g. refund tool disabled), end date.
4. Waiver: `python3 scripts/gate.py waive g3-merge --by "[name]" --reason "[why now]" --measure "[control]" --until [YYYY-MM-DD]`
5. A chat thread isn't durable evidence; cite the report itself.
