# The artefact register

Every artefact the playbooks ask for, under one name and one identifier. Use these names in reports. The locations are defaults: `.adlc/profile.md` can move them.

| Id | Artefact | Owner | Where it lives | Skill |
|---|---|---|---|---|
| AR-01 | Discovery record | The decider | `.adlc/discovery.json` | `adlc-discovery` |
| AR-02 | Frame brief | Business owner | `per the profile` | `adlc-frame-brief` |
| AR-03 | Requirements baseline | Solution lead | `per the profile` | `adlc-requirements` |
| AR-04 | Process flow | Process owner | `flow.json` | `adlc-process-flow` |
| AR-05 | Answer key | Whoever owns the right answers | `.adlc/evalset.json` | `adlc-eval-set` |
| AR-06 | Architecture decision record | Architect | `per the profile` | `adlc-architecture-review` |
| AR-07 | Threat model | Security owner | `.adlc/security/` | `adlc-security-review` |
| AR-08 | Manifest and tool contracts | Platform owner | `agent.yaml` | `adlc-pod-manifest` |
| AR-09 | Delivery plan | Delivery lead | `plan.json` | `adlc-delivery-plan` |
| AR-10 | Review report | Reviewer | `.adlc/reviews/` | `adlc-code-review` |
| AR-11 | Wiring audit | Quality lead | `per the profile` | `adlc-wiring-audit` |
| AR-12 | Readiness grid | Accountable owner | `the grid code` | `adlc-readiness-audit` |
| AR-13 | Gate record, and any waiver | Gate owner | `.adlc/gates.json` | `adlc-gate-record` |
| AR-14 | Go-live checklist | Release owner | `.adlc/go-live/` | `adlc-go-live` |
| AR-15 | Capability card and list of components | Capability owner | `per the profile` | `adlc-go-live` |
| AR-16 | Metric card | Business owner | `per the profile` | `adlc-measure` |
| AR-17 | Run record | Operations | `one for each run` | `adlc-operate` |
| AR-18 | Incident record | Quality lead | `per the profile` | `adlc-operate` |
| AR-19 | Handover pack, on a legacy path | System owner | `per the profile` | `adlc-modernise` |
| AR-20 | Data register | Data owner | `.adlc/data-register.json` | `adlc-data-governance` |
| AR-21 | Claims register, where anything is said outside the team | Capability owner | `.adlc/claims.json` | `adlc-measure` |

Every record a script writes under `.adlc/` carries a format number. A script that meets a number later than its own reports the record as unreadable; it does not guess. Update the skill, never the number.

## Handing an artefact on

Who reads each artefact next, and what must be true of it first. A reader checks this before using it.

| Artefact | Read next by | Usable when |
| --- | --- | --- |
| AR-01 Discovery record | `adlc-frame-brief` | The verdict is go, signed by all three roles against the record as it stands (`discovery.py status` exits 0) |
| AR-02 Frame brief | `adlc-requirements`, `adlc-eval-set` | The sponsor has accepted the outcome and the stop criteria |
| AR-03 Requirements baseline | `adlc-architecture-review`, `adlc-build-change`, `adlc-eval-set` | Gate 1 is passed and the document has not changed since (`gate.py verify`) |
| AR-05 Answer key (it may be drafted from an unsigned baseline; it is approved, at gate 7, only against the signed one) | `adlc-build-change`, `adlc-go-live` | Approved by its owner and unchanged since (`evalset.py check` exits 0); gate 7 passed |
| AR-20 Data register | `adlc-architecture-review`, `adlc-security-review`, `adlc-operate` | `data_register.py check` exits 0; gate 6 passed by the data owner |
| AR-06 Architecture decision record | `adlc-pod-manifest`, `adlc-build-change` | Gate 2 is passed |
| AR-07 Threat model | `adlc-control-test`, `adlc-go-live` | The security owner has accepted what is left |
| AR-08 Manifest and tool contracts | `adlc-build-change`, `adlc-wiring-audit`, `adlc-readiness-audit` | The platform owner has signed the access |
| AR-10 Review report | `adlc-gate-record` (gate 3) | No finding of blocking severity is open |
| AR-11 Wiring audit | `adlc-readiness-audit` | Run on the commit being graded |
| AR-12 Readiness grid | `adlc-gate-record`, `adlc-go-live` | Graded by two graders and sampled (`adlc-readiness-audit`); evidence newer than the last change behind each cell |
| AR-13 Gate record | every later step | `gate.py check` exits 0: passed, or waived by a named person until a date that has not gone by |
| AR-14 Go-live checklist | `adlc-operate` | Gate 5 is passed by name |
| AR-18 Incident record | `adlc-eval-set`, `adlc-gate-record` | Severity called by the quality lead (gate 8) |
| AR-21 Claims register | `adlc-go-live`, and anyone about to repeat a figure or a compliance statement | `claims.py check` exits 0: every line has evidence, a named owner and a review date that has not gone by |

What the reader does with what it finds:

| The artefact is | Do this |
| --- | --- |
| Missing | Report it missing, with the step of the journey that should have produced it. Do not write it yourself in passing |
| A draft, or unsigned | You may read it. Say that what you produce rests on a draft, and treat no gate as passed on it |
| Changed after it was approved | It is unapproved: the approval covers what was signed. Say what changed and send it to its owner |
| Out of date: older than the last change behind it, or under a waiver past its close date | Treat it as unapproved, and say what changed since |
| Rejected | Stop. Do not route the work around a decision |
| Waived, and the waiver is live | Proceed, naming the waiver, its owner and its close date in what you produce |

- Nothing becomes approved by being used.
- One skill writes each artefact. Every other skill asks its owner for a change; it does not edit the record.
- Interrupted work resumes from the records under `.adlc/`, never from a summary of the earlier session (**adlc-unattended-run** has the resume steps).
- `python3 scripts/state.py check` reads across the records and names the two that disagree.

## Three rules for the register

- An owner is a person in that role, named in the artefact. You never put your own name, or a placeholder, in an owner field.
- If a repository already has the artefact under another name, keep its file and record the mapping in the profile. Do not create a second copy.
- An artefact that does not exist is reported as missing, with the step of the journey that should have produced it (`journey.md`).

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#artefactregister
