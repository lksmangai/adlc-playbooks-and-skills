# The journey: every step, and who acts

Thirty-five steps in seven phases, from the first question to retirement. Each one names the agent's part, the automated check and the human decision. Use it to find where a request sits and which skill carries it out. A small change does not visit every step: it enters at Build and leaves at the release gate.

"None" is deliberate. It says what kind of step it is. Never fill a "person decides" cell yourself.

The release gate is gate 5, go or no-go. It is listed in Prove, where its evidence is assembled, and it is decided at the go-live review, once the checklist in the Release phase is complete.

## Decide: before there is a brief

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Discovery | Keeps the record and drafts the questions | The checker refuses a go while a key question is open | Sponsor, delivery lead and risk owner sign go, fix gaps or stop | `adlc-discovery` |
| Intake screen | Lists the rule sets that may apply | Records which rules were read, and when | The risk owner answers each question | `adlc-discovery` |
| Frame brief | Drafts the one page | None. The page is short enough to read | The sponsor accepts the outcome and the stop criteria | `adlc-frame-brief` |

## Specify: what it must do, and how we will know

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Requirement capture | Extracts candidates, each with its source | Every requirement has an id and a source | The product owner decides what counts | `adlc-requirements` |
| Prototype and reactions | Builds something to react to, on sample data | None | The people who will use it react, and scope is set | `adlc-requirements` |
| Process flow | Draws the work as it is and as it will be | Every step that can fail has a route | The process owner confirms the flow | `adlc-process-flow` |
| Answer key | Proposes cases from the requirements and the watched work | Every case has an expected result and a source | The domain owner approves the key before any build | `adlc-eval-set` |
| Baseline sign-off | Assembles the document | Every requirement traces to a test | A named approver signs gate 1 | `adlc-gate-record` |

## Design: data, security and shape

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Plan | Splits the work into phases and dated tasks | Dates, work types and milestones are checked against the plan's range | The delivery lead accepts the plan | `adlc-delivery-plan` |
| Repository analysis | Maps code, interfaces and data | None. Each recovered fact is marked extracted, inferred or ambiguous | None. It is input to the decision | `adlc-codebase-onboard` |
| Data readiness | Profiles a real sample and lists the gaps | Seven checks, each with evidence | The data owner confirms the use | `adlc-data-governance` |
| Security model | Drafts the threat model against the ten agentic risks | None yet. The tests come later | The security owner accepts what is left | `adlc-security-review` |
| Architecture decision | Drafts the record, with the rejected option | Fitness functions state what must stay true | The architect signs gate 2; the platform owner signs the access inside it | `adlc-architecture-review` |
| Manifest and contracts | Writes what the agent may do, and each tool contract | Schemas validate. Declared limits are enforced | The platform owner signs the access | `adlc-pod-manifest` |
| The human loop | Designs the queue and the approval screen | None | Reviewers confirm they can decide from the screen | `adlc-human-loop` |

## Build: small changes, checked as they land

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Build | Writes a failing test, then the smallest change | Scope check, change guard, dependency allow-list | None at this step | `adlc-build-change` |
| Smoke set | Runs the short set on every change | The pipeline blocks on any failure | None. A person is not asked to wave it through | `adlc-eval-set` |
| Review | Reads the change through five lenses | None. A review agent advises and never approves | A reviewer who can explain the change approves it | `adlc-code-review` |

## Prove: evidence before the gate

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Control tests | Writes a test for each control | Each test has been seen to fail once | The QA lead accepts the proof | `adlc-control-test` |
| Full answer key | Runs every case several times | A scorer grades the path and the outcome | The QA lead reads the failures, not only the rate | `adlc-eval-set` |
| Security tests | Runs the adversarial set and the red-team plan | Scanner verdicts bind. The agent only triages | The security owner decides on each finding | `adlc-security-review` |
| Wiring audit | Counts where each control is called | Scans show what is on the request path | None. The count is the finding | `adlc-wiring-audit` |
| Load and cost | Drives realistic conversations at peak volume | Measures latency, failures and cost for each case | The budget owner accepts the cost at peak | `adlc-go-live` |
| Readiness audit | Grades the forty-nine cells | A program computes the cap | The accountable owner sets the autonomy rung | `adlc-readiness-audit` |
| Release gate | Assembles the evidence | The gate reads as open until it is passed | The gate owner passes it or waives it, by name | `adlc-gate-record` |

## Release: to people, in steps

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Go-live readiness | Fills the checklist from the evidence | None. Each line points at its evidence | A named owner says go or no-go | `adlc-go-live` |
| People ready | Drafts the training and the capability's card | None | The reviewers' manager confirms they are trained | `adlc-go-live` |
| Shadow, then canary | None. The capability runs | Compared with the baseline. Rollback is automatic past the line | The release owner widens the share | `adlc-operate` |

## Operate: and learn

| Step | The agent's part | The automated check | The human decision | Skill |
|---|---|---|---|---|
| Observe | None | Detectors on a stable baseline. A record for every run | Whoever is on call decides the response | `adlc-operate` |
| Incident and fix | Reproduces, tests one hypothesis at a time, fixes | A regression test seen red first. Three attempts at most | The quality lead calls the severity at gate 8 | `adlc-debug` |
| Incident becomes a case | Drafts a case from the incident | The set's checker accepts it | The domain owner approves the expected result | `adlc-eval-set` |
| Outcome measured | Computes the number by its recorded method | The method is the same as the baseline's | The sponsor reads it with its paired number | `adlc-measure` |
| Model or asset change | Plans the change and the evidence for promoting it | A frozen set and a promotion gate | The owner promotes or holds | `adlc-model-change` |
| Review and renew | Prepares the five agreements | Each agreement carries a date | The owner renews, or steps autonomy down | `adlc-operate` |
| Retire | Lists what must be removed | A scan shows nothing still calls it | The owner signs the retirement | `adlc-operate` |

## Two debts in every phase

| Phase | Evals: how we will know | Security: what must not happen |
|---|---|---|
| Decide | The success measure and its baseline. What a wrong result costs | The intake screen. What data is touched, and whose it is |
| Specify | Acceptance criteria written as cases. The answer key approved by a person | Rules for personal data. Who may see what |
| Design | What "right" means for each kind of behaviour. Checks on the data and on retrieval | A threat model on the ten agentic risks. Least privilege. The stop control designed |
| Build | A smoke set on every change | Secret scan, dependency allow-list, guard on protected paths |
| Prove | The full key, run several times. The path graded as well as the outcome. Load and cost | Security tests, a red-team plan, the wiring audit |
| Release | Shadow and canary compared with the baseline | The stop control rehearsed. Go or no-go by name |
| Operate | Drift checks on live work. Every incident becomes a case | Monitors for injection and for behaviour that widens. Access reviewed |

## Four common routes

Most work is one of these. Each is a path through the steps above, not a separate method.

| Situation | Skills, in order | What exists at the end |
|---|---|---|
| A new capability, nothing built | `adlc-discovery`, `adlc-frame-brief`, `adlc-requirements`, `adlc-eval-set`, `adlc-data-governance`, `adlc-architecture-review`, `adlc-security-review`, `adlc-pod-manifest`, `adlc-build-change`, `adlc-control-test`, `adlc-wiring-audit`, `adlc-readiness-audit`, `adlc-go-live` | A signed go, a baseline, an approved answer key, a manifest, controls seen to refuse, a grid code and a go or no-go by name |
| A change to a capability that is live | `adlc-frame-brief` (change impact note), `adlc-build-change`, `adlc-code-review`, `adlc-eval-set` (regression), `adlc-operate` (release lane) | An impact note, a reviewed change, the regression result, a release record |
| An incident, and the fix | `adlc-operate` (incident record), `adlc-debug`, `adlc-control-test`, `adlc-eval-set` (the incident becomes a case), `adlc-gate-record` (the severity call, and the rung) | An incident record, a regression test seen red first, a new permanent case, a decision on the rung |
| An existing system an agent will meet | `adlc-codebase-onboard`, `adlc-modernise`, then the first route from `adlc-frame-brief` | A code map with every fact marked, a declared path, a seam register and a parity set |

A regulated change adds `adlc-controlled-document` for the policy or record it touches and `adlc-design-document` where a customer's exhibit changes. Neither replaces a step.

## How much of a route to walk

Doing every step for a small job teaches people to skip steps. Choose the depth from facts, before the work starts, and write it down.

| Depth | All of these are true | Walk |
|---|---|---|
| Small | It changes something already baselined. No new tool, data, reader or permission. Every effect can be undone. It can be reviewed in one sitting | Build, smoke set, review, the release lane. Two lines in the pull request stand in for the impact note |
| Standard | It is neither of the others | The matching route above, each document at the length its reader needs |
| Full | Any of: an effect that cannot be undone; personal or regulated data for the first time; people outside the organisation reached; a higher autonomy rung; a legal or regulated decision | The first route complete, with a second grader and a red-team exercise |

- One fact from *Full* makes it Full. It is not outvoted by the others.
- Depth changes how much is written and how many cases are run. It never removes a control that applies, a person's decision at a binding gate, or a test seen to fail. Which controls apply is settled in `adlc-readiness-audit`.
- Name each step that was left out, with its reason, in the impact note or the brief: "no discovery: the baseline covers it". A step missing with no reason is a finding.
- The agent proposes the depth. Going shallower than the table says is a person's decision, recorded by name. Going deeper needs nobody's permission.
- When a fact changes part-way, such as a new tool or a new kind of data, the depth is chosen again there and then.

## Skills that belong to no single step

| Skill | When it is used |
|---|---|
| `adlc-modernise` | Before Decide ends, when an existing system does this work today: overlay, modernise or replace |
| `adlc-design-document` | In Design, when one customer or deployment needs its own technical exhibit |
| `adlc-controlled-document` | At any step that produces a policy, standard, procedure or register |
| `adlc-walkthrough-deck` | Before any gate review that is presented |
| `adlc-harness-guard` | From the first commit: what a coding agent may edit, and what it may install |
| `adlc-parallel-waves` | In Build, when a task list is split across several coding agents |
| `adlc-unattended-run` | In Build and Prove, when a pipeline runs with nobody watching |

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#journey
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#howmuch
