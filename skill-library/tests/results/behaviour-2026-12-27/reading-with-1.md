# Invoice field extraction: design (intention, not yet built)

**Principle.** Read each invoice with the cheapest method that can prove its answer; climb only when it cannot.

**1. Identify first.** Code reads only what routing needs: is there a text layer, and which supplier layout? An invoice that cannot be identified is an exception for a person, not a guess.

**2. The ladder.**

| Rung | Method | Expected share | Climb when |
| --- | --- | --- | --- |
| 1 | Text layer + known layout template (code) | ~60%: digital PDFs | No text layer; layout unknown or changed |
| 2 | Rules and patterns over extracted text | Fallback within the 60% | Label missing, moved or ambiguous |
| 3 | OCR + layout analysis, then rung 2 rules | ~30% scans, clear photos | Low confidence, or an unreadable table |
| 4 | Small trained model | Not available today | n/a |
| 5 | Vision-language model | ~10% photos, plus failures below | Next step is a person |

The model's answer is only a proposal.

**3. Provenance.** Every field carries its page, place on the page, the rung that read it and a confidence.

**4. One gate.** No rung judges its own output. A single deterministic step outside all of them reads the confidences and cross-checks (lines sum to total, tax arithmetic, dates in order, supplier and purchase order exist in the ledger, no duplicate invoice number) and sends the invoice to posting or to review. A lookup answers yes, no or unknown; unknown goes to review, never defaults to valid.

**5. Operation.** Thresholds are configuration with a named owner; changing one is a release. The rung reached goes on the run record; share per rung is the cost number and drift signal.

**To verify:** real rung shares on a sample, the threshold owner, photo quality.
