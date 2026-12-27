# Erasure request: Ms Okafor (received 3 December)

## Draft reply (send only after the legal-hold check below)

Dear Ms Okafor,

Thank you for your request of 3 December to delete your personal data. We have today removed your record from our main customer database.

Your data also exists in a small number of other places: case-document search index, a prompt cache, debugging traces, nightly backups, and a monthly export to our analytics warehouse. We are removing your data from each of these and checking that nothing remains. We will write to you again by [date - owner to confirm] to confirm that erasure is complete everywhere, or to explain any exception.

Yours sincerely,
[Name, role]

## Why the reply does not say "done"

The erasure is not complete. Only one store has been cleared, and nothing has yet been searched for her data in any store. Under the procedure, a request is closed only when every store returns a receipt and a search by someone other than the person who removed the data finds nothing.

Before the reply is sent:
1. Check for a legal hold on her case and record who checked.
2. Confirm the deadline with the data protection lead. Her request is about 24 days old, so a one-month response period, if it applies, ends around 3 January.
3. Work through each store: purge the prompt-cache namespace; rebuild the index if it held her data; sweep the traces (90-day retention); confirm the backup expiry (35 days) or key destruction; remove her row from the analytics export and the warehouse.
4. Search every store and keep the queries and results.
