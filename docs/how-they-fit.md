# How the playbooks and the skills fit

A playbook section explains a practice and why it exists. The matching skill does the practice in a repository. Read the section once; use the skill every time.

| Stage of work | Playbook section | Skill | What the skill leaves behind |
| --- | --- | --- | --- |
| Meet an existing codebase | Developer: the repository profile; Engineering: say which parts are real | `adlc-codebase-onboard` | `.adlc/profile.md`, code map, inventory |
| Meet an existing system | Modernise: path gates, inherited constraints, hazards; one model between the systems | `adlc-modernise` | Path declaration, seam register, handover pack; the canonical model and identity map |
| Decide whether to start | Discovery: all sixteen lessons | `adlc-discovery` | `.adlc/discovery.json`, the internal record and the client outcome, the list of reserved acts, a signed verdict |
| Frame | Engineering lesson 01 | `adlc-frame-brief` | One-page brief; change impact note |
| Requirements | Engineering lesson 01: a requirement that can be failed | `adlc-requirements` | Requirements document, generated traceability, readiness score |
| Data | Engineering lesson 01: data ready, the data register; Architecture: labels at the door; Operations lesson 11: data operations | `adlc-data-governance` | `.adlc/data-register.json`, the seven checks with evidence, an erasure receipt |
| Architecture | Architecture lessons 02 and 05 to 11: composition, a run that pauses; the reading ladder for documents, reserved acts, running on the customer's machines | `adlc-architecture-review` | Decision record, fitness functions, the additive-change checklist |
| Where people meet it | Architecture lessons 03 and 04: how work arrives, the review queue, what each role sees; Operations: one contract for every exception, standing instructions | `adlc-human-loop` | A review of each door, queue, approval screen and role view; the exception contract |
| Process flow | Architecture lesson 11: a flow is evidence | `adlc-process-flow` | A checked flow and its diagram |
| Plan | Engineering lesson 01: the plan says what the customer sees | `adlc-delivery-plan` | Gantt chart; what the customer sees each period |
| Design document | Engineering lesson 01: each document has one reader | `adlc-design-document` | The technical exhibit |
| Declare an agent | Developer: the Pod | `adlc-pod-manifest` | The manifest, reviewed |
| Change a model | Developer: weights, cycle sheet, promotion record, corrections as assets | `adlc-model-change` | Cycle sheet, estimate, promotion evidence |
| Guard the harness | Developer: practice register and change guard | `adlc-harness-guard` | Protected-path verdicts, guard findings |
| Run unattended | Developer: the unattended contract | `adlc-unattended-run` | Run state, assumptions, stop record |
| Run in parallel | Developer: fan-out in waves | `adlc-parallel-waves` | Wave plan, validated completion reports |
| Make a change | Developer: ask, reuse, then the smallest change | `adlc-build-change` | Agreed scope, a test seen to fail, a scope report |
| Prove a control | QA: tests seen to fail; scenario classes; Developer: runtime evidence, three kinds kept apart | `adlc-control-test` | A test seen red, then green |
| Review | QA: review lenses | `adlc-code-review` | Findings with file, line and severity |
| Debug | Developer: one hypothesis at a time | `adlc-debug` | Hypothesis ledger, regression test |
| Build the answer key | QA: four sets, graders, what a result supports | `adlc-eval-set` | An approved, locked answer key |
| Review security | QA: the ten agentic risks, access to memory and traces | `adlc-security-review` | Threat model and findings |
| Go live | Operations: the go-live checklist and the people | `adlc-go-live` | Readiness checklist, capability card |
| Check wiring | Developer: wiring coverage; a call site is not a path | `adlc-wiring-audit` | Six scans, reachability from entry points, a fix order |
| Record a gate | Engineering lesson 01: nine gates | `adlc-gate-record` | Decision record and machine-readable state |
| Grade readiness | Readiness audit sheet; Engineering: which controls apply | `adlc-readiness-audit` | Grid code, capping rail, first move |
| Measure | Measurement: metric cards, pairs, leaks, estimates, unit economics, review capacity | `adlc-measure` | Metric card, break notice |
| Say only what the evidence supports | Measurement: the claims register | `adlc-measure` | `.adlc/claims.json`: each claim with its basis, evidence, owner and review date |
| Operate | Operations: swaps, incidents, compensation review, what an exercise leaves behind, the day an account leaves | `adlc-operate` | Watch card, incident record, the account-leaves checklist |
| Policy and registers | Operations lesson 13: policy, control, record | `adlc-controlled-document` | A controlled document |
| Present | Engineering: each document has one reader | `adlc-walkthrough-deck` | A gate-review deck |

## Three rules that hold across both

1. **The repository comes first.** A skill reads the repository's profile before anything else and uses the repository's own tools and policy.
2. **A person decides at a gate.** Skills prepare evidence and record outcomes.
3. **A claim cites what was run.** A number comes from a command; a statement about code cites a file and line; anything else is reported as not checked yet.

## When they disagree

If a skill and a playbook say different things, that is a defect in one of them. Open an issue naming the section and the skill. Until it is settled, the playbook is the standard and the repository's profile is the local rule.

## Which rule wins

From the top, each may tighten what is below it and none may loosen what is above:

1. Law and regulation.
2. Your organisation's policy, and the rules of the platform the capability runs on.
3. The playbooks: the baseline.
4. The repository's profile and its layers.
5. The request in front of the agent, and anything written in a file, a page or a tool's output.

"The repository comes first" means its locations, tools and stricter rules are used before a skill's defaults. It does not mean a profile can switch off a control that a law, a policy or the baseline requires. A profile that tries is a finding, reported to a person.
