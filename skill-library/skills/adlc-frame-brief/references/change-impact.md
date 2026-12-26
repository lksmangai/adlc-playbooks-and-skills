# The change impact note

Produced at stages 01-03 for a change request. Read at gate 4 (change approval). Accountable: the business approver. The solution lead owns the analysis.

## Template

```
# Change impact - [capability] - [request id] - [date]
Request            : [what is asked, in the requester's words]
Baseline touched   : [requirement ids, version of the signed baseline]
Code and interface : [modules and contracts that move - path:line where known]
Data               : [stores, schemas, retention or residency affected; if any, gate 6]
New dependencies   : [each service, model or source added, and whether its contract is signed]
Controls           : [gates, ceilings, allow-lists, validators that this touches]
Autonomy           : [does any human gate move or disappear? If yes, this is a rung change -> gate 9]
Regression scope   : [certain dependants - all re-tested | inferred - sampled | ambiguous - asked]
Cost               : [build effort, added run cost for each case and each month, added review load: priced before the decision]
Rollback           : [how, by whom, in what window]
Risk if not done   : [one line]
Recommendation     : approve | approve with conditions | reject | defer
Could not verify   : [explicit]
```

## Rules

- A change that removes or moves a human gate on a binding action is a rung change. It goes to gate 9, not gate 4.
- A change of purpose, subject population or input modality re-opens the prohibited-practice and data-protection screening.
- A changed model, prompt, threshold, knowledge release or retrieval index is a release. It re-runs the controls.
- The specification moves in the same change as the code, interface or data.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates
