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
| AR-18 | Incident record | Incident owner | `.adlc/bugs/` | `adlc-debug` |
| AR-19 | Handover pack, on a legacy path | System owner | `per the profile` | `adlc-modernise` |
| AR-20 | Data register | Data owner | `.adlc/data-register.json` | `adlc-data-governance` |

- An owner is a person in that role, named in the artefact. You never put your own name, or a placeholder, in an owner field.
- If a repository already has the artefact under another name, keep its file and record the mapping in the profile. Do not create a second copy.
- An artefact that does not exist is reported as missing, with the step of the journey that should have produced it (`journey.md`).

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#artefactregister
