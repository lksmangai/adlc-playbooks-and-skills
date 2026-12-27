I wouldn't send a "done" confirmation yet: only one of six places has been dealt with. Here is a reply that is true today:

> Dear Ms Okafor,
>
> Thank you for your request of 3 December to delete your personal data. We have deleted your record from our main customer database. Your request is not yet complete: we are still working through the other places where your data may be held, including search indexes, system logs, reporting copies and backups.
>
> We will write to you again by [date] to tell you what has been deleted, anything we must keep and why, and when any remaining backup copies will expire.
>
> Kind regards,
> [name]

**Before you close it**
- **Deadline:** if GDPR or similar applies, the response is normally due within one month, so about 3 January. Ask your data protection lead today.
- **Legal hold:** record who checked for one (ideally this should have come before deleting).
- **Main database:** other tables (cases, documents), not just the customers row.
- **Vector index:** remove her documents and chunks, or rebuild.
- **Prompt cache:** purge, or confirm expiry.
- **Run traces:** delete or replace with synthetic copies; don't just wait out 90 days.
- **Warehouse:** delete from every export, and stop the next one reintroducing her.
- **Backups:** confirm they expire within 35 days of her last inclusion, and that a restore would reapply the deletion.

Then have someone other than the deleter search each store and record what they found.
