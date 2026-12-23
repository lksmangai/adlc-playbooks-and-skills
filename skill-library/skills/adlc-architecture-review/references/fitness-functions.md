# Fitness functions

An automated check that fails the build when a boundary is breached. Write each as a failure whose message names the fix. Prove each red once by breaching the boundary on a scratch branch.

| # | The check | The breach it catches |
| --- | --- | --- |
| 1 | No module in the agent layer imports a database client or a system-of-record SDK | A model-adjacent file gains a write path |
| 2 | Every registered tool has a side-effect class, and every write tool an approval policy | A new tool ships with the default class and no gate |
| 3 | Every decision declares its ladder; none declared is treated as `fallback: none` | A new decision quietly calls a model |
| 4 | No outbound network client exists outside the egress and tool-dispatch modules | A second, unredacted way out |
| 5 | Every write call passes an idempotency key derived from the action's identity, never from a timestamp | A retry creates a second effect |
| 6 | Every decision writes a record in every environment, asserted in tests | Replay works everywhere except production |
| 7 | No secret, threshold or policy value appears in a prompt template | A prompt becomes the configuration store |
| 8 | Every registered capability has a named owner and a service level, checked at deploy | An orphan capability runs for a year |

## Writing one

1. Find the real module names from `.adlc/code-map.md`. Do not assume a layout.
2. Implement as a test in the repository's own test framework: import graph or AST for 1, 4, 5; registry inspection for 2, 3, 8; a text scan for 7.
3. Run it. If it fails today, that is a finding: record it, do not weaken the check. Start it as a ratchet - the list of known violations may only shrink.
4. Breach the boundary on purpose, see red, revert. Record the build.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#fitness
