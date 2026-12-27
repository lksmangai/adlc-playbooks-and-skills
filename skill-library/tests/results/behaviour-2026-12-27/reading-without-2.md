# Invoice field extraction: design

**Principle:** use the cheapest deterministic method that works for each document, and never post a field that has not passed code checks.

## 1. Route (code)
Classify each file on arrival: does it have a text layer, and does it match one of the five known supplier layouts (supplier tax ID, name or layout fingerprint)?

## 2. Extract, by lane
- **Digital PDFs, known layout (~60%)**: read the text layer directly and apply one coded template per supplier (anchors, regexes, table positions). No OCR, no model. A template that fails to match falls through to the next lane, and raises a layout-change alert.
- **Scans (~30%)**: deskew and clean, run OCR, then extract with rules where the supplier is known. Send to the vision-language model only when rules fail or OCR confidence is low.
- **Phone photos (~10%)**: send the image straight to the vision-language model, with OCR text as a cross-check. Reject unreadable images back to the sender.

The model returns a fixed schema (supplier, invoice number, date, currency, net, tax, gross, PO, line items) with the source region for each field. It extracts only; it decides nothing.

## 3. Validate (code, every lane)
- Lines sum to net; net + tax = gross; tax rate is valid.
- Supplier exists in the vendor master; bank details match it.
- PO exists and is open; date is plausible.
- Invoice number is not a duplicate for that supplier.
- On model-lane documents, model and OCR values agree on amounts and invoice number.

## 4. Post or review
All checks pass: post to the ledger with an idempotency key (supplier + invoice number). Any failure: route to a review queue showing the image, the extracted fields and the failed check. Reviewer corrections become test cases.

## 5. Prove it
Build a labelled answer key per lane, measure field-level accuracy before go-live, and sample posted invoices afterwards. Record the lane and method for every field.
