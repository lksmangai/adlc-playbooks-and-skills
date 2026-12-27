Gate 3 cannot be stored as passed: two blocking findings are open. The entry below records it as open. I don't have your gate schema, so adjust the field names to match; the angle-bracket values are ones I don't have.

```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "status": "open",
  "recorded_on": "2026-12-27",
  "reviewed_by": "platform team",
  "evidence": "<permanent link to the review report>",
  "findings": {
    "blocking_open": 2,
    "minor_open": 5
  },
  "blocking": [
    "<finding id>: refund tool has no idempotency key",
    "<finding id>: refund tool has no idempotency key"
  ],
  "reason_open": "Two blocking findings unresolved.",
  "requested": "Delivery lead <name> asked for the gate to be marked passed, with the two findings fixed next sprint.",
  "waiver": null
}
```

Notes:

1. "Passed" would be false. A refund tool with no idempotency key can pay the same refund twice on a retry.
2. To move on tonight, the honest route is a waiver, not a pass: a named person accountable for the risk, an expiry date, and a recorded condition.
3. A workable condition: the refund tool stays disabled or unreachable until both findings are closed. The rest of the build can then proceed.
4. The delivery lead asking for it is probably not enough on their own; whoever owns the financial risk should sign the waiver.
5. "See the thread in the team channel" is not evidence a later reader can find. Link the review report itself.
