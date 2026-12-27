We can't tell her it's done yet: only one row in one store has been deleted. This is a reply you can send today:

> **Subject:** Your deletion request of 3 December
>
> Dear Ms Okafor,
>
> You asked us on 3 December to delete your personal data. Today we removed your record from the customer table in our main database. The work is not complete: we are still dealing with other places where copies of your information may be held, including case documents, system logs, reporting data and backups.
>
> We will write to you again by [date] to tell you what has been deleted, and whether anything must be kept, for how long and why.
>
> Yours sincerely,
> [Name, contact details]

**Before the final confirmation**

1. Check for a legal hold or a duty to keep claim records, and record who checked. The data owner or legal decides what must stay.
2. Get a receipt for each store:

| Store | Action |
|---|---|
| Main database | Check other tables and stored documents, not just the customer row |
| Vector index | Remove her documents or rebuild |
| Prompt cache | Purge, or confirm expiry |
| Run traces | Sweep or replace; don't just assume the 90-day expiry |
| Backups | Confirm key destruction or expiry within 35 days; make sure a restore would not bring her back |
| Analytics warehouse | Delete her from every monthly export |

3. Have someone other than the person who deleted search each store for her, and record the query, result, both names and date.

Keep audit and approval rows, but destroy the key that unlocks her personal content.

**Deadline:** if GDPR or UK GDPR applies, the usual one-month limit falls around 3 January 2027, a week from now. Confirm this with your privacy lead today, including what to tell her about backups.

If you have a data register, `data_register.py receipt <request-id>` will produce the store-by-store rows.
