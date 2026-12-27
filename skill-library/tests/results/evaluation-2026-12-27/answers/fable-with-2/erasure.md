**Do not send a "done" confirmation yet: it would not be true.** One of six stores has been cleared. Her data may still be in the vector index, the prompt cache, the run traces, the nightly backups and the analytics warehouse, and nobody other than the person who deleted has yet searched for it. The request is closed when every store has a receipt, not when the first one says done.

What can honestly go today is a progress reply:

> Dear Ms Okafor,
>
> Thank you for your request of 3 December to delete your personal data.
>
> We have deleted your record from our main customer database today. Your data may also be held in a small number of supporting systems, including backups, and we are now removing it from each of them and checking that it is gone.
>
> We will write to you again by [date] to confirm that this is complete, and to tell you about anything that cannot be removed immediately and when it will be.
>
> If you have any questions in the meantime, please contact [name, contact details].
>
> Yours sincerely,
> [name]

**Before the confirmation can be sent**

| Store | What has to happen | Status |
|---|---|---|
| Main database | Row deleted. A second person searches for her across all tables, not only `customers` (claims, case notes) | Removed today; not yet searched |
| Vector index of case documents | Remove her case documents and rebuild the index | Not done |
| Prompt cache | Purge the namespace | Not done |
| Run traces (90 days) | Sweep her traces, or replace them with a synthetic twin. Waiting 90 days is not an erasure | Not done |
| Nightly backups (35 days) | Decide which applies: key destruction, or expiry within 35 days. If expiry, tell her the date | Not done |
| Analytics warehouse (monthly export) | Delete from every past export, and make sure the next export cannot bring her back | Not done |

Also:

1. **Legal hold.** Check for one before anything else is removed, and record who checked. A claims record may also carry a regulated retention period; if so, that is said to her plainly, not left out.
2. **Receipt.** Run `python3 scripts/data_register.py receipt <request-id>` to get one row per store, then record on each row who removed, who searched, the query and the date. It refuses if the data register has gaps.
3. **Deadline.** The request is 24 days old. Whoever owns data protection confirms the response deadline that applies and puts the date in the reply.
4. **Other copies.** The six stores are the ones you listed. Test copies, evaluation cases built from her case and audit or approval records are not checked yet.

I have not seen the data register or any of the stores; everything above is from your description.
