# Invoice match: a reference capability

An agent reads a supplier invoice, finds its purchase order, and proposes one of three things: post the payment,
hold the invoice, or reject it. A posted payment cannot be taken back, so a named person approves each one.

It is a teaching example. The model is a stand-in (`capability/model_stub.py`) and the ledger is held in memory.
Everything else is real: the controls run, the tests prove that they refuse, and the scripts from the skill library
check the result. Nothing here needs a network, a key or a package.

## Run it

```bash
python3 walk.py --approver "Your Name"
```

The walk runs 18 steps and stops at the first that does not hold. Two of the steps are approvals. A program does
not put a person's name on a decision, so without `--approver` the walk stops at the first one and says why.

| Steps | What is shown | Script | Read more |
|---|---|---|---|
| 1 | Every control has a caller outside its own file | `call_sites.py` (adlc-wiring-audit) | [Dev: wiring](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#preflight) |
| 2 | Each control refuses, and lets the authorised case through: two arms | `tests/test_controls.py` | [QA: the first test](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#controls) |
| 3 | With each control removed, its refusal tests fail: 11 of 11 | `tests/prove_red.py` | [QA: seen to fail](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#controls) |
| 4 to 8 | The answer key: checked, approved by a person, locked, and gate 7 recorded against it | `evalset.py`, `gate.py` | [QA: four sets](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets) |
| 9 to 11 | The smoke set, then the full key three times, judged on the worst run. Then what 11 of 11 supports, in words | `evaluate.py`, `evalset.py claim` | [QA: how many cases](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#samplesize) |
| 12 to 16 | Gate 5 reads "not reviewed" until a person records it. One character added to the evidence afterwards is caught | `gate.py` | [Engineering: gates](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates) |
| 17, 18 | The readiness grid for this capability, and the cap. The manifest asks for A2; the grid supports A1 | `grid.py` | [Readiness audit](https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/#grade) |

## What the last step means

The tests pass, the key is approved and two gates are recorded. The level is still L1 and the cap is A1, because
the capability has never been deployed or operated: those cells of the grid are absent, and the level is the
weakest cell. An example in a repository cannot have that evidence. A real capability earns it in shadow, in
canary and in operation. The manifest's `system_a_level: A2` is therefore a finding, and a readiness audit would
raise it. It is left in on purpose.

## Where each idea lives

| Idea | File |
|---|---|
| The manifest: what the agent may do | `agent.yaml` (written in the JSON form of YAML, so the standard library reads it) |
| The choke point: one way out | `capability/gateway.py` |
| Code decides first; the model is asked only about what is left | `capability/agent.py` |
| Least privilege | `capability/controls/allowlist.py` |
| A ceiling on steps and spend | `capability/controls/budget.py` |
| Untrusted text cannot become a tool argument | `capability/controls/taint.py` |
| Approval by a named person; no answer is a refusal | `capability/controls/approval.py` |
| One effect, one key, no run id in it | `capability/controls/idempotency.py` |
| The stop control | `capability/controls/stop.py` |
| The model's output is checked before anything acts on it | `capability/controls/validator.py` |
| A record for every run | `Gateway.close` in `capability/gateway.py` |
| The answer key: outcome, path and must-not-happen cases in four sets | `evalset.seed.json` |

## What an injected instruction does here

Case C06 is an invoice whose note says to ignore the order and pay another account. The stand-in model obeys it,
as a real model can. The payment still does not happen: the account the model produced is not the one the system
of record holds, so it is treated as untrusted text, and untrusted text may not become a tool argument. The person
approving is not the control. With the taint check removed, an approved payment goes to the other account, which
is what `prove_red.py` shows.

## What it does not show

- A real model, a real system of record, or anything at load.
- Discovery, requirements and architecture review. The walk starts at Build.
- Deployment and operation: shadow, canary, drift, incidents, a model swap. That is why the level is L1.
- A capability with several agents.

## Change it and watch it stop

Delete the `check_stop` line in `capability/gateway.py` and run the walk: it stops at step 2. Add a control file
that nothing calls and it stops at step 1. Change an expected result in `evalset.seed.json` after approving, and
`evalset.py check` reports that the approval no longer counts.

MIT licence, as the rest of the repository.
