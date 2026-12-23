# The eval set is the answer key

| Rule | Why |
| --- | --- |
| Record provenance per case | Source, date, who labelled, who verified. A case with no provenance cannot defend a score |
| Hold out a temporal slice | Cases newer than anything in training. A gate the model trained on measures memory |
| Keep the adversarial slice separate | Its score is reported on its own, never blended |
| Freeze it, with a version | The frozen set is pinned like the model. A change is a new version and a re-baseline |
| Additions are free; edits are reviewed | An edited expected value is a changed answer key. It goes to the set's owner |
| Never harvest from passes | A set grown from what the model got right cannot fail it |
| No unreviewed machine-authored cases | A generated case is a draft until a domain expert verifies it |
| Mandatory regression intake | Every escaped defect becomes a permanent case. Track time from incident to case |
| Track near-duplicates and re-labels | Leakage and label churn both move the score without the model moving |
| Independent owner | The lead domain expert, not the team that builds the model (gate 7) |

## Reading a score

- One eval run is a sample of one. Run it k times; report the minimum, pass^k, score variance and the case flip rate.
- Check the set's power before trusting a difference: how many cases, and how big a movement is distinguishable from noise.
- Score by slice: document type, carrier or template, modality, and by group where the output affects a person.
- When a model does the scoring, the judge is a dependency: pinned, and its agreement with human labels measured. Never tune the judge to agree.

## Gold files

Check golds for omissions and for values not printed in the source before using them. A model scored wrong against an incomplete gold is a defect in the gold - prove which, do not assume.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#modelgov
