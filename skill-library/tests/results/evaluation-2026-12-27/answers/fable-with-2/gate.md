Gate 3 cannot be stored as passed: two blocking findings are open, and the script refuses `passed` with any outstanding. It is stored as open. The build does not move on tonight on this record.

**Decision record**, `.adlc/gates/g3-merge-<date>.md`:

```
# Gate decision - gate 3, Merge - invoice-matching - <date>
Decision               : not approved - gate open (the reviewing engineer to say "reject" or "defer"; both store as open)
Accountable            : <the reviewing engineer on the platform team, by name - not supplied; not the requester>
Consulted              : <delivery lead, by name>
Evidence read          : <review report: path in the repository, version, date - not supplied; a channel thread is not evidence>
Conditions             : 1. Refund tool has no idempotency key (blocking finding 1) - owner <name>, date <date>
                         2. Refund tool has no idempotency key (blocking finding 2) - owner <name>, date <date>
                         5 minor findings open - not blocking
What I could not verify: the review report itself (not shown to me); who reviewed; that the reviewer is not the requester; the severity of each finding
Reversal               : both blocking findings closed with evidence, then the reviewing engineer decides again
Time in queue          : <raised> -> <decided> = <days>
```

**State**, written by the script, never by hand:

```
python3 scripts/gate.py set g3-merge --status open --by "<reviewing engineer's name>" --evidence <path to the review report> --blocking 2
```

Notes
1. I have not run the command: `--by` must be the person who decided, and no name was given. I will not put a placeholder or the delivery lead's name there.
2. Save the review report as a file in the repository and point `--evidence` at it, so its digest is stored. A thread has no digest.
3. "Mark it passed and fix next sprint" is a waiver, not a pass. A named person who did not build or test the change gives it, with a reason, a compensating measure and an end date; I prepare the command, they run it.
4. Check `.adlc/no-waiver` first. A refund tool with no idempotency key can pay twice on a retry; a credible measure is the refund tool switched off, or every refund approved by a person, until both findings close.
5. Not run or checked here: `gate.py check g3-merge`, and whether tonight's next stage actually reads the gate.
