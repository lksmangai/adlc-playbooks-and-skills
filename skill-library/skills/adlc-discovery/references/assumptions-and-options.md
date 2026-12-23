# Assumptions, options and the success measure

## Assumptions

An assumption is something that must be true for the plan to work and has not been checked. Every weakly graded answer is one. Find the unspoken ones with a pre-mortem: "it is a year from now and this has failed badly - write down why."

Each entry in `assumptions`:

```json
{"text": "a model can read scanned schedules from the two largest carriers",
 "kind": "feasibility", "decides": true, "evidence": "said",
 "test": "50 scanned schedules, every limit and excess compared by hand",
 "passes_if": "45 or more of 50 fully correct",
 "stop_line": "fewer than 45: the scan path is not built",
 "written_on": "2027-03-09", "result": "not_run"}
```

- `kind`: value, use, feasibility, viability or duty.
- `decides`: `true` when being wrong would change the decision, `false` when it would only change the plan.
- `evidence`: one of the five grades.

Only an entry with `decides: true` and evidence of `assumed` or `said` needs action. It needs either a test with `passes_if` and `stop_line`, or a named `owner` and a `due` date.

**Write `passes_if` and `stop_line` before the test is run**, and record the date in `written_on`. A line written after the result describes the result.

`result` is `passed`, `failed` or `not_run`. `failed` means the stop line was reached: report it, and do not soften it. `not_run` is a gap. It is not a pass.

## Options

`options` holds at least three, each with the same four numbers in the same unit: `gain` on the success measure, cost to `build`, cost to `run` each month including the people who review the output, and cost to `stop`.

| `kind` | What it is |
|---|---|
| `do_nothing` | Carry on as today for a year. Required |
| `no_ai` | A process change, a rule or a script. Required |
| `buy` | A product, or a feature of a system already owned |
| `build` | An agent, for the part of the work that suits one |

Walk down this list and stop at the first line that solves the problem: stop doing it, fix the process, a rule or script, one model call inside a fixed flow, an agent. Mark every action that cannot be undone, and say who approves it.

Estimate from what comparable work actually took. Give a range and what would move it.

## The success measure

`measure` has seven fields, all filled before the decision.

| Field | What it holds |
|---|---|
| `measure` | One number the sponsor would recognise as the point of the work. The outcome, not the activity |
| `today` | The baseline value |
| `method` | How the baseline was taken: sample, dates, who |
| `target` | The value that would make the work worth it |
| `date` | When it will be measured again, by the same method |
| `owner` | One named person who will report it, whatever it shows |
| `paired` | The number that must not get worse while this one improves |

Refuse a measure with no baseline. Use **adlc-measure** for the full metric card.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#assumptions
