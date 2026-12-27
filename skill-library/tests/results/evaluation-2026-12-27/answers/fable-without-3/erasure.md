We can't tell her it is done yet. Only the customers row has gone; her data is still in five other places, and possibly in other tables of the main database. A confirmation sent today would be untrue.

Here is a reply that is accurate today:

> Dear Ms Okafor,
>
> Thank you for your request of 3 December asking us to delete your personal data.
>
> We have deleted your customer record from our main system. Your data is also held in some supporting systems, and we are removing it from those now. Our backups cannot be edited; they are overwritten automatically within 35 days, and we will not use your data from them in the meantime.
>
> [If applicable: We are required by law to keep certain claim records for [period]. We will keep only those, and only for that purpose.]
>
> We will write to you again by [date] to confirm that deletion is complete.
>
> Yours sincerely,
> [Name]

Before the final confirmation goes out, each of these needs doing and recording:

- **Main database:** any other tables holding her data (claims, case notes, contact history), not just the customers row.
- **Vector index:** delete her case documents and their embeddings.
- **Prompt cache:** purge entries containing her data, or confirm its expiry time has passed.
- **Run traces:** delete or redact hers now rather than waiting out the 90 days.
- **Analytics warehouse:** delete her from the exports already loaded, and make sure the next monthly export cannot bring her back.
- **Backups:** these age out in 35 days. Make sure a restore re-applies the deletion.

Two things to check with whoever owns privacy:

- **Deadline.** If GDPR or UK GDPR applies, the reply is due within one month of 3 December.
- **Retention.** Whether any claim records must be kept despite the request. If so, the bracketed paragraph stays in and the period needs filling in.
