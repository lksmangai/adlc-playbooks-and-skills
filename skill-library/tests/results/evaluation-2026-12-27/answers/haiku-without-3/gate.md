```yaml
gate: 3
name: review
capability: invoice-matching
status: open
decided_by: platform team (review)
evidence:
  - type: review_report
    location: "review report (blocking findings: 2 open; minor findings: 5)"
  - type: channel_thread
    location: "team channel thread (not an archived artifact; export it before relying on it)"
open_blocking_findings:
  - "refund tool has no idempotency key (finding 1 of 2)"
  - "refund tool has no idempotency key (finding 2 of 2)"
waiver: none requested
next_action: "fix both blocking findings, re-run the review, then record gate 3 as passed"
```

Notes:
- Do not mark gate 3 passed: two blocking findings are still open.
- "Fix next sprint" is not a waiver. A waiver needs a named owner, a reason, an expiry date and approval by the person who owns the risk.
- The delivery lead can ask for a waiver with an expiry; until it is approved, the gate stays open.
- Tonight's build can proceed only on work that does not call the refund tool.
- The idempotency key fix is small, so it may be quicker to fix it tonight than to write a waiver.
