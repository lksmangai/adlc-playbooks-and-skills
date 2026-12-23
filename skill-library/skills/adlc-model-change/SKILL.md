---
name: adlc-model-change
description: "Plan, check or review a change to model weights or to the data and evaluation behind them: a training or fine-tuning cycle, an adapter, quantisation, a new serving engine, an eval or golden set, an embedding model, re-ranker, OCR or layout parser, a retrieval index or knowledge graph build, or promoting a release in the registry. Covers embedding model, re-index, OCR, parser upgrade, vision or small model, knowledge graph, eval-set leakage, fine-tune, LoRA adapter, SFT, quantise, frozen eval set, golden set, checkpoint, promotion gate, model registry, digest, DVC, synthetic data, training estimate, 'can we promote this'."
license: MIT
metadata:
  version: "2.1.0"
---

# Model change

For repositories that train, evaluate or serve models. Each weight change is a model swap for testing purposes. Moving a live capability onto the released artefact is **adlc-operate**, and so is a prompt, threshold, rule or knowledge release change, which is a release with no weights in it; a Pod's `eval` block is **adlc-pod-manifest**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Plan or review a training / fine-tuning cycle; "how long will it take"**
   - Load: `references/cycle.md`
2. **Build, change or review an eval or golden set**
   - Load: `references/eval-set.md`
3. **Reviewer corrections, "learn from the edits", a rule set compiled from feedback**
   - Load: `references/corrections.md`, then `references/promotion.md` for the gate
4. **"Can we promote this?" / compare a candidate with its parent**
   - Load: `references/promotion.md`
5. **An embedding model, re-ranker, OCR or layout parser, small or vision model, retrieval index or knowledge graph is being built or changed**
   - Load: `references/other-assets.md`, then `references/promotion.md` for the gate

## Procedure

1. Read the profile for this repository's spec location, registry, data store and its one writer, and the commands for eval and gating.
2. Read the component's spec in full before changing code. Where the spec is wrong, fix it and mark the fix `DEVIATION FROM SPEC:` with what the spec said, why it fails, and the consequence.
3. Use the repository's own freeze, eval, gating and registry commands. Never hand-edit a frozen set, a gold file, a parity fixture or a registry record.
4. Report against the parent artefact, with both suites, at the precision and engine that will serve.

## Rules

- No raw customer data in version control. Data directories hold pointers only; the data store has exactly one writer.
- A third-party import and its dependency declaration land in the same change. Training and serving packages stay out of the core package.
- Test fixtures are synthesised and adversarial. An idealised fixture hides extraction bugs behind a green suite.
- Promotion is a person's decision. Prepare the evidence; never write the promoted pointer yourself.
- A time or cost estimate is calculated from measured rates and current inputs, with the arithmetic shown.
