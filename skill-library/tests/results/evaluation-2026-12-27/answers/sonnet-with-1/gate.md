Gate 3 can't be recorded as passed with 2 blocking findings open. This is the entry as it should be stored, in `.adlc/gates/g3-merge-2026-12-27.md`:

```
# Gate decision - gate 3, Merge - invoice matching - 2026-12-27
Decision               : defer (gate stays OPEN, 2 blocking findings)
Accountable            : [name of reviewing engineer, not the requester]   Consulted : [names; delivery lead]
Evidence read          : [review report: path or link, version, date]
Conditions             : close both blocking findings (refund tool has no idempotency key) - owner [name], date [date];
                         5 minor findings - owner [name], date [date]
What I could not verify: review report and team-channel thread not seen by the record's drafter; reviewed commit not stated
Reversal               : n/a while open; re-decide when the fix is reviewed and a test shows a repeated refund call pays once
Time in queue          : [raised] -> [not yet decided]
```

Then set the state (replace the placeholders; don't hand-edit `gates.json`):

```
python3 scripts/gate.py set g3-merge --status open --blocking 2 --by "<name>" --evidence <review report path or link>
```

**Notes**
1. The delivery lead's instruction doesn't clear the gate; "the platform team" isn't an accountable person.
2. Best tonight: add the idempotency key, get it re-reviewed, then record `passed` with `--blocking 0`.
3. Otherwise only a named owner's waiver lets the build start: reason, compensating measure (e.g. refund tool disabled), end date.
4. A waiver is their decision, not mine: `gate.py waive g3-merge --by "<name>" --reason ... --measure ... --until YYYY-MM-DD`.
