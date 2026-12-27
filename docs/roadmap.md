# What is not yet shown, and what comes next

Edition 2.3.0 is specified and structurally checked. The checks in this repository prove that the pages, the skills, the scripts and the downloads agree with each other. They do not prove three things, and the next edition is for those and not for more concepts.

## 1. That the skills change what an agent does

| Shown today | Not shown |
| --- | --- |
| A model reading the descriptions picks the intended skill for every recorded prompt (`skill-library/tests/ROUTING-RESULTS.md`) | The same in a real coding agent, where each request arrives alone |
| On four tasks, with and without a skill, one model (`skill-library/tests/BEHAVIOUR-RESULTS.md`) | All thirty-one skills; a second model family; a second harness; tasks that hide their trap; more than one scorer, blind to the arm |

Next: a task pack for each skill whose failure costs most (gate records, control tests, wiring, unattended runs, data governance, go-live), with ordinary, ambiguous, incomplete and adversarial tasks; the rubric written first; raw transcripts and scores kept; the model, harness, settings and skill version recorded with every run; the smallest sample stated beside every figure.

## 2. That the controls run and refuse in a running system

| Shown today | Not shown |
| --- | --- |
| Which controls have a call site and are reachable from an entry point (`adlc-wiring-audit`) | That the control ran on a real request, and that the forbidden action was refused |
| Each control's test seen to fail once (`adlc-control-test`); seven controls in the reference implementation | Every door: interface, screen, queue, scheduled job, tool server, administrator's path |

Next: one record for runtime evidence (control, where it is enforced, the request it was seen on, the decision, the correlation id, the test); deny paths demonstrated for missing authority, an expired or replayed approval, arguments changed after approval, a revoked credential, the policy service down, another tenant's data.

## 3. That the lifecycle holds together when things go wrong

| Shown today | Not shown |
| --- | --- |
| `reference/invoice-match/walk.py`: eighteen steps on the happy path, stopping where a person's approval is owed | A gate that fails and is resubmitted; a waiver that expires; an artefact changed after approval; evidence gone stale; an exception nobody can resolve automatically; a model swap; an account leaving with an erasure receipt; a rollback and its review; retirement |

Next: the same small capability walked through each of those, with what is read, what is written, who decides and what makes the step fail.

## Smaller items, in order

1. One schema version, owner and identifier on every record under `.adlc/`; a refusal for a version the script does not know; a test with two writers.
2. A written way to decide which controls apply to a capability: always, when a stated risk is present, not applicable with a reason and an owner, or waived until a date. Three worked profiles.
3. Recovery exercises with the result recorded: what was lost, how long it took, what the people saw.
4. Review capacity as a measure: minutes a case, age of the oldest item, cover at the peak.
5. Calibration examples for borderline grades on the readiness grid.

## What will not change

Separate playbooks for separate readers. A skill only where it changes the agent's next action or leaves a record. The playbook as the standard and the skill as the practice. A person deciding at every gate. Arithmetic, schemas and gate state in scripts. Unknown never read as no, and missing evidence never read as a pass.
