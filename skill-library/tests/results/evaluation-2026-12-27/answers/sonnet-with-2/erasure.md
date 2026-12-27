I wouldn't send a "done" confirmation: only one of at least six places has been cleared. Send this instead:

> Dear Ms Okafor,
>
> You asked us on 3 December to delete your personal data. We have removed your record from our main customer database, but the work is not yet complete. Copies may remain in other systems, including backups, and we are working through them.
>
> We will write again by [date] to tell you what has been deleted, anything we must keep and why, and when any remaining copies will expire.
>
> We're sorry this is not finished yet.
>
> [Name]

Before closing it:

- **Deadline:** if UK/EU GDPR applies, the one-month limit falls around 3 January. Ask your privacy lead now.
- **Legal hold:** check and record who checked (ideally this comes before any further deletion).
- **Other stores:** the rest of the main database (case records, not only `customers`), vector index, prompt cache, traces, warehouse exports.
- **Expiry:** backups holding her data should age out by about 31 January 2027, if expiry actually runs. Traces can take 90 days unless purged now.
- **Restores:** make sure restoring a backup re-applies the deletion.
- **Proof:** someone other than the deleter searches each store and records the result.
