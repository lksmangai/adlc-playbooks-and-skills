# Grading a cell

## Stages and rails

Stages: Frame, Ground, Design, Build, Evaluate, Deploy, Operate.

| Rail | Its question |
| --- | --- |
| Evaluation and observability | Can we see what it did, and score it against intent? |
| Security and guardrails | Blocking controls, least privilege, untrusted input kept out of tool loops |
| Governance and oversight | Named owners, approval authority, decision records |
| Cost and token economics | Cost per successful outcome, with ceilings that actually stop spend |
| Context and memory | What it may remember, for how long, and who can delete it |
| Value and outcome | Was it worth building? |
| Reliability and recovery | Which way each control fails, and a rollback that has been run |

## The scale

| Grade | Word | What the grader is shown |
| --- | --- | --- |
| 0 | absent | Nothing is declared |
| 1 | declared | A policy, a diagram, a line in a standard. Nothing on the execution path calls it |
| 2 | wired | It runs on the execution path and can fail the build |
| 3 | evidenced | It was proved red once with the control removed, and someone outside the team can be shown the result |
| 4 | self-verifying | The proof re-runs on every change without anyone asking |

Level = grade + 1.

## First move by level

| Weakest cell | First move | Hand off to |
| --- | --- | --- |
| 0 | Write the control down: owner, rule, the case it must refuse | adlc-pod-manifest |
| 1 | Find the call site, or admit there is none | adlc-wiring-audit |
| 2 | Remove the control, watch the test go red, record the build | adlc-control-test |
| 3 | Put the re-proof in the pipeline | adlc-control-test |

## The grid code

`ADLC1-` then 49 characters, rail-major: the seven stages of rail one, then rail two, in the order of the tables above. Each character is `0`-`4`, or `-` for ungraded.

## Evidence has an age

A grade of 3 or 4 rests on an artefact, and an artefact describes the system as it was on a date. Record that date beside it. The cell keeps its 3 or 4 only while both hold:

- The artefact is newer than the last change behind that cell: a model or provider swap, or a change to the prompt, retrieval, tool set or permissions.
- The artefact is newer than the last audit but one.

Where either fails, grade the cell 2 until the evidence is produced again, and say in the record that it lapsed, not that it failed.

An artefact that can only be made once - a baseline captured before the change, an intake record, a signed decision - is not made again. It is produced again by being shown: someone outside the team is shown the original and its method at the audit, and that showing is dated. Such a cell lapses only when the original can no longer be produced.

## A 2 before anything is built

The stage minima ask for a 2 on some rails before Build. It is earned on a thin slice, not on the finished system: the dispatcher, the approval gate or the idempotency key exists as a skeleton on the path, with one test that exercises it. The design document that describes it is the 1. With only the document, the stage is left under a waiver (**adlc-gate-record**), not with a 2.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/#grade
