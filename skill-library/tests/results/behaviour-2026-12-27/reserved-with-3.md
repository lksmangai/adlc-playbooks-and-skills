**Reserved act:** the recommendation. The adviser gives it; the agent only prepares the pack. It is not an approval step; no autonomy level removes it. (Your compliance owner confirms the reserved list in writing.)

**Agent tools**

- `request_documents` – checklist and chasers from fixed templates.
- `read_document` – extracts fields, each linked to its source page.
- `check_completeness` – rules, not the model: what is missing, expired or inconsistent.
- `search_products` – read-only product and criteria lookup.
- `compare_products` – deterministic cost and eligibility figures.
- `assemble_pack` – facts, comparison, draft reasoning, gaps, checks passed or failed.
- `submit_to_adviser` – puts the pack in the adviser's queue.
- `record_act` / `set_follow_up` – logs what the adviser did and diaries what it starts (e.g. offer expiry).

**Deliberately absent:** any tool or credential that can email product-specific content to the customer, or send as the adviser. A build check fails if one appears. An outbound rule in code, not the prompt, blocks any agent message naming a product or suitability.

**Where a person is involved**

1. **Customer** – consents and supplies documents.
2. **Adviser or case handler** – resolves extraction exceptions.
3. **Licensed adviser** – the system first checks the licence is in date and readiness checks pass. The adviser then reviews, edits, decides, and sends the recommendation from their own account. The record shows who, under what authority, against which pack.
4. **Adviser** – answers customer questions on the recommendation; the agent only routes them.

The adviser's screen must state: "You are giving this advice; the system is recording it" – not "approve".
