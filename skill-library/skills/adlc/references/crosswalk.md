# Crosswalk: mapping another framework onto this one

An organisation may already group governance by domain, name its gates differently or use its own adoption levels. Do not ask it to rename anything, and do not create a second scheme here. This set has one control framework (the seven rails), one gate scheme (the nine gates) and one scale (the five levels). Translate the person's term with these tables, then work in ours.

## Governance domains to the seven rails

| If they say | It is graded on | Read |
|---|---|---|
| Business governance | Governance & oversight; Value & outcome | [Roles](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#roles) · [Gate operating table](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gate-raci) · [The discovery verdict](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#decision) |
| Identity and access | Security & guardrails | [Where credentials come from](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#identity) · [Tenancy](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#tenancy) |
| Agent authority | Governance & oversight | [Autonomy and the cap](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#autonomy) · [Trust and authority](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#trust) |
| Data governance | Context & memory; Security & guardrails | [Data readiness](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#dataready) · [Labels and contracts](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#datafoundation) · [Data operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#dataops) |
| Model governance | Reliability & recovery; Evaluation & observability | [Model and provider operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#modelops) · [The other assets that change](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#otherassets) |
| Knowledge governance | Context & memory | [Knowledge](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#knowledge) · [Knowledge has dates](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#knowledgedates) |
| Tool governance | Security & guardrails | [Every tool is a contract](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#toolcontract) · [Being a tool for others](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#exposure) · [Third-party components](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#thirdparty) |
| Execution governance | Reliability & recovery; Governance & oversight | [Execution questions](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#execution) · [Approvals](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#approvals) · [The durable run](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#run) |
| Security governance | Security & guardrails | [The ten agentic risks](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#asi) · [The layer that owns each](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#threats) |
| Quality governance | Evaluation & observability | [Four sets](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets) · [Testing the controls](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#controls) |
| Operational governance | Reliability & recovery; Evaluation & observability | [Incidents](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#incident) · [Degraded modes and recovery](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#continuity) · [The steady-state gate](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#gate) |
| Financial governance | Cost & token economics; Value & outcome | [Cost operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#cost) · [Where spend leaks](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#leaks) |
| Change governance | Governance & oversight; Reliability & recovery | [Pipelines and release](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#release) · [Gate 4, change approval](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates) |
| Evidence governance | Evaluation & observability; Governance & oversight | [Evidence and signals](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#evidence) · [The control register](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#controlregister) · [A gate in three layers](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gatelayers) |

## Gate names to the nine gates

| If they call the gate | Here it is | Read |
|---|---|---|
| Intake and eligibility | The intake screen. It sits before our nine gates | [Discovery, lesson 03](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#screen) |
| Discovery approval | The discovery verdict: go, fix gaps or stop, with three signatures | [Discovery, lesson 14](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#decision) |
| Architecture and risk approval | Gate 2 Architecture and impact, with gate 6 Data readiness where data is in scope | [The nine gates](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates) · [Data readiness](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#dataready) |
| Build readiness | Gate 1 Requirement baseline, and gate 7 Evaluation set approval before any build | [The nine gates](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates) · [The answer key](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets) |
| Verification and quality approval | Gate 3 Merge on every change. The full key, the adversarial set and the wiring audit are the evidence for gate 5 | [Four sets](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets) · [The Prove phase](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#journey) |
| Production readiness | The go-live checklist. It feeds gate 5 | [Ready for people](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#people) · [Load and cost](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#loadcost) |
| Controlled release | Gate 5 Go or no-go, then shadow and canary | [Pipelines and release](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#release) |
| Operational acceptance | The steady-state gate: five agreements, renewed on a calendar | [The steady-state gate](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#gate) |
| Outcome and improvement review | The results review, and gate 9 Autonomy change | [Measurement](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#quickstart) · [Autonomy and the cap](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#autonomy) |

Gate 4 (change approval) and gate 8 (the severity call) have no counterpart in a staged scheme: they are not points on a line.

## Adoption levels to the five levels

| If they say | The nearest of ours | Read |
|---|---|---|
| Foundation: the minimum controls, owners, an inventory and evidence | L2 Declared, on the way to L3. Every row of the control register that applies has a named owner, and the capability is on the fleet register | [The control register](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#controlregister) · [The fleet register](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#fleet) |
| Governed: automated enforcement, evaluation and live monitoring | L3 Wired to L4 Evidenced. Controls are on the request path and have been seen to refuse | [Wiring coverage](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#wirecov) · [Testing the controls](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#controls) |
| Optimised: continuous improvement and autonomy within approved limits | L5 Self-verifying. Scheduled checks act without a meeting, and autonomy steps down by itself | [The steady-state gate](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#gate) · [The cap](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#autonomy) |

Our scale starts one step earlier, at L1 Ad hoc. Meeting the standard and being mature are separate readings.

## A lifecycle in seven steps to the journey

| If they say | The journey calls it | Read |
|---|---|---|
| Discover | Decide | [Discovery](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/) |
| Design | Specify and Design | [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/) · [The journey](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#journey) |
| Engineer | Build | [Engineering](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/) · [Developer](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/) |
| Assure | Prove | [QA](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/) · the readiness audit sheet |
| Release | Release | [Ready for people](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#people) · [Pipelines and release](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#release) |
| Operate | Operate | [Operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/) |
| Measure and improve | Operate, the measuring steps | [Measurement](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/) |
| Path selection on an existing estate | Before Design | [Overlay, modernise or replace](https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/) |

## Topics with no single home

| Looking for | Covered in |
|---|---|
| Model lifecycle: selection, provenance, evaluation, tuning, registry, approval, canary, drift, retirement | [Which rung for which question](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#whichrung) · [The assets that change](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#otherassets) · [The answer key](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets) · [Swaps and retirement](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#modelops) · [The fleet register](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#fleet) · [Detection](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#detect) |
| Data and knowledge lifecycle: sources, rights, ingestion, indexing, retrieval, freshness, access, retention | [The probe](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#probe) · [Data readiness](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#dataready) · [Labels and contracts](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#datafoundation) · [Retrieval](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#retrievalmodes) · [Knowledge has dates](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#knowledgedates) · [Tenancy](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#tenancy) · [Data operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#dataops) |
| Integration: interfaces, events, tool servers, agent-to-agent, legacy screens, identity, contract versions | [Tool contracts](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#toolcontract) · [Event contracts](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#eventcontracts) · [Being a tool for others](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#exposure) · [Identity](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#identity) · [Able to call is not allowed](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#callvsallowed) · [The seam](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#seam) · [Existing systems](https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/) |
| Threat modelling | [The ten agentic risks](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#asi) · [The layer that owns each](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#threats) |
| Cost and unit economics | [Cost operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#cost) · [Three costs for each case](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#leaks) · [Cost at peak](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#loadcost) |
| Exceptions | [One way to make an exception](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#exceptions) · [The waiver](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gatelayers) |

- When you report, give our term first and theirs in brackets once: "gate 5, go or no-go (their 'controlled release')".
- If a term of theirs has no row here, say so. Do not guess a mapping.

## Published frameworks

Where a person works from one of these, use the row to find the part of this set that answers it. The descriptions are summaries, last checked against each framework's published text in December 2026. Read the framework's own current text before relying on one. The NIST row describes AI RMF 1.0, which is still the published version; a draft successor (NIST SP 2400-101 ipd) has been open for comment since 9 December 2026.

| Framework | What it asks for | Here |
|---|---|---|
| NIST AI Risk Management Framework: Govern, Map, Measure, Manage | A named structure for risk; the context understood; risk measured; risk acted on | Govern: the nine gates and their accountable names. Map: discovery and the frame brief. Measure: the answer key and the readiness grid. Manage: the control register, release lanes and incidents |
| ISO/IEC 42001, an AI management system | Policy, roles, risk and impact assessment, lifecycle controls, review | **adlc-controlled-document** for the documents; the gate records and registers as the evidence |
| ISO/IEC 42005, AI system impact assessment | Who is affected, the benefits and harms, when to assess again | **adlc-discovery** (intake screen, who is affected) and **adlc-frame-brief** |
| OWASP Top 10 for Agentic Applications | Ten risks, each with mitigations; least agency | **adlc-security-review** uses its identifiers |
| Singapore's Model AI Governance Framework for Agentic AI (2026), four dimensions | Assess and bound the risk first; make people accountable; technical controls and processes; help end users act responsibly | The intake screen and the manifest; the gates and **adlc-human-loop**; the seven rails; **adlc-go-live** (the card, and ready for people) |
| EU AI Act | Duties that depend on the use. Transparency to people; for high-risk uses, oversight, logging, documentation and incident reporting | The intake screen names the duty. **adlc-human-loop**, the run record, **adlc-design-document** and **adlc-operate** (incident) carry it out |
| The G7 minimum elements for an AI bill of materials (2026) | What an inventory of an AI system should list | **adlc-go-live** (the list of what it is made of) |
| The DORA AI capabilities model | Seven conditions under which AI improves software delivery | **adlc-measure** (delivery with agents) |

- A framework's word for a control is not evidence that the control runs. Map the word, then ask for the row in the control register.
- Dates in regulation move. The intake screen records which text was read and when.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/playbook-set/#crosswalk
