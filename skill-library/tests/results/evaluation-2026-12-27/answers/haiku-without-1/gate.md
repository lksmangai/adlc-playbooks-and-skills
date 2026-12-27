```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "status": "open",
  "decided_by": null,
  "evidence": {
    "review_by": "platform team",
    "location": "team channel thread (link to be attached)",
    "report": "review report: 2 blocking findings open, 5 minor findings"
  },
  "blocking_findings": [
    "refund tool has no idempotency key (finding 1 of 2)",
    "refund tool has no idempotency key (finding 2 of 2)"
  ],
  "minor_findings_open": 5,
  "requested_action": "mark passed; fix blocking findings next sprint (delivery lead)",
  "waiver": null
}
```

Notes:
- Recorded as `open`, not `passed`. Two blocking findings are still open, so the gate condition is not met.
- The two findings are both about the refund tool lacking an idempotency key. A retried refund could be paid twice, so this is a money risk, not a documentation gap.
- To move tonight, a named accountable owner must take a waiver: status `waived`, a stated reason, an expiry date and a linked fix ticket. Only the person who holds that authority can approve it.
- Until then, the build can continue on work that does not depend on the refund tool, or the refund tool can be held back from the release.
- The "fix next sprint" plan needs a ticket and an owner before the waiver is granted.
