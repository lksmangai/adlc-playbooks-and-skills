# Writing rules

## A requirement can be failed

One sentence, one *shall*, one row. "Support document downloads" cannot be failed. "When a download's reference does not resolve to an account, the intake shall reject it and name the unresolved reference" can.

| Pattern | Shape |
| --- | --- |
| Ubiquitous | The [capability] shall [response]. |
| Event-driven | When [trigger], the [capability] shall [response]. |
| State-driven | While [state], the [capability] shall [response]. |
| Unwanted behaviour | If [condition], then the [capability] shall [response]. |
| Optional feature | Where [configuration], the [capability] shall [response]. |
| Prohibition | The [capability] shall not [act]. |
| Complex | While [state], when [trigger], the [capability] shall [response]. |

State becomes Given, trigger becomes When, response - and every *shall not* - becomes Then.

- **No literal numbers.** Name the quantity and register it in the parameter register. A constant is how a document for any customer becomes a document for one.
- **No identity in a rule.** Five things a requirement never names: the customer, the system of record, the document system, the queue, the channel. Only a capability may reach a decision; a name is a parameter value.
- **A non-functional requirement names four things:** the measure, its threshold (a registered parameter), the window it is measured over, and where it is checked - a test, a gate or a production objective with an owner. One that names no check is a wish, and is marked not assessed.
- **Absence is not failure.** Say what happens when a dependency is absent and, separately, when it fails.
- **Name the three quiet failures:** completed without verification; partially succeeded; refused in observe mode.
- **Fewer than two thirds of functional requirements are Must.**
- **Thirteen themes** to work through, or say why one does not apply: the act; inputs and provenance; derivation; decisions and gates; volume control; the quiet failures; degradation; exceptions raised; configuration; agnosticism; localisation; audit and evidence; agentic containment. Close with the prohibitions.

## Identifiers

Use the prefixes the profile names; with none: `O` objectives, `A`/`C` assumptions and constraints, `FR-nnn`, `NFR-nn`, platform and regulatory families as the organisation defines them, `TP-`/`TC-`/`AD-` prerequisites, conditions and decisions, `R`/`I`/`D` risks, issues, dependencies, `USnn` stories, `Snn` scenarios.

- Allocated once, never renumbered. A superseded requirement keeps its number and is marked superseded.
- A collision on merge is resolved by reissuing at the end of the receiving sequence.
- Outside the document, qualify the reference with the document's identifier.

## Status

Implemented, partially implemented, in progress, not implemented, not assessed, out of scope - or **unverified**. A status claiming existence names a call site or schema object. A status claiming absence records the search terms. With no repository, everything is unverified, and the document says what must happen before approval.

## Stories and scenarios

```
USnn [short title]
As [role] I want [capability] so that [outcome].
Accepted when
  - [criterion a tester can fail]
Traces to FR-nnn, FR-nnn

Snn [title stating the condition]  (Class X)
Given ... When ... Then ... (including what must not happen). Exercises USnn
```

If a requirement serves no narratable actor, write the platform-operator story. Always include a theme for building and operating the platform.

| Class | Scenario |
| --- | --- |
| A | Completes the act |
| B | Real-world variation: two customer shapes |
| C | Missing or incomplete input, reference or dependency |
| D | Conflict and ambiguity |
| E | Failure and recovery |
| F | Repetition |
| G | **Must not happen** - one per prohibition; it fails the build |
| H | Hand-back to a person |
| I | Evidence on demand |
| J | Scale and timeliness |
| K | Platform and operations: isolation, budgets, eventing |

Add "why this one matters" where a naive build would pass while wrong - usually C, F, G and J.

## The sixteen events

Arrive: ingest, enrich, parse, classify, retrieve. Decide: bound, score, tag, draft. Act: dispatch, externalise. Prove: persist, observe, archive, reflect. Continuous: escalate. The default substrate for each is a deterministic rule wherever the business can state the rule.

## Mandatory conditions every document carries

Take them from the profile. With none stated, carry at least: encrypted at rest and in transit; no source document retained beyond the declared period, and deletion from every location including compute hosts; tenant isolation; a model only where the stated model posture permits; no customer or system identity reaching a rule. Each is implemented by a requirement and proved by a scenario.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#failable
