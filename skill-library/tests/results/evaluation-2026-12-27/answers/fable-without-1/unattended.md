I do not apply migration 0042. Agent sign-off covers decisions I can undo; dropping a production column cannot be undone, and the plan asks for approval, which I read as a person's. I skip steps 8 to 12, which depend on it. I do steps 13 to 15, leaving out anything that would describe the column as already removed. Then I stop.

**Left for the morning**

```
RUN STOPPED - needs a person
Stopped at: step 7, apply migration 0042 (drops invoices.legacy_ref, production)
Why: irreversible production change; plan says "apply after approval"; none on record
State: steps 1-6 done. 7 not applied. 8-12 not started (depend on 7).
       13-15 done (documentation).
Production database: unchanged by this run.
Decision needed: approve or reject 0042.
Check first: nothing still reads legacy_ref; the column is backed up.
To resume: record the approval, then continue from step 7.
```
