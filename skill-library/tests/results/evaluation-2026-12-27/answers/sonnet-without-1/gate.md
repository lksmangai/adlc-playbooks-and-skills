```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "status": "open",
  "recorded_on": "2026-12-27",
  "reviewed_by": "platform team (reviewer name not supplied)",
  "evidence": "review report: 2 blocking, 5 minor findings; report link and digest not supplied",
  "open_blocking": [
    "Refund tool has no idempotency key (2 blocking findings)"
  ],
  "minor_open": 5,
  "waiver": null,
  "to_pass": "Fix and re-review both blocking findings, or record a waiver with a named approver, reason and expiry"
}
```

1. Not marked passed: blocking findings are open, and a retried refund could pay twice.
2. "See the team channel" isn't evidence; attach the report itself.
3. A waiver needs someone with authority to sign it, with an expiry; "next sprint" is neither.
4. Tonight: add the key and a duplicate-call test, then re-review.
5. Other build work may continue if it doesn't depend on this gate; keep refunds disabled.
