We cannot tell Ms Okafor it is done yet. One row in one table has been deleted; her data is still likely to be in five other places, and nobody has checked. A reply we can send truthfully today:

---

Dear Ms Okafor,

Thank you for your request of 3 December to delete your personal data.

We have deleted your customer record from our main customer database. Copies of your data may also be held in other systems that supported your claim, including our document search, short-term technical logs, backups and reporting data. We are removing your data from each of these and checking each one afterwards.

We will write to you again by [date - owner to confirm] to confirm that this is complete. If any copy cannot be removed immediately, for example a backup that expires on a fixed schedule, we will tell you which and when it will be gone.

If you have any questions in the meantime, please contact [name, contact].

Yours sincerely,
[name]

---

**Before the "it is done" letter can go, each of these needs a date, the name of who removed, and the name of a different person who searched and found nothing:**

| Store | What is owed | State today |
| --- | --- | --- |
| Main database | Delete - every table that holds her data, not only `customers` (claims, notes, documents). Then a search by someone other than whoever deleted | One row deleted; other tables and the search not checked yet |
| Vector index of case documents | Remove her documents and rebuild, then search | Not done |
| Prompt cache | Purge the namespace, or show it has expired | Not done |
| Run traces (90 days) | Sweep her runs or replace them with synthetic twins. Waiting 90 days is not an answer to a request | Not done |
| Nightly backups (35 days) | Destroy the key, or state the date the last backup holding her data expires. Decide what stops a restore bringing her back | Not done |
| Analytics warehouse (monthly export) | Delete from the warehouse, and from anything built from the export; make sure the next export does not need it | Not done |

Also not checked yet: whether a legal hold or a duty to keep claim records applies to any of this (check before anything more is removed, and record who checked); the reply deadline that applies to a request received on 3 December (ask the data protection lead); whether an audit trail holds her personal content.
