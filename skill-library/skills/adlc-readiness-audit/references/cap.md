# Autonomy and the cap

| Rung | Human role | Highest action tier | Needs |
| --- | --- | --- | --- |
| A1 In-app assist | Does the work | suggest - no side effects declared | L1 |
| A2 Task automation | Triggers and checks | act_reversible, inside the one task triggered | L2 |
| A3 Supervised agent | Reviews at gates | act_reversible for compensable steps, approve for the rest | L3 |
| A4 Orchestrated agents | Handles exceptions | act_bounded, inside value, blast-radius and rate limits | L4 |
| A5 Under policy | Supervises | autonomous, only for idempotent reads or fully compensable work | L5 |

## Rules

- The rung may not exceed the overall level, and the level is the lowest of the seven rails.
- From A2 upward, any irreversible, financial, binding or externally sent action stays at `approve`.
- The agent never raises its own rung. A rung change is gate 9, decided by the business sponsor. A step down is the one change that does not wait for the gate: it is taken at once and recorded there afterwards.
- Step up on live evidence. Step down at once on a severe event: a Sev-1 moves the capability down one rung the same day.
- A stronger model is not evidence for a higher rung.

## Answering "can we move to A<n>?"

1. `grid.py <code> --rung A<n>`.
2. Exit 2: name the capping rail and stage, and the first move. The answer is no.
3. Exit 0: the cap allows it. Say that the decision is still gate 9, and list what the sponsor should be shown: the grid with evidence, the period of clean live running, and the override and escalation numbers from **adlc-measure**.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/#aftergrade
