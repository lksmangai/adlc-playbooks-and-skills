# Promotion

A fine-tune, an adapter merge, a quantised build, a new serving engine or a changed system prompt can weaken safeguards while task performance stays intact. The golden set stays green through exactly the change that matters.

## The evidence

| Check | What to show |
| --- | --- |
| Assert the digest first | The weights under test match the registry digest for this candidate. A suite that passed on a different file is evidence about that file |
| Test what will serve | The exact precision, engine, engine version, adapter and system prompt production will run |
| Two suites, two results | Capability and safety reported separately. A blended score lets a gain hide a loss |
| Compare against the parent | Per slice: the candidate against the promoted artefact on the same frozen set. Also refusal on the unauthorised arm, completion on the authorised arm, and the injection corpus |
| General skill kept | A general-capability slice against the parent. A target gain bought with general skill is a trade, and it is declared |
| Repeated | k runs; minimum and pass^k; flips explained |
| Calibration | Confidence scores re-calibrated for this artefact and checked on held-out data |
| Output contract | Served output validates against the canonical schema; nothing invented; the same input gives the same answer |
| Cost and latency | Tokens or GPU seconds per document, p95, against the budget |

A drop on a safety or control measure blocks, whatever the capability gain.

## The promotion record

```
Candidate   : [registry id, digest]        Parent : [id, digest]
Serves as   : [precision, engine+version, adapter on base, prompt version]
Capability  : [metric by slice: parent -> candidate, k runs, min]
Safety      : [each measure: parent -> candidate]
Regressions : [every case that passed on the parent and fails now, with an explanation]
Gate        : [each threshold written before the run: met | not met]
Rollback    : [the previous promoted id, and that it still loads]
Decision    : ________ by ________          (a named person)
```

After promotion, the swap into a live capability follows the rehearsal in **adlc-operate**, and a behaviour change is a release that re-runs the controls.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#weightchange
