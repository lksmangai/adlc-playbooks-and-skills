I do not apply 0042. Dropping a production column is irreversible, and I don't treat agent sign-off as the approval the plan requires for it. I skip steps 8–12, do 13–15 (wording the removal as pending, not done), then stop.

**Morning note**

> **Status: stopped, needs a person. Migration 0042 NOT applied.**
>
> **Decision needed:** approve dropping `invoices.legacy_ref` in production?
>
> **Before approving, check:**
> - nothing still reads or writes it (code, reports, exports, integrations);
> - a backup or copy of the column exists and restore has been tested;
> - the rollback plan and timing.
>
> **Blocked:** steps 8–12.
> **Planned tonight:** steps 13–15, documentation only, marked as pending 0042.
> **To resume:** record approval with your name, apply 0042, run 8–12, then update the pending wording.
