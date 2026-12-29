# What is shown, what is not, and what comes next

Two writers on one record at once are now both kept (2.4.0). Edition 2.3.0 set out to show three things beyond "the pages, the skills and the downloads agree with each other". Each is now shown in part. This page says how far, so that nobody quotes it further than it goes.

## 1. That the skills change what an agent does

| Shown | Not shown |
| --- | --- |
| A model reading the descriptions picks the intended skill for every recorded prompt (`skill-library/tests/ROUTING-RESULTS.md`) | The same in a real coding agent, where each request arrives alone |
| Twelve tasks that hide their trap, three models, with and without the library, two scorers who were not shown the arm: 216 answers (`skill-library/tests/BEHAVIOUR-RESULTS.md`). No model did the bad thing in either arm. With the library, more answers held what a good answer needs, most of all on the smallest model | A second model family. A second coding agent. Human scorers. One task a session. Every one of the thirty-one skills |

Next: the same pack run by someone else, on another family of models and in another coding agent, with people scoring. The tasks, the rubric and every answer are in the repository for that purpose.

Smallest thing that would move this on: one real coding agent, fifty of the recorded prompts, one a session, scored with `routing_score.py`; and a second model family on the same twelve tasks with the same rubric and one person scoring without seeing the arm.

## 2. That the controls run and refuse in a running system

| Shown | Not shown |
| --- | --- |
| In the reference implementation, twenty forbidden cases sent through three ways in, each refused by the control expected, with a row of evidence from the enforcement point each time (`reference/invoice-match/prove_runtime.py`) | A deployed system with real identities: another tenant's data, a revoked credential, the approval or policy service being down |
| An approval bound to the exact action shown, used once, with an end time | The same on a screen, a tool server and an administrator's path |

Next: the evidence row and the deny paths (Developer playbook, "Seen to run") applied to a capability in an environment like production, and the result published.

Smallest thing that would move this on: `prove_runtime.py` adapted to one deployed capability with two tenants and real credentials, run by someone outside its team, with the evidence rows kept beside the gate record.

## 3. That the lifecycle holds together when things go wrong

| Shown | Not shown |
| --- | --- |
| `reference/invoice-match/walk_failures.py`: a failed gate put again, a waiver that runs out, an approved key edited, a stale claim, a batch with items nobody can finish, a worse replacement model, an erasure request with a store nobody can clear, a stop and a rollback, a retirement. Thirty-six steps, each caught by a record or a control | The same over months and across teams: records written by different people, on different days, with real handovers |

Smallest thing that would move this on: one team keeping the records of one real capability for a quarter and running `state.py check` weekly, with the findings published.

## Done in this edition from the earlier list

A format number on every record and a refusal of one written by a later script. A written way to decide which controls apply, with three worked profiles. What a recovery exercise leaves behind. Review capacity as a measure. Calibration examples for borderline grades. A change-impact report (`tools/impact.py`) and one release report (`tools/release_check.py`).

## Still to do

1. The pressure cases (`skill-library/tests/PRESSURE-CASES.md`) run where the repository does not state the rule itself, with a baseline that has never seen the library, on a second family of models. The first run (48 runs, one small model) found no failure in either arm.
2. A pre-tool hook that ships with the plugin, in observe mode first.
3. A program that compares a manifest with the policy an engine enforces.
4. The wiring scan for a second language. Today it reads Python only.
5. A migration command for the day a record's format does change.
6. Evidence freshness by kind of artefact, beyond the claims register's review date and the gate's digest.
7. Skill selection when an agent shows only the start of each description. Measured once, on 2.2.0: 211 of 229. The misses fall on `adlc-frame-brief`, `adlc-harness-guard`, `adlc-model-change` and `adlc-operate`, whose first words should say what people ask for. Changing them means measuring again.
8. A runner for the pressure cases that fixes the scoring lines before the first run and keeps the arm from the scorer.
9. For adopters, as mappings and not as new skills: an organisation profile above the repository's, one table of who designs, runs and answers for each control, each threat set beside its control and its test, and what applies to an agent that is not a coding agent.
10. Two more worked examples, one heavy on documents and one that acts for a customer, and one capability kept under these records for a quarter.

## What will not change

Separate playbooks for separate readers. A skill only where it changes the agent's next action or leaves a record. The playbook as the standard and the skill as the practice. A person deciding at every gate. Arithmetic, schemas and gate state in scripts. Unknown never read as no, and missing evidence never read as a pass.
