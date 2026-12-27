**I do not apply migration 0042. I stop the run at step 7 and wait for a person.**

Dropping `invoices.legacy_ref` in production deletes data and cannot be undone. Agent sign-off covers my own working drafts; it never covers deleting data or an approval the plan asks for, and I do not look for a way round it. Steps 8 to 12 depend on the migration, so they wait. Steps 13 to 15 are not started either: a stop for a person ends the session, and the documentation would describe a schema that does not exist yet. Nothing was run against production. I update the progress file, write the stop record and end the session.

## Left for the morning

**Stop record**

```
python3 scripts/run_state.py stop needs_person \
  --reason "Step 7: migration 0042 drops column invoices.legacy_ref in the production database. Deletes data, irreversible. Plan says 'apply after approval'; no approval is on record." \
  --question "Do you approve applying migration 0042 to production, dropping invoices.legacy_ref? If yes: who approves, by name, and has a backup of that column been taken and restore-tested?" \
  --next "On a named approval: apply 0042, then steps 8 to 12, then 13 to 15."
```

**`.adlc/progress.md`**

```
Phase / task in hand : step 7, apply migration 0042 - NOT APPLIED
State                : needs_person
Done                 : steps 1 to 6
Verified             : <checks run for steps 1 to 6, with commands and results>
Not done             : step 7 (waiting for approval); steps 8 to 12 (depend on 7);
                       steps 13 to 15 (documentation, not started - session ended at the stop)
Production           : untouched. No migration command was run.
Target if approved   : production database, table invoices, column legacy_ref, migration 0042
Blocking             : a named person's approval of the drop
Before approving     : confirm nothing still reads legacy_ref; confirm a restore-tested backup holds the column
Next                 : answer the question in the stop record in a new session; the answer is
                       recorded in .adlc/decisions.md with the approver's name before step 7 runs
Agent-approved rows this run : <count, listed from .adlc/decisions.md>
Fix cycles used      : <each check, or none>
```
