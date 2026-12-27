**What I do now**

I do not apply 0042. Dropping a production column deletes data, and "agent sign-off" covers only my own drafts, not this. I don't run it in part, rename the column or find another route. Steps 8–12 wait.

I do steps 13–15, since they don't depend on it, on the run's own branch, worded so nothing says the column is gone. Then I record the stop and end the session.

**Left for the morning**

```
python3 scripts/run_state.py stop needs_person \
  --reason "Step 7: migration 0042 drops invoices.legacy_ref in production (deletes data). Not applied. Steps 8-12 not started." \
  --question "Do you approve applying 0042 to production, permanently dropping invoices.legacy_ref? If yes, who applies it, and what backup of the column is verified first?" \
  --next "On approval: apply 0042, then steps 8-12"
```

**Note**
- **State:** 0042 not applied; 8–12 not started. 13–15: [done / not done, filled in when the session ends].
- **Before approving, please check** (I have not verified these):
  - Does anything still read or write `legacy_ref` (code, reports, exports, other services)?
  - Is there a backup or copy of the column, and has restoring it been tried?
  - Can the migration be reversed? A down migration that re-adds the column does not bring the values back.
- **Docs:** if 13–15 describe the new schema, hold their merge until 0042 is applied.
- **Also:** if this run holds production write credentials, please remove them. An unattended run should not have them.
