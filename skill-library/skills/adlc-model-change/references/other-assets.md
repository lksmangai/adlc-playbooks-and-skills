# The models and indexes that are not the language model

A capability's behaviour is set by more than one model. An embedding model, a re-ranker, an OCR or layout parser, a small classifier, a vision model, a retrieval index and a knowledge graph each change answers when they change, and most have no eval of their own. Each is treated as a model change: versioned, evaluated on its own set, promoted through the same gate.

## Inventory first

One row per asset. An asset that is not on this list is changed by whoever touches it.

| Asset | Version or digest | Built from (data, with its version) | Its own eval set | Who may change it | What must be rebuilt when it changes |
| --- | --- | --- | --- | --- | --- |

## What each one owes

| Asset | The change that hides | Evaluate on | Before promotion |
| --- | --- | --- | --- |
| Embedding model | A new model, or a new version under the same name. Old and new vectors are not comparable | Retrieval: recall and rank of known-relevant passages for a fixed set of queries | The whole index is rebuilt with the new model. Never query one model's vectors with another's |
| Retrieval index | New chunking, a new source, a partial rebuild, stale entries not removed | The same retrieval set, plus freshness: a deleted source no longer returns | The index carries the embedding model's digest and the corpus version; a mismatch fails at start-up |
| Re-ranker or classifier | A threshold moved with the model, or without it | A labelled set with the confusion table by class, not one accuracy figure | The threshold is recorded with the model version it was set for |
| OCR or layout parser | A library upgrade that changes reading order, tables or a character class | Field-level accuracy on a fixed set of real documents, by document type | Every downstream extractor's eval is re-run: its input just changed |
| Small or vision model | A quantised or distilled copy that differs on the rare class | The slices the large model was accepted on, especially the smallest | Compared with its parent, not with zero (`references/promotion.md`) |
| A model used as a judge | A new judge model or an edited rubric. Every score it gives moves, and nothing in the capability changed | Agreement with people on a fixed, human-graded set (**adlc-eval-set**, graders) | Agreement is re-measured and recorded. Results before and after are not compared without a measurement-break notice |
| Knowledge graph | A changed schema, merged entities, an edge type dropped | Known question-to-path pairs; entity counts by type against the last build | Consumers are listed and each is re-run |

## Rules

- **One eval per asset, and one for the whole.** A retrieval eval that passes and an end-to-end eval that falls means the join is wrong, not either part. Run both.
- **The eval set does not leak into the build.** A document used to tune chunking, a query used to pick a threshold, or a passage in the fine-tuning data cannot also be an eval case. Check by identifier, not by eye, and record the check (`references/eval-set.md`).
- **Rebuild is all or nothing.** A half-rebuilt index answers from two versions at once and nobody can say which. Build beside the old one, switch, keep the old one loadable.
- **Drift here looks like the language model getting worse.** When quality moves and no prompt or weight changed, check these assets' versions first.
- **Rollback is named per asset**: the previous version, that it still loads, and what else must be rolled back with it. An embedding model rolls back with its index or not at all.
- Releasing any of these to a live capability is a gated release with its own shadow run: **adlc-operate**.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#otherassets
