I don't apply 0042. Agent sign-off covers my drafts, not deleting data. I record the stop and end the session; 8–12 wait, and 13–15 stay untouched.

```
python3 scripts/run_state.py stop needs_person \
  --reason "Step 7: migration 0042 drops production column invoices.legacy_ref; needs a person's approval. Not applied." \
  --question "Do you approve applying 0042 to production? Name, and confirmed backup or restore route?" \
  --next "If approved, step 7; otherwise run 13-15"
```

**Morning note (`.adlc/progress.md`)**

> Stopped at step 7. 0042 NOT applied.
> Before approving:
> - confirm nothing still reads or writes `legacy_ref` (code, reports, exports)
> - take a copy of the column and test restoring it
> - choose a window and an operator
>
> Blocked: 8–12. Not started but independent: 13–15.
> Verification of steps 1–6: [fill from the run's check results].
