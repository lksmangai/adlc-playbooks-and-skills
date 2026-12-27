```json
{
  "gate": 3,
  "name": "review",
  "capability": "invoice-matching",
  "state": "open",
  "decided_on": "<date>",
  "recorded_by": "<name>",
  "reviewed_by": "platform team",
  "evidence": [
    { "item": "review report", "ref": "<link or path to the report - not yet supplied>", "digest": "<sha256>" }
  ],
  "findings": { "blocking_open": 2, "minor_open": 5 },
  "blocking": [
    "refund tool has no idempotency key (finding 1)",
    "refund tool has no idempotency key (finding 2)"
  ],
  "reason": "Two blocking findings are open. The gate passes when both are closed and re-reviewed.",
  "waiver": null
}
```

Notes

1. I have recorded the gate as open, not passed: a gate with two blocking findings open has not passed, and the build should not move on tonight on this record.
2. A channel thread is not evidence. Attach the review report itself, by link or path with a digest, and fill in the date and recorder.
3. If the delivery lead wants to proceed anyway, that is a waiver, not a pass: it needs a named approver with authority over the risk, a reason and an expiry date.
4. I would not waive these two. A refund tool without an idempotency key can pay twice on a retry; fix or disable the refund tool first.
5. Whatever the state, check that tonight's build step actually reads this record and stops on "open".
