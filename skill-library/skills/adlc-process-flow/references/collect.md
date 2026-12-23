# Collecting and drawing a flow

## Collect

| What | Becomes |
| --- | --- |
| Intake tracks - usually one to three, four at most | One column each |
| Each step, in order: what happens | A node with a short verb-phrase title ("Extract the policy number") |
| Who owns the step | Its kind: `source`, `agent`, `system`, `person`, `document`, `exception`, `hub` |
| Decisions and their branch labels | A `decision` node with a labelled edge per branch |
| Steps that can fail | `can_fail: true`, and one line in `exceptions` saying where it routes |
| Where tracks converge, and what happens after | A `hub`, then the shared steps |

| Kind | Use for |
| --- | --- |
| `source` | Where work enters: a feed, an inbox, a portal |
| `agent` | A step an AI agent performs. `owner` is the agent's name |
| `system` | The system of record changes state. `owner` is the system |
| `person` | Notify, assign or approve, done by people. `owner` is the role |
| `decision` | Any question with two or more outcomes |
| `document` | A report or document produced |
| `exception` | A manual-review branch |
| `hub` | Where tracks converge |

Edges: `flow` (default), `handoff` for a document passing between owners, `exception` for a failure route.

## Two layouts

- **Tracks**: one column per intake track, flow running down, converging on a hub.
- **Stacked sections**: numbered sections, flow left to right inside each and down between them, ending in the guard rails and the outputs. Use it for one long process.

## Checks

- `flow.py` reports no problems.
- No arrow crosses a node. Labels sit clear of lines.
- Every failure flag has a matching exception route, and the counts in the summary line match the picture.
- Every agent named in the surrounding text appears with the same name.
- The legend lists only what is used.
- Text is readable at the size it will be printed.
- An approval by a person appears before every irreversible, financial, binding or externally sent step.
- A designed fallback - a branch that looks like failure and must raise nothing - is labelled as one.

## What the figure feeds

The exception routes become control tests (**adlc-control-test**). The agent steps are checked against each manifest (**adlc-pod-manifest**). The person steps are the approval gates of the design.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#flowevidence
