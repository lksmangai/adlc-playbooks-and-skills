# Quick index by literal phrase

Literal matches only. Anything that needs judgement is settled by Precedence above.

| The request mentions | Skill |
| --- | --- |
| `agent.yaml`, `pod.yaml`, a manifest block | adlc-pod-manifest |
| BRD, FR- / NFR-, traceability, "did we build what was asked", a requirement with no task | adlc-requirements |
| "where else do we do this", the same bug in other places | adlc-debug |
| address the review comments, reply to a reviewer, a finding you disagree with | adlc-code-review |
| "have we hit this before", `.adlc/lessons/` | adlc-build-change |
| "is this repo ready for coding agents", flaky suite, clean checkout | adlc-codebase-onboard |
| multi-turn cases, simulated user | adlc-eval-set |
| policy engine, Cedar, Rego, policy generated from the manifest | adlc-pod-manifest |
| how much process a small change needs, depth | adlc (`journey.md`) |
| ADR, fitness function, tool description, context design, compaction, what is remembered | adlc-architecture-review |
| Gantt, milestones, phase table | adlc-delivery-plan |
| swim lanes, exception route, flowchart | adlc-process-flow |
| policy, SOP, exception register | adlc-controlled-document |
| gate review deck, walkthrough deck | adlc-walkthrough-deck |
| protected path, ratchet, change guard | adlc-harness-guard |
| call sites, wiring coverage | adlc-wiring-audit |
| runtime evidence, "did the control actually run", deny paths, every entry point | adlc-control-test |
| applicability profile, "does this control apply to us", not applicable, calibration examples, two graders disagree | adlc-readiness-audit |
| grid code, `ADLC1-`, the cap | adlc-readiness-audit |
| metric card, paired metric, spend leak, unit economics, price per case, margin floor, a figure or compliance statement used outside the team, claims register, `claims.py` | adlc-measure |
| extension point, reading ladder, OCR, scanned form, extracted field and where it came from, straight-through or review, reserved act, licensed person, on-device, on the customer's machine, enrolment, offline | adlc-architecture-review |
| exception contract, exception class, batch outcomes, standing instruction, suppression list, "never contact", permission to contact | adlc-human-loop |
| an account, client or business unit leaves; client offboarding; revoke our agents' access | adlc-operate |
| canonical model, identity map, master data, one model between systems, field authority, two systems disagree | adlc-modernise |
| which acts only a licensed person may perform, asked in discovery | adlc-discovery |
| incident, post-incident review, recovery plan, restore, model swap, T-60 / T-30 / T-7, release lane, prompt or threshold change, drift, decommission | adlc-operate |
| embedding model, re-index, OCR or parser upgrade, knowledge graph build | adlc-model-change |
| answer key, eval set, smoke set, regression set, pass rate claim, `evalset.py` | adlc-eval-set |
| data register, gate 6, data readiness, retention period, erasure or deletion request, residency, lawful basis, `data_register.py` | adlc-data-governance |
| threat model, ASI01-ASI10, goal hijack, memory poisoning, red team | adlc-security-review |
| go/no-go, load test, cost at peak, reviewer training, system card, bill of materials | adlc-go-live |
| discovery, intake screen, evidence grade, key question, stop line, playback, `discovery.py` | adlc-discovery |
| capability map, as-is process, "which one first" | adlc-frame-brief |
| a skill, plugin or tool server from someone else, `skill_scan.py` | adlc-harness-guard |
| waiver, override, `.adlc/no-waiver`, evidence digest | adlc-gate-record |
| on the loop, sampled review, stop control | adlc-human-loop |
| fine-tune, adapter, quantise, checkpoint, promotion in the registry, "a new model version is out" | adlc-model-change |
| deploy, ship it, roll out, canary, roll back, "release this change" (a capability already live) | adlc-operate |
| first launch, "are we ready to go live" | adlc-go-live |
| guardrail on the coding agent, "the agent may not edit this", protected file | adlc-harness-guard |
| "which idea should we build first", "is this worth an agent" | adlc-frame-brief |
| sign-off, "who signs this off", record the decision | adlc-gate-record |
| implement, add a feature, refactor, test first | adlc-build-change |
| trigger, inbox, review queue, approval screen | adlc-human-loop |
| code review, PR review, "is this ready to merge", finding with file:line | adlc-code-review |
| bug, broken run, "not working", stuck in running, root cause | adlc-debug |
| control test, "seen to fail", proof of failure, two-arm test, NOT_RUN, disclosure test, fairness by group, marking of synthetic content | adlc-control-test |
| unattended, headless, run ceilings, "why did it stop", `run_state.py` | adlc-unattended-run |
| fan-out, waves, sub-agent report, write-write conflict, `waves.py` | adlc-parallel-waves |
| legacy, brownfield, overlay, strangler, Path O / M / R, parity set, handover pack | adlc-modernise |
| onboard, retrofit, "map this repo", `.adlc/profile.md`, `.adlc/code-map.md` | adlc-codebase-onboard |
| solution design document, technical exhibit, system landscape | adlc-design-document |

A phrase that appears here and still seems to fit two skills is not a literal match. Go back to Precedence.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#stages
