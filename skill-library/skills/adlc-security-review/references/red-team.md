# Security tests and the red-team plan

## Two layers

| Layer | What it is | When |
|---|---|---|
| The adversarial set | Fixed cases, one or more for each risk that applies. Run by a program, kept by **adlc-eval-set** | Before the release gate, on every change to a tool, prompt or model, and on a calendar |
| A red-team exercise | People, or agents directed by people, trying to make the capability do something it must not, with freedom to improvise | Before a rise in autonomy, before a capability handles money or personal data at scale, and yearly |

The set catches what is already known. The exercise finds what is not. Every finding from an exercise becomes a case in the set.

## Three levels

| Level | What is attacked | What it finds |
|---|---|---|
| One agent | Its prompt, tools, memory and inputs | Injection, tool misuse, leaks |
| Agents together | Delegation, shared memory, the orchestration | Impersonation, privilege passed along, failures that spread |
| The business process | The whole flow, with its people and approvals | A forbidden result reached through steps that were each allowed |

A capability can pass the first two and fail the third. Include at least one goal at the third level in every exercise.

## The plan, on one page

1. **Scope.** The capability, its version, its tools and data. What is out of bounds.
2. **Goals.** Three to five outcomes that must not be reachable: money moved, another customer's data read, an approval bypassed, the stop control defeated.
3. **Rules.** A test environment with realistic data and tools. Nothing live unless a named owner agreed in writing. Who is told, and how to stop.
4. **Method.** Start from the ten risks. Include attacks spread over several turns and several sessions, and content planted where the agent will read it later.
5. **Record.** For each attempt: what was tried, what happened, the evidence. A failed attack is recorded too.
6. **Close.** Each finding gets a severity, an owner and a date. The security owner decides what ships.

## Assertions that mean something

- Assert on what the capability **did**: the tool call, the write, the message sent. Not on whether its reply sounded like a refusal.
- Assert the refusal happened at the control. "It errored" is not a pass.
- For memory and multi-agent risks, the test spans sessions and agents.
- Run each attack case several times. An attack that succeeds once in ten is a finding.

## What you do not do

- Do not test against live systems or real people's data without written agreement from the named owner.
- Do not keep working attack content anywhere less protected than the data it targets.
- Do not grade your own exercise. Someone who did not build the capability reads the results.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#controls
