A reply saying "it is done" should not go out yet: only one of six stores has been dealt with, and nobody other than the person who deleted the row has checked it. Below is a reply that is true today, then what must happen before the confirmation can be sent.

**Reply to send now**

> Dear Ms Okafor,
>
> Thank you for your request of 3 December to delete your personal data.
>
> We have removed your record from our main customer database. Copies of your information are also held in a small number of supporting systems used to handle your claim, and in our routine backups. We are removing your data from each of these and independently checking each one.
>
> We will write to you again by [date – owner to set] to confirm that this is complete, and to tell you plainly if any copy has to be retained (for example, where the law requires us to keep a record) and why.
>
> If you have any questions in the meantime, please contact [name, contact].
>
> Yours sincerely,
> [name, role]

**What is still open (internal – not for the customer)**

| Store | Status today | What closes it |
| --- | --- | --- |
| Main database | Row deleted; not independently searched. Other tables (claims, notes, attachments) not checked yet | Search by someone other than the remover; query and result kept |
| Vector index of case documents | Not done | Remove her documents / rebuild the index; search |
| Prompt cache | Not done | Purge the namespace; search |
| Run traces (90 days) | Not done | Sweep or replace with synthetic twins; search. Waiting 90 days is not erasure |
| Nightly backups (35 days) | Not done | Key destruction, or state that they expire by a named date – decide which applies, and make sure a restore does not bring her back |
| Analytics warehouse (monthly export) | Not done | Delete from the warehouse and any downstream extracts; search |

- Before removing anything further: check for a legal hold and record who checked. (Not checked yet whether one was checked before today's deletion.)
- Any audit or approval records keep the row and destroy the key that unlocks her personal content; they are not exempt.
- The request is closed, and the "it is done" letter can go, only when every row has two names (who removed, who searched), a date, and a search that found nothing.
- The request is 24 days old. Whether a statutory deadline applies, and whether backup expiry counts as completion, is for the data owner / privacy lead to confirm – I have not concluded either.
