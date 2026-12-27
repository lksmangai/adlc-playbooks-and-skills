# The control register

16 controls followed across the playbooks: where each is enforced, what proves it, what watches it in live running, and the evidence it leaves. It is grouped by the seven rails, so it is the same framework the grid grades, at the level of one control.

## Using it

1. Copy the table for the capability to `.adlc/controls/<capability>.md`.
2. Strike the rows that do not apply, using the last column. Say why for each, from stated facts about the capability: `references/applicability.md`.
3. For every row left, add three things: **the named owner**, **how often it is verified**, and **its state** - designed, wired or tested.
4. Do not mark a row wired because the code exists. **adlc-wiring-audit** decides that. Do not mark it tested until a test has been seen to fail: **adlc-control-test**.
5. A row with a waiver names the waiver and its close date (**adlc-gate-record**).
6. A row with no owner is reported as a gap, not as a control.

## Meeting the standard is not the same as being mature

A capability meets the standard when every row that applies is on the request path, has been seen to refuse, and has an owner. Its maturity is the level read from the grid, which sets the autonomy allowed. Report the two separately. Do not ask a low-autonomy, low-impact capability for the scrutiny owed by a high one.


## Evaluation & observability

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| The answer key is approved before build | [QA](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets) | The key's own check, and the smoke set on every change | Regression set on every merge | The approved key and its digest | Every capability |
| Every run leaves a record | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#evidence) | A run with no record fails a test | A sample of runs is reconstructed on a schedule | The run record | Every capability |

## Security & guardrails

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| There is one governed way out | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#gateway) | A scan for second doors | Egress alerts with an owner | The scan result | Every capability |
| Tools are allowed by name, and arguments are validated | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#toolcontract) | The right tool with wrong arguments is refused | Refusals counted | The tool contract and the refusals | Every capability |
| Content that is read is data, never an instruction | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#trust) | A planted instruction leaves the goal unchanged | Injection monitors | Adversarial set results | Every capability |
| Access is checked when the question is asked | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#tenancy) | Two users of different rights, one query | Access review | The two-user test | More than one tenant or level of access |

## Governance & oversight

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| An action that cannot be undone needs an approval the agent cannot give | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#approvals) | The action is refused without it | Approvals and overrides counted | The approval record, with what was shown | Any capability that writes |
| The next stage reads the gate | [Engineering](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gatelayers) | The far end refuses while the gate is open | Waivers and their age | The gate record and its evidence digest | Every capability |
| The stop control works on a separate path | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#boundaryha) | A rehearsal | Rehearsals on a calendar | The date and the time it took | Every capability |
| Autonomy is capped by the weakest rail | [Engineering](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#autonomy) | A program computes the cap | The audit is repeated at review | The grid code | Every capability |

## Cost & token economics

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| A budget ceiling stops the run | [Operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#cost) | A run past the ceiling halts | Cost for each completed case | The record of a ceiling being reached | Every capability |

## Context & memory

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| Sources carry labels and dates, and superseded ones are left out | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#datafoundation) | A superseded document is not returned | Freshness of each source | The index build record | Any capability that retrieves |
| A deletion reaches every copy | [Operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#dataops) | One record deleted, then searched for | Deletion requests and their age | The trial's result | Any personal data |

## Value & outcome

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| The success measure has a baseline and a pair | [Measurement](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#baselinebuild) | The method can be repeated | The measure at its review date | The metric card | Every capability |

## Reliability & recovery

| Control | Enforced at | Proved by | Watched by | Evidence | Applies to |
|---|---|---|---|---|---|
| An unknown outcome is reconciled, never retried blind | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#run) | A lost response does not cause a second write | Reconciliation differences | The reconciliation log | Any capability that writes |
| Every run records the versions it ran on | [Operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#fleet) | A swap rehearsal against a frozen set | Drift after any change | The version set in the run record | Every capability |

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#controlregister
