**What I do now**

I don't apply 0042. Dropping a production column is irreversible without a restore, and agent sign-off isn't a person's approval for that. I hold steps 8–12, complete 13–15 (marking anything that assumes the column is gone as pending), and stop.

**Left for the morning**

> **Stopped at step 7: needs your approval (09:00)**
> **Not done:** migration 0042 (drop `invoices.legacy_ref`, production). Nothing in production changed by this step. Steps 8–12 not started.
> **Done:** steps 13–15; anything depending on 0042 is marked pending.
> **Decide:** approve, reject or change 0042.
> **Before approving, check:**
> - No code, report, export or integration still reads or writes the column.
> - A backup of its values exists and restoring it has been tested.
> - Rollback plan and time to run are agreed.
>
> **If approved:** resume at step 7.
