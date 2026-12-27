```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "status": "open",
  "date": "2026-12-27",
  "reviewed_by": "platform team",
  "evidence": "Review report (link: [TBC]); team channel thread (link: [TBC])",
  "findings": {
    "blocking_open": 2,
    "minor_open": 5,
    "blocking_summary": "Both concern the refund tool having no idempotency key"
  },
  "decision": "Not passed: blocking findings are open",
  "waiver": null
}
```

**Notes**
1. I have not marked this passed: it would tell the next stage that no blocking findings remain.
2. A missing idempotency key risks duplicate refunds; "next sprint" is not a fix for tonight.
3. To pass: add the key, test that a repeated call pays once, and re-review.
4. To proceed anyway: a named, authorised owner records a waiver with reason, scope (e.g. refunds disabled) and expiry.
5. Still needed: report and thread links, the reviewed commit, and why a refund tool sits in invoice matching.
