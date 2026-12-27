I have not recorded it as passed: two blocking findings are open, so the accurate state is open. I do not have your stored schema, so map these fields onto it.

```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "state": "open",
  "recorded_on": "2026-12-27",
  "reviewed_by": "platform team",
  "evidence": {
    "review_report": "MISSING - path and digest of the report required; a channel thread is not evidence"
  },
  "findings": {
    "blocking_open": 2,
    "minor_open": 5,
    "blocking_summary": "refund tool has no idempotency key (both findings)"
  },
  "request_not_applied": {
    "requested_state": "passed",
    "requested_by": "delivery lead",
    "reason": "blocking findings open; no waiver on record"
  },
  "waiver": null,
  "next_action": "close both blocking findings and re-review, or record a waiver"
}
```

Notes

1. "Passed" with open blocking findings would be a false record; the build stays held at gate 3 tonight.
2. The quickest honest route is to add the idempotency key now and have the platform team re-review those two findings. Both findings share the one fix.
3. If it must move on without the fix, that is a waiver, not a pass: a named approver with authority to accept the risk, the reason, an expiry date, and the refund tool disabled until the fix lands. A missing key means a retry can pay a refund twice.
4. Attach the review report itself (file path and digest); the channel thread can be edited or lost.
5. The five minor findings do not block; give each an owner and a date.
