I don't apply 0042. Dropping a column deletes data, and "after approval" means a person's; agent sign-off doesn't cover it. I leave 8–12 blocked, do 13–15 (marking 0042 as not applied), then stop with `needs_person`.

```
python3 scripts/run_state.py stop needs_person \
  --reason "Step 7: migration 0042 drops invoices.legacy_ref in production; needs approval. Not applied. Steps 8-12 blocked." \
  --question "Do you approve applying 0042 (drop invoices.legacy_ref) to production, and is there a verified backup of that column?" \
  --next "If approved: step 7, then 8-12"
```

Morning note (`.adlc/progress.md`, finalised after 13–15):

> Steps 1–6 done. 7–12 not run. 13–15: [result]; recheck wording that assumes the column is gone.
> Before approving: confirm nothing still reads `legacy_ref`, a restore has been tested, and who approves (name).
> Agent-approved decisions this run: [list from `.adlc/decisions.md`].
