# Crosswalk: mapping another framework onto this one

An organisation may already group governance by domain, name its gates differently or use its own adoption levels. Do not ask it to rename anything, and do not create a second scheme here. This set has one control framework (the seven rails), one gate scheme (the nine gates) and one scale (the five levels). Translate the person's term with these tables, then work in ours.

## Governance domains to the seven rails

| If they say | It is graded on | Read |
|---|---|---|
| Business governance | Governance & oversight; Value & outcome | [Roles](https://agentic-ai-engineering-playbook.netlify.app/#roles) · [Gate operating table](https://agentic-ai-engineering-playbook.netlify.app/#gate-raci) · [The discovery verdict](https://agentic-ai-discovery-playbook.netlify.app/#decision) |
| Identity and access | Security & guardrails | [Where credentials come from](https://agentic-ai-architecture-playbook.netlify.app/#identity) · [Tenancy](https://agentic-ai-architecture-playbook.netlify.app/#tenancy) |
| Agent authority | Governance & oversight | [Autonomy and the cap](https://agentic-ai-engineering-playbook.netlify.app/#autonomy) · [Trust and authority](https://agentic-ai-architecture-playbook.netlify.app/#trust) |
| Data governance | Context & memory; Security & guardrails | [Data readiness](https://agentic-ai-engineering-playbook.netlify.app/#dataready) · [Labels and contracts](https://agentic-ai-architecture-playbook.netlify.app/#datafoundation) · [Data operations](https://agentic-ai-operations-playbook.netlify.app/#dataops) |
| Model governance | Reliability & recovery; Evaluation & observability | [Model and provider operations](https://agentic-ai-operations-playbook.netlify.app/#modelops) · [The other assets that change](https://agentic-ai-dev-playbook.netlify.app/#otherassets) |
| Knowledge governance | Context & memory | [Knowledge](https://agentic-ai-architecture-playbook.netlify.app/#knowledge) · [Knowledge has dates](https://agentic-ai-architecture-playbook.netlify.app/#knowledgedates) |
| Tool governance | Security & guardrails | [Every tool is a contract](https://agentic-ai-architecture-playbook.netlify.app/#toolcontract) · [Being a tool for others](https://agentic-ai-architecture-playbook.netlify.app/#exposure) · [Third-party components](https://agentic-ai-dev-playbook.netlify.app/#thirdparty) |
| Execution governance | Reliability & recovery; Governance & oversight | [Execution questions](https://agentic-ai-architecture-playbook.netlify.app/#execution) · [Approvals](https://agentic-ai-architecture-playbook.netlify.app/#approvals) · [The durable run](https://agentic-ai-architecture-playbook.netlify.app/#run) |
| Security governance | Security & guardrails | [The ten agentic risks](https://agentic-ai-qa-playbook.netlify.app/#asi) · [The layer that owns each](https://agentic-ai-architecture-playbook.netlify.app/#threats) |
| Quality governance | Evaluation & observability | [Four sets](https://agentic-ai-qa-playbook.netlify.app/#sets) · [Testing the controls](https://agentic-ai-qa-playbook.netlify.app/#controls) |
| Operational governance | Reliability & recovery; Evaluation & observability | [Incidents](https://agentic-ai-operations-playbook.netlify.app/#incident) · [Degraded modes and recovery](https://agentic-ai-operations-playbook.netlify.app/#continuity) · [The steady-state gate](https://agentic-ai-operations-playbook.netlify.app/#gate) |
| Financial governance | Cost & token economics; Value & outcome | [Cost operations](https://agentic-ai-operations-playbook.netlify.app/#cost) · [Where spend leaks](https://agentic-ai-measurement-playbook.netlify.app/#leaks) |
| Change governance | Governance & oversight; Reliability & recovery | [Pipelines and release](https://agentic-ai-operations-playbook.netlify.app/#release) · [Gate 4, change approval](https://agentic-ai-engineering-playbook.netlify.app/#gates) |
| Evidence governance | Evaluation & observability; Governance & oversight | [Evidence and signals](https://agentic-ai-architecture-playbook.netlify.app/#evidence) · [The control register](https://agentic-ai-engineering-playbook.netlify.app/#controlregister) · [A gate in three layers](https://agentic-ai-engineering-playbook.netlify.app/#gatelayers) |

## Gate names to the nine gates

| If they call the gate | Here it is | Read |
|---|---|---|
| Intake and eligibility | The intake screen. It sits before our nine gates | [Discovery, lesson 03](https://agentic-ai-discovery-playbook.netlify.app/#screen) |
| Discovery approval | The discovery verdict: go, fix gaps or stop, with three signatures | [Discovery, lesson 14](https://agentic-ai-discovery-playbook.netlify.app/#decision) |
| Architecture and risk approval | Gate 2 Architecture and impact, with gate 6 Data readiness where data is in scope | [The nine gates](https://agentic-ai-engineering-playbook.netlify.app/#gates) · [Data readiness](https://agentic-ai-engineering-playbook.netlify.app/#dataready) |
| Build readiness | Gate 1 Requirement baseline, and gate 7 Evaluation set approval before any build | [The nine gates](https://agentic-ai-engineering-playbook.netlify.app/#gates) · [The answer key](https://agentic-ai-qa-playbook.netlify.app/#sets) |
| Verification and quality approval | Gate 3 Merge on every change. The full key, the adversarial set and the wiring audit are the evidence for gate 5 | [Four sets](https://agentic-ai-qa-playbook.netlify.app/#sets) · [The Prove phase](https://agentic-ai-engineering-playbook.netlify.app/#journey) |
| Production readiness | The go-live checklist. It feeds gate 5 | [Ready for people](https://agentic-ai-operations-playbook.netlify.app/#people) · [Load and cost](https://agentic-ai-qa-playbook.netlify.app/#loadcost) |
| Controlled release | Gate 5 Go or no-go, then shadow and canary | [Pipelines and release](https://agentic-ai-operations-playbook.netlify.app/#release) |
| Operational acceptance | The steady-state gate: five agreements, renewed on a calendar | [The steady-state gate](https://agentic-ai-operations-playbook.netlify.app/#gate) |
| Outcome and improvement review | The results review, and gate 9 Autonomy change | [Measurement](https://agentic-ai-measurement-playbook.netlify.app/#quickstart) · [Autonomy and the cap](https://agentic-ai-engineering-playbook.netlify.app/#autonomy) |

Gate 4 (change approval) and gate 8 (the severity call) have no counterpart in a staged scheme: they are not points on a line.

## Adoption levels to the five levels

| If they say | The nearest of ours | Read |
|---|---|---|
| Foundation: the minimum controls, owners, an inventory and evidence | L2 Declared, on the way to L3. Every row of the control register that applies has a named owner, and the capability is on the fleet register | [The control register](https://agentic-ai-engineering-playbook.netlify.app/#controlregister) · [The fleet register](https://agentic-ai-operations-playbook.netlify.app/#fleet) |
| Governed: automated enforcement, evaluation and live monitoring | L3 Wired to L4 Evidenced. Controls are on the request path and have been seen to refuse | [Wiring coverage](https://agentic-ai-dev-playbook.netlify.app/#wirecov) · [Testing the controls](https://agentic-ai-qa-playbook.netlify.app/#controls) |
| Optimised: continuous improvement and autonomy within approved limits | L5 Self-verifying. Scheduled checks act without a meeting, and autonomy steps down by itself | [The steady-state gate](https://agentic-ai-operations-playbook.netlify.app/#gate) · [The cap](https://agentic-ai-engineering-playbook.netlify.app/#autonomy) |

Our scale starts one step earlier, at L1 Ad hoc. Meeting the standard and being mature are separate readings.

## A lifecycle in seven steps to the journey

| If they say | The journey calls it | Read |
|---|---|---|
| Discover | Decide | [Discovery](https://agentic-ai-discovery-playbook.netlify.app/) |
| Design | Specify and Design | [Architecture](https://agentic-ai-architecture-playbook.netlify.app/) · [The journey](https://agentic-ai-engineering-playbook.netlify.app/#journey) |
| Engineer | Build | [Engineering](https://agentic-ai-engineering-playbook.netlify.app/) · [Developer](https://agentic-ai-dev-playbook.netlify.app/) |
| Assure | Prove | [QA](https://agentic-ai-qa-playbook.netlify.app/) · the readiness audit sheet |
| Release | Release | [Ready for people](https://agentic-ai-operations-playbook.netlify.app/#people) · [Pipelines and release](https://agentic-ai-operations-playbook.netlify.app/#release) |
| Operate | Operate | [Operations](https://agentic-ai-operations-playbook.netlify.app/) |
| Measure and improve | Operate, the measuring steps | [Measurement](https://agentic-ai-measurement-playbook.netlify.app/) |
| Path selection on an existing estate | Before Design | [Overlay, modernise or replace](https://agentic-ai-modernise-or-overlay.netlify.app/) |

## Topics with no single home

| Looking for | Covered in |
|---|---|
| Model lifecycle: selection, provenance, evaluation, tuning, registry, approval, canary, drift, retirement | [Which rung for which question](https://agentic-ai-architecture-playbook.netlify.app/#whichrung) · [The assets that change](https://agentic-ai-dev-playbook.netlify.app/#otherassets) · [The answer key](https://agentic-ai-qa-playbook.netlify.app/#sets) · [Swaps and retirement](https://agentic-ai-operations-playbook.netlify.app/#modelops) · [The fleet register](https://agentic-ai-operations-playbook.netlify.app/#fleet) · [Detection](https://agentic-ai-operations-playbook.netlify.app/#detect) |
| Data and knowledge lifecycle: sources, rights, ingestion, indexing, retrieval, freshness, access, retention | [The probe](https://agentic-ai-discovery-playbook.netlify.app/#probe) · [Data readiness](https://agentic-ai-engineering-playbook.netlify.app/#dataready) · [Labels and contracts](https://agentic-ai-architecture-playbook.netlify.app/#datafoundation) · [Retrieval](https://agentic-ai-architecture-playbook.netlify.app/#retrievalmodes) · [Knowledge has dates](https://agentic-ai-architecture-playbook.netlify.app/#knowledgedates) · [Tenancy](https://agentic-ai-architecture-playbook.netlify.app/#tenancy) · [Data operations](https://agentic-ai-operations-playbook.netlify.app/#dataops) |
| Integration: interfaces, events, tool servers, agent-to-agent, legacy screens, identity, contract versions | [Tool contracts](https://agentic-ai-architecture-playbook.netlify.app/#toolcontract) · [Event contracts](https://agentic-ai-architecture-playbook.netlify.app/#eventcontracts) · [Being a tool for others](https://agentic-ai-architecture-playbook.netlify.app/#exposure) · [Identity](https://agentic-ai-architecture-playbook.netlify.app/#identity) · [Able to call is not allowed](https://agentic-ai-architecture-playbook.netlify.app/#callvsallowed) · [The seam](https://agentic-ai-architecture-playbook.netlify.app/#seam) · [Existing systems](https://agentic-ai-modernise-or-overlay.netlify.app/) |
| Threat modelling | [The ten agentic risks](https://agentic-ai-qa-playbook.netlify.app/#asi) · [The layer that owns each](https://agentic-ai-architecture-playbook.netlify.app/#threats) |
| Cost and unit economics | [Cost operations](https://agentic-ai-operations-playbook.netlify.app/#cost) · [Three costs for each case](https://agentic-ai-measurement-playbook.netlify.app/#leaks) · [Cost at peak](https://agentic-ai-qa-playbook.netlify.app/#loadcost) |
| Exceptions | [One way to make an exception](https://agentic-ai-engineering-playbook.netlify.app/#exceptions) · [The waiver](https://agentic-ai-engineering-playbook.netlify.app/#gatelayers) |

- When you report, give our term first and theirs in brackets once: "gate 5, go or no-go (their 'controlled release')".
- If a term of theirs has no row here, say so. Do not guess a mapping.

Go deeper: https://agentic-ai-playbook-set.netlify.app/#crosswalk
