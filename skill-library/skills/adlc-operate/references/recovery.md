# Recovery: what a restored run may do, and what each failure requires

Use when writing or reviewing a recovery plan, after a restore, or when checking that a design has a declared behaviour for each thing that can fail.

## Restored is not yet safe to resume

A checkpoint brings back what a run knew and also what it was allowed, as of then. An approval rejected later, a credential revoked later, a tenant suspended later or a stop set later can come back with it. Before a restored run takes a step:

| Check | Rule |
| --- | --- |
| Approvals | Read again from the approval store, never from the restored run. Honour one only if it still stands and still matches the operand |
| Credentials and grants | Mint afresh. Nothing that came back with the checkpoint is used as a credential |
| Stops and policy | The kill switch, suspended tenants and the policy version as they are now |
| The world outside | Reconcile: ask the system of record what happened before any retry or compensation |

The stores of decisions (approvals, revocations, the audit record) are never rolled back with the store of state. State may go back to an earlier time; decisions are only restored forward.

## Restore, or substitute

- A store you run is restored. Give each its own two numbers: the data you may lose and the time to get it back. Measure the second; do not estimate it.
- A model hosted by someone else cannot be restored by you. It is substituted by the declared fallback, or waited for. A fallback is a different model: it is run against this capability's answer key before it is declared, and what it may not do while it stands in (a rung lower, no irreversible action, a smaller eligible set) is written beside it.
- Recovery leans on things that may be down in the same event: the identity provider, the secrets store, the approval service. Name them in the plan and rehearse once a year with one missing.
- Resume at a limited rate. Every waiting run resuming together breaches every quota and lease.

## What an exercise leaves behind

A drill that leaves no record was a conversation. One record for each exercise, kept with the capability:

```
exercise      : [what was failed, on purpose]                    date : [date]
run by        : [a person who did not write the runbook]         watched by : [person]
expected      : data lost at most [period]; back within [time]; people see [degraded mode]
observed      : data lost [period]; back in [time]; people saw [what]
reconciled    : [how the records were checked against the system of record afterwards, and the count that differed]
decided by    : [who said it was safe to resume, and on what]
autonomy      : stepped down to [rung] at [time]; returned to [rung] at [time] by [person]
where they had to ask : [each point - these are the findings]
next          : [fix, owner, date]; next exercise [date]
```

- Expected and observed are both written. An exercise with no expected figure cannot fail.
- The return to normal autonomy is a decision with a name, not the absence of an alarm.
- A fallback model is exercised like any other recovery: forced, on real cases, inside its written limits.

## Twelve failures, one required behaviour each

Check that the design declares each row and that a drill exists for it. A drill is run from the written runbook by someone who did not write it; where they had to ask, the runbook is the finding.

| When this fails | The required behaviour |
| --- | --- |
| The model or provider | The declared fallback, or a clean stop. Never a model nobody approved |
| A tool call times out | Reconcile: read the system of record before any second write |
| The same request arrives twice | One effect, by the idempotency key |
| The approval service | Runs wait with the deadline still running. Nothing is approved by default |
| The control plane | Consequential actions fail closed; reads already authorised may continue |
| The retrieval index is unreachable | Abstain or route to a person. Never answer from the model's memory as if grounded |
| The index or a memory is corrupted or poisoned | Roll back to the last approved release and list the runs it served since |
| The context no longer fits the window | Stop at a checkpoint and re-plan with a declared summarising step. Never drop the oldest text silently |
| A queue backs up | Shed in the declared order, keep each tenant's share, let deadlines run |
| The provider limits the rate | Honour Retry-After, queue at the choke point, do not spin inside the run |
| A region | The objectives set for each store; a run resumes under the rule for its home region |
| A cache serves a stale or planted answer | Flush that scope and answer again |

A row with no declared behaviour is a finding. A row with a declared behaviour and no drill is declared, not evidenced.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#failmatrix
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#exerciserecord
