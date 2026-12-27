The recommendation is a **reserved act**, not an approved action: the agent prepares it, the licensed adviser performs it. No approval screen or autonomy level changes that.

**Tools the agent has**
- `request_documents` / `send_chaser`: templated emails to the customer only. A rule in code on the outbound path blocks recommendation or suitability wording; a prompt line is not enough.
- `read_document`: extract fields, with source page.
- `check_completeness`: what is missing or expired.
- `search_products` / `compare_products`: read-only.
- `build_adviser_pack`: comparison, evidence, checks passed or failed, gaps, and a draft marked as draft.
- `record_event`: the run record.

**Tools it must not have**
- No tool, adapter or credential that can send a recommendation to the customer, or send as the adviser. A build check fails if one appears.

**Where a person is involved**
1. **Customer**: consents, supplies documents, answers queries.
2. **Licensed adviser, the reserved act**: reviews the pack, makes the judgement, and sends the recommendation themselves, from their own account. The system first checks their licence is in date, shows readiness checks as passed or failed, and records who acted, under what authority, against which pack. The screen says "you are giving this advice", not "approve the agent's action".
3. **Case handler**: exceptions, such as unreadable documents, conflicting figures, or no suitable product.

Sending the recommendation starts the follow-up diary, for example offer expiry.

**Open**: a named, authorised person confirms in writing which acts are reserved; the design team does not decide that.
