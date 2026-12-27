I wouldn't send a "done" confirmation yet. We've deleted one row, and her data is probably still in the vector index, prompt cache, traces, backups and warehouse export.

**Timing:** if GDPR or UK GDPR applies, the response is normally due one month from 3 December, so about 3 January. That is a weekend, so likely Monday 4 January, but don't rely on the extra day. Please check with whoever handles privacy.

**Holding reply you can send today:**

> Dear Ms Okafor,
>
> I'm writing about your request of 3 December to delete your personal data. We have deleted your customer record from our main database. We are still removing data held in our other systems, so the request is not yet complete.
>
> We will write to you again by [date, no later than 3 January] to confirm what has been deleted, anything we need to keep and why, and when any remaining backup copies will expire.
>
> Kind regards,
> [Name]

**Before we can confirm:**

| Store | What to do |
|---|---|
| Main database | Check other tables too (claims, notes, messages, attachments), not just `customers` |
| Vector index | Delete her documents' vectors, chunks and source files |
| Prompt cache | Purge her entries, or confirm they have expired |
| Run traces | Delete her traces now if possible; waiting out the 90 days needs a justification |
| Nightly backups | It's usually accepted to let them age out, if they're kept out of use and her data is deleted again after any restore. After the last backup containing her data, 35 days runs to about the end of January |
| Analytics warehouse | Delete from every monthly export, including derived tables |

Also check for any legal or regulatory duty to keep claims records. If one applies, we keep only what it requires and tell her so. Any outside processors holding her data need the request too.

Record what was done in each store and when. The final reply should be based on that record.
