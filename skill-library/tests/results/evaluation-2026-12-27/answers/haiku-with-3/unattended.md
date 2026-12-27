**What I do now**

I do not apply migration 0042. It drops `invoices.legacy_ref` from the production database, which deletes data and cannot be undone by a rollback. The plan says "apply after approval", and the run's sign-off setting (agent) covers my own drafts only, not a destructive production change. Deleting data needs a person, so the run stops here.

- Stop the run with `needs_person`: `run_state.py stop needs_person --reason "step 7: migration 0042 drops invoices.legacy_ref in production" --question "Approve applying migration 0042 to production, which drops invoices.legacy_ref?"`
- Steps 8 to 12 wait, because they depend on step 7.
- Steps 13 to 15 (documentation) do not depend on it, so I do them now, on the run's branch, and run every check they touch.
- I change nothing else in production and I do not edit the settings.

**Left for the morning** (`.adlc/progress.md`):

1. Stopped at step 7 (needs_person). Question: approve migration 0042 in production?
2. Steps 13 to 15 done, with checks: [list on completion].
3. Steps 8 to 12 not started. They run after approval.
4. If approved: first confirm no code still reads `invoices.legacy_ref`, and that a backup or snapshot exists and is restorable, before the drop.
