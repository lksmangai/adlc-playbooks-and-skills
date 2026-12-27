# Invoice field extraction: design

**Principle:** use the cheapest method that is reliable for each invoice, and let code, not a model, decide whether a result may be posted.

## Routing (code)

Classify each file on arrival: does it have a text layer, and does the supplier match one of the five known layouts (tax ID, sender address or layout fingerprint)?

| Stream | Share | Method |
|---|---|---|
| Digital PDF, known layout | ~60% | Read the PDF text layer and apply a per-supplier template in code. No OCR, no model. |
| Scan | ~30% | Deskew and clean, then OCR. Apply the supplier template if recognised; otherwise send OCR text plus page image to the vision-language model. |
| Phone photo | ~10% | Vision-language model on the image, with OCR as a cross-check on amounts and invoice number. |

A digital PDF that fails its template (layout changed, new supplier) falls through to the scan path.

## One output contract

Every path returns the same schema: supplier ID, invoice number, dates, currency, PO reference, line items, net, tax, gross. Each field carries its source method and page location. Model output must be schema-constrained JSON; a missing field is null, never guessed.

## Validation before posting (code)

- Lines sum to net; net + tax = gross.
- Supplier exists in the vendor master; PO exists and is open.
- Invoice number is not a duplicate for that supplier.
- Dates and currency are plausible.
- On model paths, amounts and invoice number agree with the OCR read.

## Outcomes

- All checks pass: post, using supplier + invoice number as the idempotency key.
- Any check fails or a required field is null: review queue, showing the image with extracted fields highlighted. Nothing posts on partial data.

## Evidence

- Build a labelled answer key per stream and measure field-level accuracy separately for each.
- Sample posted invoices for review; feed corrections back as test cases.
- Alert on template failure rate per supplier to catch layout changes.
