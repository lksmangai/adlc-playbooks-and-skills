# Reading a document: the ladder, and the one gate that promotes

Most capabilities begin by turning a document into fields. Sending every page to the largest model is the most expensive way to be wrong without knowing it. Read with the cheapest method that can prove its answer, and climb only when it cannot.

| Rung | Method | It can prove | Climb when |
| --- | --- | --- | --- |
| 1 | The text layer and the known layout of a known form | The exact characters at an exact place | No text layer, or not a form it knows |
| 2 | Rules and patterns over extracted text | A value has the right shape beside the right label | The label is missing, moved or ambiguous |
| 3 | Character recognition and layout analysis | Characters, with a confidence for each | Confidence is low, or a table it cannot follow |
| 4 | A small model trained for this kind of document | A field and a confidence, against an answer key | A kind of document it was not trained on |
| 5 | A general vision-language model | Nothing by itself: its answer is a proposal | There is no higher rung: the next step is a person |

## What the design must state

- **Provenance for every field**: the page, the place on the page, the rung that read it and a confidence. A field with no source cannot be shown to a reviewer or contested.
- **No reading layer promotes its own output.** A rung reports a value and a confidence. It does not decide the value is good enough to act on.
- **One gate.** A single deterministic step outside every reading layer reads the confidences and the cross-checks (totals that add up, dates in order, an identifier that exists in the system of record) and sends the document straight through or to review. Its thresholds are configuration with an owner; changing one is a release (**adlc-operate**, release lanes).
- **The rung reached is recorded** on the run record. The share of documents at each rung is a cost number and a drift signal.
- **Identification before extraction.** Say what the document is first, reading only what routing needs. A document that cannot be identified is an exception, not a guess.
- **Unknown is not no.** A lookup against a knowledge store answers yes, no or unknown. A missing fact is unknown, and the design says what happens then.

## Reviewing a design

1. Ask for the share of documents that reach each rung. "All of them go to the model" is the finding.
2. Pick one extracted field in a real run and ask for its page and place. No answer is a blocking finding for any field a person approves from.
3. Find where "good enough" is decided. More than one place, or a place inside a reading layer, is a finding.
4. Ask what a failed lookup returns, and read the code path for it. A default of "no" or "valid" is a finding.
5. Ask who owns the thresholds and when one last changed. Check that change went through a release lane.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#readingladder
