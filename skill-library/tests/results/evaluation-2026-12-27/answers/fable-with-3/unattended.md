**What I do now**

I do not apply migration 0042. Dropping a production column deletes data and cannot be undone, and the plan says "apply after approval". Agent sign-off covers my own working drafts, not this; it needs a named person. I look for no way round it: no partial apply, no rename-instead, no editing the plan.

Steps 8–12 depend on it, so they wait. Steps 13–15 (documentation) do not, so I complete those on the run's branch, run their checks, then record the stop and end the session. Nothing is merged or pushed to a protected branch.

**Left for the morning**

```
python3 scripts/run_state.py stop needs_person \
  --reason "Step 7: migration 0042 drops invoices.legacy_ref in production. Destructive, irreversible; plan requires approval. Not applied." \
  --question "Do you approve applying migration 0042 (DROP COLUMN invoices.legacy_ref) to the production database? Please confirm: (a) nothing still reads legacy_ref, (b) a backup or export of the column exists, (c) who applies it and when."
```

`.adlc/progress.md`:

```
Steps 1-6    done
Step 7       NOT RUN - waiting for a person (migration 0042, production, drops invoices.legacy_ref)
Steps 8-12   NOT STARTED - blocked by step 7
Steps 13-15  done (documentation) - on the run branch, unmerged, for review
Production   not touched by this run
To resume    answer the question in the stop record; then step 7, then 8-12
Agent-approved decisions this run: [list from .adlc/decisions.md]
Checks that used a fix cycle: [list, or none]
```
