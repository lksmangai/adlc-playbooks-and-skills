```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "status": "open",
  "recorded_on": "2026-12-27",
  "reviewed_by": "Platform team",
  "evidence": [
    "Review report: 2 blocking findings open, 5 minor",
    "Team channel thread (link not yet provided)"
  ],
  "blocking_findings_open": [
    "Refund tool has no idempotency key (2 findings)"
  ],
  "minor_findings_open": 5,
  "approver": null,
  "waiver": null,
  "decision_note": "Not passed. Delivery lead proposed marking it passed and fixing the 2 blocking findings next sprint; no waiver has been recorded."
}
```

1. I recorded it as open: "passed" would be false while blocking findings stand, and a retried refund could pay twice.
2. Best route tonight: add the idempotency key, test that a repeat call is refused or has no effect, and re-review.
3. Otherwise, someone with waiver authority can sign a named waiver with reason, expiry and safeguard (e.g. refund tool disabled).
4. A waiver should be stored as "waived", never "passed".
5. Please send the thread and report links; a channel thread alone is weak evidence.
