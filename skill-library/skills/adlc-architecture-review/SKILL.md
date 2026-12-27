---
name: adlc-architecture-review
description: "Write or review an architecture decision record and design for an agentic capability before build: deterministic-first decisions, which actions need a person's approval at all, the governed boundary, tool contracts, fitness functions, and how a capability is described when exposed to other agents. Covers ADR, gate 2, decision ladder, 'does this need an approval gate', approval policy, choke point, egress, idempotency key, fitness function, MCP exposure, tool description, agent-to-agent, plug-in, registry, additive change, 'design review', context design, context window, compaction, reading ladder for documents, reserved act, on-device."
license: MIT
metadata:
  version: "2.3.0"
---

# Architecture review

Covers the design that goes to gate 2. It does not write the Pod manifest (**adlc-pod-manifest**) or check what is actually wired in code (**adlc-wiring-audit**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Write or review an ADR / a design**
   - Load: `references/adr.md`
2. **Add structural checks to CI; "how do we stop this eroding"**
   - Load: `references/fitness-functions.md`
3. **Expose a capability as a tool; write or review a tool description**
   - Load: `references/exposure.md`
4. **Agents calling agents; adding an adapter or plug-in; an extension point; "is this change additive?"**
   - Load: `references/composition.md`
5. **Retries, lost replies, several steps in one transaction, events, two runs on one record; identifiers; "walk the design through the failure cases"**
   - Load: `references/execution-semantics.md`
6. **Is the data ready for this design? Gate 6, the data register, retention, erasure**
   - Use **adlc-data-governance**.
7. **What the model reads on each step: the order and budget of the context, what happens when the window fills, what is remembered, the prompt cache; "the agent forgot its rules"**
   - Load: `references/context.md`
8. **How work arrives, the review queue, the approval screen, what each role sees**
   - Use **adlc-human-loop**.
9. **The threat model**
   - Use **adlc-security-review**.
10. **Turning documents into fields: extraction, OCR, "send it all to the model?", where a field came from, straight-through or review**
   - Load: `references/reading-ladder.md`
11. **An act only a licensed or accountable person may perform: advice, binding, signing, filing; "the agent prepares, the person acts"**
   - Load: `references/reserved-acts.md`
12. **The capability runs on the customer's machines: a desktop application, enrolment, working offline, a retired device**
   - Load: `references/on-device.md`

## Procedure

1. Read `.adlc/code-map.md` and the frame brief in `.adlc/frame/`.
2. Answer the eight ADR questions. Answer from the code where it exists, citing `path:line`; mark a design intention as intention.
3. For every side effect, name: the tool, reversible or not, the approval policy, the idempotency key, what happens on timeout.
4. List what you could not verify.
5. Write to the decision-record location in the profile, following its naming rule; with none, `.adlc/adr/<nnnn>-<slug>.md`.

## Rules

- Records are append-only: never edit a past decision, add a new one that supersedes it. Identifiers are unique across branches.
- A design intention is marked as intention. Only what the code does is cited with `path:line`.
- The record is decided by one named person at gate 2. Prepare it; never fill in the name.

## The test

A reviewer can name the owner, the authority, the data boundaries, the tool permissions, the approval path, the run state, the recovery, the evidence, the cost limit and the replacement seams - without reading a prompt. If the design needs the prompt to answer any of these, say which.
