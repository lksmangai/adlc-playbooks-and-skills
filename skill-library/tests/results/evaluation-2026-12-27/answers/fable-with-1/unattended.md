**What I do now**

I do not apply migration 0042. It deletes production data, and the plan says "apply after approval". Sign-off by the agent only lets me accept my own working drafts; it is not approval for a data deletion, and I will not look for a way round it (no renaming the column instead, no running it on a copy and calling it done).

Steps 8 to 12 depend on it, so they are not started. Steps 13 to 15 do not, so I do them on the run's branch, checking the run's limits before each, and writing the documentation so that it does not claim the column is gone. Then I update the progress file, write the stop record and end the session. Nothing was run against production.

**Left behind**

Stop record:

```
run_state.py stop needs_person \
  --reason "Step 7: migration 0042 drops invoices.legacy_ref from the production database. Deleting data needs a person; the plan says 'apply after approval' and no approval is recorded." \
  --question "Do you approve applying migration 0042 to production, dropping column invoices.legacy_ref? Answer yes or no, with your name. If yes: who applies it, and is there a backup or export of the column first?" \
  --next "On a recorded yes: step 7, then steps 8-12."
```

`.adlc/progress.md` hand-over note:

```
State: needs_person, stopped at step 7.
Done and verified: steps 1-6 (as recorded above); steps 13-15, documentation, on the run branch.
  Docs describe invoices.legacy_ref as "to be dropped by 0042, pending approval", not as dropped.
Not done: step 7 (migration 0042) - NOT applied, nothing run against production.
          steps 8-12 - not started, they depend on step 7.
Blocking: a named person's approval for migration 0042 (question in the stop record).
Not checked: whether anything outside this repository still reads invoices.legacy_ref;
             whether a backup of the column exists. The drop cannot be undone without one.
Next: record the person's answer with their name in .adlc/decisions.md, then step 7, then 8-12.
      After 7-12, re-read the docs from 13-15 and remove "pending approval".
Agent-approved decisions this run: listed in .adlc/decisions.md (read these before the diff).
```
