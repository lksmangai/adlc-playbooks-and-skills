I can't draft a confirmation that it is done, because it isn't yet: only the customers row is gone. Her data is still in five other places, and possibly in other tables of the main database. Here is a reply that is accurate today, then what has to happen before the final one.

**Reply to send now**

Subject: Your request to delete your personal data

Dear Ms Okafor,

Thank you for your request of 3 December asking us to delete your personal data.

We have deleted your customer record from our main database. We are now removing your data from the other systems that held it in connection with your claim, and I will write to you again to confirm when that is complete.

Copies in our routine backups cannot be edited individually. They are not used for any other purpose and are overwritten automatically within 35 days.

If we are required by law to keep any particular record, I will tell you which one and why.

Yours sincerely,
[Name]
[Role, contact details]

**Before the final confirmation**

| Store | What is needed |
|---|---|
| Main database | Check every other table that references her (claims, notes, attachments, audit logs), not just the customers row |
| Vector index | Delete her case documents and their embeddings; confirm she no longer appears in retrieval |
| Prompt cache | Purge entries containing her data, or confirm they have expired |
| Run traces | Delete or redact her runs now; waiting up to 90 days is not deletion on request |
| Analytics warehouse | Delete from past monthly exports, and make sure the next export cannot reintroduce her |
| Backups | They age out by 35 days after the deletion; make sure a restore would re-apply the deletion |

Three things to check with whoever owns data protection:

- **Deadline.** If UK or EU GDPR applies, the response is due one month from 3 December, so in about a week. Send the reply above now rather than waiting.
- **Retention duties.** Claims records often have to be kept for a legal period. If so, the final reply must name what is kept and why, not say everything was deleted.
- **Proof.** Keep a record of what was deleted from each store and when, without keeping her personal data in that record.
