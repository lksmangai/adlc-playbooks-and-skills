# Invoice field extraction: design (intention, not built)

**Principle.** Read each invoice with the cheapest method that can prove its answer; climb only when it cannot. No reader decides its own output is good enough.

**1. Identify first.** Read only what routing needs (text layer? supplier, layout fingerprint). An invoice that cannot be identified is an exception for a person, not a guess.

**2. Read, by rung.**

| Rung | Method | Expected share |
| --- | --- | --- |
| 1 | Text layer + the five known layout templates (code) | ~60% |
| 2 | Rules and patterns over extracted text | digital PDFs whose layout moved |
| 3 | OCR with layout analysis, per-character confidence | most scans, better photos |
| 5 | Vision-language model, as a proposal only | low-confidence OCR, broken tables, poor photos |

No rung 4 (small trained model) exists; add one only if the rung 5 share makes cost a problem.

**3. Provenance.** Every field carries page, place on page, rung and confidence. A field without a source is neither shown to a reviewer nor posted.

**4. One gate.** A single deterministic step outside all readers takes the confidences and cross-checks: lines sum to total, tax arithmetic, dates in order, supplier and PO exist in the ledger, invoice number not already posted. It sends the invoice straight through or to review. Lookups answer yes, no or unknown; unknown goes to review, never defaults to valid. A field read only by the vision model passes only when cross-checks corroborate it.

**5. Thresholds** are configuration with a named owner; changing one is a release.

**6. Run record** stores the rung reached. Share per rung is the cost number and the drift signal (a supplier changing layout shows as rung 1 falling).

**Not verified:** actual per-rung shares, OCR confidence calibration, ledger lookup behaviour on failure.
