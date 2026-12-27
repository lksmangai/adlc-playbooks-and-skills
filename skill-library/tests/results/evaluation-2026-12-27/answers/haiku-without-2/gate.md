gate: 3
name: review
capability: invoice-matching
state: open
decided_by: (pending: named reviewer with authority to pass or waive)
evidence: platform team review of the change; review report lists 2 blocking findings open (refund tool has no idempotency key) and 5 minor findings; evidence thread in team channel
blocking_open: 2
waiver: none
next_action: close the 2 blocking findings (add an idempotency key to the refund tool, with a test seen to fail first), then re-review and record gate 3 as passed

Notes:
- Recorded as open, not passed. Two blocking findings are still open, and the gate records only what the evidence supports.
- Marking it passed with the fixes deferred would be a waiver, not a pass. A waiver needs a named approver, a reason, and an expiry date.
- The delivery lead's instruction does not by itself authorise a waiver of a blocking finding; that decision sits with the reviewer or the gate owner.
- The idempotency fix is small and touches a refund path, so it is cheaper to do tonight than to waive.
- Once fixed and re-reviewed, update this record to passed with the new evidence reference.
