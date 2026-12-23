# The ADR

## Eight questions every ADR answers

1. Why is an agent needed, rather than a deterministic workflow or conventional automation?
2. Which decisions are model-assisted, which remain deterministic, and what is each decision's ladder?
3. What can the system read, change, send or approve - and under whose authority?
4. What may leave the perimeter, through which gateway, and what happens when it refuses?
5. Which component is replaceable, and what contract protects the replacement?
6. What happens when the model, a tool, the policy service, the approval service or the system of record is unavailable?
7. How is a partial or uncertain transaction reconciled?
8. What evidence shows acceptable quality, safety, cost and operational readiness?

## Template

```
# ADR-[nnnn] - [title] - [date] - status: proposed | accepted | superseded by ADR-[n]
Context            : [the requirement ids this serves]
Decision           : [one paragraph]
Answers 1-8        : [one short answer each; path:line where code exists]
Side effects       : [tool | reversible? | tier | approval | idempotency key | on_timeout]
Alternatives       : [each with the reason it lost]
Consequences       : [what gets harder]
Boundary diagram   : [Mermaid text, in this file: components, the one choke point, each exit from the perimeter]
Fitness functions  : [which checks protect this decision]
Could not verify   : [explicit]
Decided by         : [one name - left blank until gate 2]
```

The diagram is text so that a change to the boundary shows up as a diff a reviewer reads. Keep it to what the decision moves: every arrow that crosses the perimeter, and the choke point each write passes. Draw a process with steps, owners and failure routes with **adlc-process-flow**, whose program checks it.

### The cold read

Before gate 2, give the record alone to a reader who was not in the design conversations: a person, or a fresh agent session given only the file. Every question they must ask is an assumption the record does not state; it goes into the record or onto its *Could not verify* line. The approver at gate 2 reads it cold too.

## Review findings to look for

| Finding | Why it matters |
| --- | --- |
| A decision with no declared ladder | It calls a model by default |
| Policy, a threshold or a limit held in a prompt | It can be argued with in natural language |
| A write path that does not pass the one choke point | A second door, where controls are forgotten |
| An approval that proceeds on timeout | A record of a human who never looked. `on_timeout: deny` is the only safe value |
| An idempotency key built from a run id or a timestamp | A retry is a new run, so the effect fires twice |
| Success inferred from the absence of an error | A parse failure becomes a green step. Three outcomes: ok, fail, abstain |
| A fallback that crosses a data-classification or residency boundary | The outage becomes a breach |
| Enforcement at many call sites instead of one | The forty-first call site is unprotected |

Implementation order: bound the use case; map the deterministic path; define contracts and trust boundaries; build the smallest end-to-end slice with evidence and error handling; evaluate before expanding autonomy.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#review
