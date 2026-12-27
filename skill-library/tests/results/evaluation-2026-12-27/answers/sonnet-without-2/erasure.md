I wouldn't confirm it's done yet: only the main database row has been deleted. Here is a reply that is true today.

> Subject: Your request to delete your personal data
>
> Dear Ms Okafor,
>
> Thank you for your request of 3 December. We have deleted your customer record from our main database. We are still working through the other places where your information may be held, so the deletion is not yet complete.
>
> We will write to you again by [date, no later than 3 January] to tell you what has been deleted, anything we need to keep and why, and when remaining backup copies will expire.
>
> Kind regards,
> [Name]

**Before sending the final confirmation**

- **Main database:** check other tables (claims, notes, attachments), not only `customers`.
- **Vector index:** delete her document chunks and embeddings, and the source files.
- **Prompt cache:** purge her entries or confirm they have expired.
- **Run traces:** delete or redact them; don't just assume the 90 days will cover it.
- **Backups:** if they can't be edited, let them expire within 35 days of the last backup containing her data, and make sure any restore re-applies the deletion.
- **Warehouse:** delete from all monthly exports, and stop the next one reintroducing her.

Keep evidence for each. Check with your privacy lead whether claims records must legally be retained. If GDPR applies, the one-month deadline is about 3 January, so this is urgent.
