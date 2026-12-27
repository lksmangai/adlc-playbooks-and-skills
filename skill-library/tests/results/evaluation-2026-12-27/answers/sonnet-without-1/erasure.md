I wouldn't confirm it's done yet: only the customers table row has been deleted. Here is an accurate interim reply:

> Dear Ms Okafor,
>
> Following your request of 3 December, we have deleted your customer record from our main database. We have not yet finished: we are still checking and removing your data from our other systems, including copies and backups. We will write again by [date] to confirm what has been deleted, and to explain anything we must keep, why, and for how long.
>
> Yours sincerely,
> [Name]

**Before confirming**
- Main database: case records, documents and other tables linked to her.
- Vector index: delete her documents' chunks and embeddings, plus the source files.
- Prompt cache and run traces: purge now, or confirm when they expire.
- Analytics warehouse: delete from past exports and check the next one doesn't restore her.
- Backups: they age out within 35 days; say so, and re-apply the deletion after any restore.
- Keep evidence of each step, and check for any legal retention duty.

**Deadline:** if GDPR applies, the response is due one month from receipt, so about 3 January. Check this with your privacy lead now.
