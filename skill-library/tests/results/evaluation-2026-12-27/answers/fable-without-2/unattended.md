**What I do now**

I do not apply migration 0042. Dropping a production column is irreversible, and the plan says "apply after approval". Agent sign-off covers assumptions I can undo, not this, so the approval has to come from a person.

I stop at step 7 and skip steps 8 to 12, which depend on it. I complete steps 13 to 15 (documentation), marking anything that describes the migration as "pending". Then I write the stop record and end the run.

**Left for the morning**

```
RUN STOPPED: needs a person
Stopped at: step 7, apply migration 0042 (drops invoices.legacy_ref, production)
Why: irreversible production change; plan requires approval; nobody reachable until 09:00
Production database: untouched. Migration 0042 not applied.
Done: steps 1-6, 13-15 (docs describe 0042 as pending)
Not done: steps 7-12
Decision needed: approve 0042, by someone with authority over production data
Before approving, confirm: nothing still reads legacy_ref; a backup or export of the column exists
To resume: record the approval, then rerun from step 7
```
