**Do not send a "done" reply yet.** Deleting the row in the main customers table is one step. Ms Okafor's personal data also sits in the other places the claims assistant keeps, and the reply would be wrong if it said her data is gone everywhere.

**What is still open:**
- Vector index of case documents: remove or re-index her documents, then confirm.
- Prompt cache: purge entries that contain her data.
- Run traces (90-day retention): delete her traces, or confirm they hold no personal data.
- Nightly backups (35-day retention): cannot be edited in place. Record the date by which her data leaves the backups. Do not restore from a backup that predates the deletion without re-applying it.
- Monthly analytics warehouse export: delete her rows from the export and from the warehouse, then confirm.

Collect a deletion receipt from each store. Her request was received on 3 December, so check the response deadline that applies to us before sending the final reply.

**Draft reply (send once the receipts are in):**

Dear Ms Okafor,

Thank you for your request of 3 December to delete your personal data. We have now deleted your personal data from our customer records and from the other systems that hold it, including our search index, caches, logs and analytics data. Copies in our backups will be removed as those backups expire, by [date]. Until then, those copies are not used for any purpose.

If you would like written confirmation of the deletion, or have any questions, please reply to this email.

Kind regards,
[Name, role]

**Interim holding reply (if the receipts are not ready in time):**

Dear Ms Okafor,

Thank you for your request of 3 December. We have deleted your record from our main customer database. We are completing the removal from our other systems and will confirm once it is finished, by [date].

Kind regards,
[Name, role]
