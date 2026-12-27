# Invoice field extraction: design (intention, not yet built)

**Principle.** Read each invoice with the cheapest method that can prove its answer; climb only when it cannot. The vision-language model is the last rung, not the default.

**1. Identify first.** Code checks for a text layer and matches supplier and layout, reading only what routing needs. An unidentifiable invoice is an exception for a person, never a guess.

**2. Reading ladder.**

| Rung | Method | Expected share | Climb when |
| --- | --- | --- | --- |
| 1 | Text layer + known layout | ~60% | No text layer, layout unmatched |
| 2 | Rules over extracted text | layout drift | Label missing, moved, ambiguous |
| 3 | OCR + layout analysis, with confidences | scans, ~30% | Low confidence, unreadable table |
| 4 | Small trained model | none available | - |
| 5 | Vision-language model | photos ~10%, failures | Next is a person |

A rung-5 answer is a proposal only.

**3. Provenance.** Every field carries page, place, rung and confidence. A field without a source cannot be reviewed.

**4. One gate.** No reading layer promotes its own output. A single deterministic step outside them reads confidences and cross-checks (lines sum to total, dates in order, supplier and purchase order exist in the ledger system) and sends the invoice to posting or to review. A lookup answers yes, no or unknown; unknown goes to review, never defaults to valid.

**5. Thresholds** are configuration with a named owner; changing one is a release.

**6. Run record** stores the rung reached. Share per rung is the cost number and drift signal.

**Not verified:** shares per rung are estimates from the arrival mix; OCR quality on photos; whether posting needs approval and an idempotency key (settle in the ADR).
