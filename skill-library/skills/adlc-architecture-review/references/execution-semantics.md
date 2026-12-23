# Execution questions

An agent tries again when it hears nothing, which makes the old failures of distributed systems more likely. Answer each of these in the design. Write the answer in the decision record.

| The question | The rule |
|---|---|
| A retry may repeat an effect | Every write carries an idempotency key, and the target refuses a second use of it |
| "Exactly once" | It cannot be assumed across systems. Design for delivery at least once and effects that are safe to repeat, and say so in the decision record |
| The answer did not come back | That is unknown, not failed. Ask the system of record what happened before doing anything else |
| Several steps make one business transaction | There is no rollback across systems. Each step has a compensating action, and the order is recorded. A step that cannot be compensated gets its approval first |
| Where does state become committed? | Name the commit point for each effect. Before it, cancel. After it, compensate |
| Events arrive twice, late or out of order | The consumer removes duplicates by id, orders by the record's own version and not by arrival, and tolerates a gap |
| Two runs want the same record | One holds a lease. The other backs off |
| The record changed while the agent was working | A write carries the version it read. A mismatch is refused, and the run reads again before deciding |
| Saving state and announcing it | Both are written in one local transaction and the announcement is relayed from there. The receiver records the ids it has handled |
| The same thing fails again and again | After a set number of attempts it is parked, with an owner and an alarm on its age. A replay keeps the original ids |
| A step waits hours or days | The run is parked durably. An approval has an expiry and an escalation, and a parked run holds no lock |
| Did what we intended actually happen? | On a schedule, compare what the runs intended with what the systems of record hold. A difference is an incident |

## The call that may have happened

A write leaves, the target commits it, and the reply is lost. From the agent's side nothing happened.

1. The write carried an idempotency key made from the case and the step, so a repeat would be refused.
2. The run does not repeat it. It marks the step **unknown**.
3. It asks the system of record whether a write with that key exists, records the answer and continues.
4. If the system of record cannot be reached, the run parks with the question open. It does not guess.
5. A scheduled reconciliation compares what runs intended with what the systems hold. A difference is an incident.

Review a design by asking for this path. "We retry three times" is not an answer for a write.

## One chain of identifiers

`capability -> case -> run -> step -> tool call`, carried on every call and every record.

Beside it, each run records who it acted for, the approval it relied on, and the version of everything that can change behaviour: the model, any adapter, the system prompt, the agent's definition, each tool contract, the knowledge index, the policy rules, and the answer key it was last proved on. A model version alone does not reproduce a run.

## Being able to call is not being allowed

Discovery and a shared protocol settle whether two parties can talk. Authority comes from the governed boundary and the identity the request carries. A delegation passes authority down narrower or equal, never wider. Every contract has a version.

## Knowledge has dates

Each source carries when it takes effect, what it supersedes and how far it is trusted. The date it was loaded is a different date. Retrieval answers for the date the question is about. Conflicting sources are shown with their dates, not merged.

## Fourteen situations to walk the design through

Write what the design does in each. "Not applicable" needs a reason.

| The situation | What the design does |
|---|---|
| The model provider is unavailable | A governed fallback, or a designed failure. Never a silent switch to an untested model |
| A tool returns an unclear result | No blind retry of an action that may have committed |
| An approval stays pending | Expiry, escalation and a safe parked state |
| The agent goes beyond its authority | The action is blocked at the boundary and recorded |
| A knowledge source is superseded | The old version is left out, or shown as superseded |
| Two agents change the same record | The conflict is detected and one of them re-reads |
| A model is upgraded | The full key is run again before promotion |
| A request reaches for another tenant's data | Denied, and recorded as a security event |
| The budget is used up | The run halts, or takes a degraded path that was designed |
| The system of record is down | Work is queued durably, retried and reconciled |
| The agent is confident and wrong | An independent check on the business result, and a route to correct it |
| A permission changes while a run is in flight | Authority is checked again before the next privileged action |
| The evidence store is unavailable | Actions that need a record stop. The rest follow a stated restricted mode |
| One agent delegates to another | Authority and scope pass down narrower or equal, never wider |

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#execution
