**Design intention, not verified in code.** The recommendation is a reserved act: the agent prepares it, the licensed adviser performs it. No approval screen or autonomy rung changes that.

**Tools the agent has**
- `request_documents`: sends fixed-template chasers to the customer. Reversible; idempotency key = case + document type.
- `read_documents`: extracts fields, each with its source.
- `search_products` / `compare_products`: read-only against the product panel.
- `run_readiness_checks`: documents complete, affordability inputs present, adviser's licence in date; each shown passed or failed.
- `build_adviser_pack`: comparison, draft rationale, evidence, what is missing.
- `record_act` / `set_diary`: logs who advised, under what authority, against which pack; sets follow-ups.

**Tools the agent must not have**
- No free-text email to the customer, and no adviser mailbox credential.
- A code rule on the outbound path blocks anything but the templates; a prompt line is not enough.
- A fitness function fails the build if such a tool or credential appears.

**Where a person is involved**
1. **Customer** – supplies documents and consent.
2. **Named accountable person** – confirms in writing which acts are reserved (the recommendation; possibly submitting the application). We record who and when.
3. **Licensed adviser** – reviews the pack, forms the recommendation and sends the email themselves, under their own credentials. The screen must say "you are giving this advice", not "approve".
4. **Adviser or case handler** – takes failed readiness checks and unreadable documents.

**Open:** whether the product comparison shown to the customer before advice itself counts as advice.
