# Invoice field extraction: design

**Principle:** use the cheapest deterministic method that works for each input, and let nothing post to the ledger without passing coded checks.

## 1. Classify (code)
On arrival, code checks whether the file has a text layer and whether it matches one of the five known suppliers (tax ID, sender, layout fingerprint). This routes it to one of three paths.

## 2. Extract

| Path | Share | Method |
|---|---|---|
| Digital PDF, known layout | ~60% | Code only: read the text layer with one template per supplier. No OCR, no model. |
| Scan | ~30% | OCR, then code rules for fields (labels, patterns, table rows). The vision-language model handles only the fields the rules cannot find or that have low OCR confidence. |
| Phone photo | ~10% | Deskew and crop in code, then the vision-language model extracts to a fixed schema. OCR runs alongside as a cross-check on amounts and invoice number. |

A digital PDF that matches no template, or whose template fails, falls through to the scan path.

Every path returns the same schema: supplier, invoice number, date, PO, currency, line items, net, tax, gross. Each field carries its source method and its location on the page.

## 3. Validate (code, all paths)
- Line items sum to net, and net plus tax equals gross.
- Supplier exists in the master, and bank details match it.
- PO exists and is open, and the amount is within tolerance.
- Invoice number and supplier are not a duplicate.
- Dates and currency are plausible.

## 4. Post or review
- All checks pass: post, with an idempotency key of supplier plus invoice number.
- Any check fails, or the model and OCR disagree: send to a review queue showing the image with the fields highlighted. Nothing is posted on a guess.

## 5. Learn
- Reviewer corrections become test cases.
- Per-path accuracy and review rate are tracked.
- A template failure raises an alert that the supplier's layout has changed.
- High-volume scan suppliers get their own templates.
