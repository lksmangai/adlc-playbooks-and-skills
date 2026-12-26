# Retention, and an erasure request carried to a receipt

## Retention is a period and something that removes

| Store | A usual period | What removes it |
| --- | --- | --- |
| Run records and evidence | The regulated period for the record class. A legal hold overrides it | Nothing, until the period ends |
| Audit trail and approval records | The same | Never edited |
| Trace and replay corpus | Short: 90 days or less, stated in each record | An automated sweep, with proof that it ran |
| Caches | Hours to days | Expiry, and a purge by namespace |
| Knowledge releases and the index | Versioned; retired on the source's terms | Rebuilt from source |
| Backups | Their own schedule | Expiry inside the stated period, or key destruction |

The periods are placeholders for the organisation's own. They belong in a policy with an owner (**adlc-controlled-document**), and the register points at it.

## The erasure request is the exam

"Delete everything about this person" is done when every store returns a receipt, not when the first store says done.

1. Check for a legal hold before anything is removed. Record who checked.
2. Run `data_register.py receipt <request-id>`. It prints one row for every store that holds personal data, and refuses if the register has gaps. A store where erasure has never been tried does not stop it: the receipt is how that first trial is recorded.
3. Work down the rows. Each store does what the register says it does:
   - the source system deletes;
   - run records, the audit trail and approval records keep the row and destroy the key that unlocks the personal content;
   - traces are swept, or replaced with a synthetic twin;
   - cache namespaces are purged;
   - the index is rebuilt if it held the person's data. By design it should hold reference facts only;
   - backups are covered by key destruction, or expire inside the stated period. Know which applies to each.
4. Search for the person in every store afterwards. The person who searches is not the person who removed: a store that reports its own deletion has confirmed nothing. Write the query used and what it found.
5. Each row gets two names and a date: who removed, who searched. The request is closed when every row is dated and every search found nothing. A search that finds something re-opens that row.
6. Keep the receipt and the queries where the register's `erasure_evidence` points, and put the date in `erasure_tested`. The receipt records that the data went; it must not itself hold the data.

Rehearse one request a year, end to end. A store that cannot return a receipt is the finding.

## Copies made for testing and migration

- A copy of production data used for a dry run is production data: the same class, the same access, the same period.
- Prefer a masked or synthetic copy. Where a real one is needed, it has an owner, an end date and a deletion that is recorded.
- Evaluation cases built from real inputs follow the source's rules. A case that must outlive its source is rewritten as a synthetic twin.
- Recordings and transcripts from discovery have a stated period and separate consent.

## Findings to raise

- A sweep that is scheduled and has no record of having run.
- An audit trail that stores personal content in the clear, so that it can be neither kept nor erased.
- A test environment that holds an old production copy nobody owns.
- A deletion that is confirmed by the store that ran it and checked nowhere else.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#dataops
