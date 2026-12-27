# Skill catalogue

Version 2.3.0. Thirty-one skills, grouped by when you reach for them. Each is a folder under `skill-library/skills/` holding a short `SKILL.md`, reference files loaded only when needed, and in 15 cases helper scripts (18 in all) that use the Python standard library only.

You do not need the names. Ask in plain words, or start with `/adlc`, and the router picks. The team guide in [`skill-library/README.md`](../skill-library/README.md) lists what to say for each.

## Start

| Skill | What it does | Helper script | Playbook |
| --- | --- | --- | --- |
| [`adlc`](../skill-library/skills/adlc/SKILL.md) | Router | - | All |
| [`adlc-codebase-onboard`](../skill-library/skills/adlc-codebase-onboard/SKILL.md) | Map an existing repository | - | Dev, Modernise |
| [`adlc-modernise`](../skill-library/skills/adlc-modernise/SKILL.md) | Overlay, modernise or replace; one model between the systems | - | Modernise |

## Frame and design

| Skill | What it does | Helper script | Playbook |
| --- | --- | --- | --- |
| [`adlc-discovery`](../skill-library/skills/adlc-discovery/SKILL.md) | Discovery before the brief: seats, question set, graded evidence, signed verdict | `discovery.py` | Discovery |
| [`adlc-frame-brief`](../skill-library/skills/adlc-frame-brief/SKILL.md) | Which capability first, frame brief, change impact | - | Engineering |
| [`adlc-requirements`](../skill-library/skills/adlc-requirements/SKILL.md) | Requirements document (BRD) with traceability | `trace.py` | Engineering |
| [`adlc-architecture-review`](../skill-library/skills/adlc-architecture-review/SKILL.md) | ADR, fitness functions, exposure, what the model reads (context, compaction, memory), the document reading ladder, reserved acts, running on the customer's machines | - | Architecture |
| [`adlc-human-loop`](../skill-library/skills/adlc-human-loop/SKILL.md) | Intake, review queue, approval surface, disclosure by role, in-the-loop or on-the-loop, the exception contract and standing instructions | - | Architecture |
| [`adlc-process-flow`](../skill-library/skills/adlc-process-flow/SKILL.md) | Process flows with owners and failure routes | `flow.py` | Engineering, Architecture |
| [`adlc-delivery-plan`](../skill-library/skills/adlc-delivery-plan/SKILL.md) | Delivery plan and Gantt chart | `gantt.py` | Dev |
| [`adlc-design-document`](../skill-library/skills/adlc-design-document/SKILL.md) | Solution design document for one customer | - | Engineering |
| [`adlc-pod-manifest`](../skill-library/skills/adlc-pod-manifest/SKILL.md) | Write and review agent.yaml | - | Dev |
| [`adlc-model-change`](../skill-library/skills/adlc-model-change/SKILL.md) | Training, eval sets, promotion | - | Dev, QA |

## Build

| Skill | What it does | Helper script | Playbook |
| --- | --- | --- | --- |
| [`adlc-harness-guard`](../skill-library/skills/adlc-harness-guard/SKILL.md) | Guard rails on coding agents; vetting a third-party skill | `guard_scan.py`, `skill_scan.py` | Dev, QA |
| [`adlc-unattended-run`](../skill-library/skills/adlc-unattended-run/SKILL.md) | Run with nobody watching, inside ceilings | `run_state.py` | Dev |
| [`adlc-parallel-waves`](../skill-library/skills/adlc-parallel-waves/SKILL.md) | Fan work out safely | `report_check.py`, `waves.py` | Dev |

## Prove

| Skill | What it does | Helper script | Playbook |
| --- | --- | --- | --- |
| [`adlc-build-change`](../skill-library/skills/adlc-build-change/SKILL.md) | Make a change: ask, reuse, test first, smallest diff | `scope_check.py` | Dev |
| [`adlc-eval-set`](../skill-library/skills/adlc-eval-set/SKILL.md) | The answer key: approved cases, four sets, path and outcome | `evalset.py` | QA |
| [`adlc-data-governance`](../skill-library/skills/adlc-data-governance/SKILL.md) | The data register and store map, the seven readiness checks for gate 6, retention, an erasure request carried to a receipt | `data_register.py` | Engineering, Operations |
| [`adlc-security-review`](../skill-library/skills/adlc-security-review/SKILL.md) | Threat model on the ten agentic risks, access to memory and traces, red-team plan | - | QA |
| [`adlc-control-test`](../skill-library/skills/adlc-control-test/SKILL.md) | Prove a control refuses; the tests the rules ask for (disclosure, marking, fairness, accessibility) | - | QA |
| [`adlc-code-review`](../skill-library/skills/adlc-code-review/SKILL.md) | Five-lens review | - | QA, Dev |
| [`adlc-debug`](../skill-library/skills/adlc-debug/SKILL.md) | Hypothesis-led debugging | - | Dev |
| [`adlc-wiring-audit`](../skill-library/skills/adlc-wiring-audit/SKILL.md) | Which controls actually run | `call_sites.py`, `reach.py` | Dev |

## Decide and run

| Skill | What it does | Helper script | Playbook |
| --- | --- | --- | --- |
| [`adlc-gate-record`](../skill-library/skills/adlc-gate-record/SKILL.md) | Make a gate hold; named waivers; evidence digest | `gate.py` | Engineering |
| [`adlc-readiness-audit`](../skill-library/skills/adlc-readiness-audit/SKILL.md) | Grade the 7x7 grid | `grid.py` | Audit sheet |
| [`adlc-measure`](../skill-library/skills/adlc-measure/SKILL.md) | Metric cards, pairs, spend leaks, unit economics, measures of the delivery system, the claims register for what is said outside | `claims.py` | Measurement |
| [`adlc-go-live`](../skill-library/skills/adlc-go-live/SKILL.md) | Go or no-go: readiness, load and cost, people, card, inventory | - | Operations |
| [`adlc-operate`](../skill-library/skills/adlc-operate/SKILL.md) | Release lanes, swaps, drift, incidents and their review, recovery, run record, retirement, an account that leaves | - | Operations |

## Documents

| Skill | What it does | Helper script | Playbook |
| --- | --- | --- | --- |
| [`adlc-controlled-document`](../skill-library/skills/adlc-controlled-document/SKILL.md) | Policies, standards, registers | - | Operations |
| [`adlc-walkthrough-deck`](../skill-library/skills/adlc-walkthrough-deck/SKILL.md) | Walkthrough and gate-review decks | - | Engineering |

## How a skill is built

- **`SKILL.md`** is a router of at most about 100 lines: when to use the skill, the steps, and which reference to open for which step.
- **`references/`** holds the detail - templates, checklists, rules - and is read only when a step calls for it, so a session does not pay for what it does not use.
- **`scripts/`** holds the checks that should not be left to judgement: computing waves, reading a gate, generating a traceability matrix. Each exits non-zero when the answer is no.
- **The description line** is what an agent matches a request against. It ends with a `Covers ...` list of the words people actually use.
- **`.adlc/`** in your repository is where the skills keep shared state: the profile, the code map, gate records, reviews and audits. Commit it.

## The repository comes first

Every skill reads `.adlc/profile.md` before it does anything. The profile says where this repository keeps its decision records and manifests, which of its own scripts to run, its commit policy, its dangerous commands and its rules that must not break. Where the profile and a skill disagree, the profile wins - with one limit: a profile may tighten a rule, never loosen one.

`adlc-codebase-onboard` writes the first profile by reading the code. A blank house-style block for documents and decks is in `skill-library/profiles/house-style.template.md`.
