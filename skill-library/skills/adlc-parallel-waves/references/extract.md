# Writing tasks.json

```json
{
  "hub_files": ["src/core/types.py"],
  "tasks": [
    {"id": "T1", "deps": [], "writes": ["api/quote.py"], "reads": ["src/core/types.py"], "size": "M", "reqs": ["FR-004"]},
    {"id": "T6", "deps": ["T1"], "writes": null, "reads": [], "size": "L"}
  ]
}
```

| Field | Rule |
| --- | --- |
| `id` | Unique. Ties are broken by id order, so the plan is repeatable |
| `deps` | Task ids that must be done first. A cycle is an error |
| `writes` | Every file the task will create or change. `null` if you cannot say - the task then runs alone |
| `reads` | Files it depends on reading but will not change |
| `reqs` | The requirement ids the task serves. The scheduler ignores it; **adlc-requirements** reads it to find a requirement no task serves |
| `size` | S, M or L. Recorded for cost by size class |
| `hub_files` | Files most of the codebase imports. Take the top entries by inbound references from `.adlc/code-map.md`. A task that edits one runs alone |

Do not guess `writes` to get a wider wave. An undeclared write is a conflict nobody could predict.

## What the scheduler does

| Rule | Effect |
| --- | --- |
| Dependency order | A task joins a wave only when its deps are done |
| Write against write | Two tasks writing one file never share a wave; the later id waits |
| Read against write | A task reading a file the wave writes waits, and the reverse |
| Unknown writes | Runs alone |
| Hub files | Runs alone, after ordinary ready tasks |
| One writer | `.adlc/tasks.json`, `.adlc/code-map.md`, `.adlc/decisions.md`, `.adlc/progress.md`, `AGENTS.md`, `CLAUDE.md` are coordinator-only |

## Worked example: two conflicts and a hub file

```json
{
  "hub_files": ["src/core/types.py"],
  "tasks": [
    {"id": "T1", "deps": [], "writes": ["api/quote.py"], "reads": [], "size": "M"},
    {"id": "T2", "deps": [], "writes": ["api/policy.py"], "reads": [], "size": "M"},
    {"id": "T3", "deps": [], "writes": ["api/quote.py", "tests/test_quote.py"], "reads": [], "size": "S"},
    {"id": "T4", "deps": [], "writes": ["docs/policy.md"], "reads": ["api/policy.py"], "size": "S"},
    {"id": "T5", "deps": [], "writes": ["src/core/types.py"], "reads": [], "size": "M"}
  ]
}
```

No task declares a dependency, so a reader might run all five at once. `waves.py plan` prints:

```
wave 1: T1, T2
wave 2: T3, T4
wave 3: T5
  T3 waits: writes api/quote.py with an earlier task
  T4 waits: reads api/policy.py which this wave writes
  T5 runs alone: edits a hub file
```

T1 and T3 both write `api/quote.py`: run together, the second to finish would overwrite the first. T4 would read `api/policy.py` half-written. T5 changes a file most of the codebase imports, so it runs when nothing else does. The resolution is the order, never a merge after the fact.

## A checkout for each sub-agent

Disjoint write sets stop two agents overwriting one file. They do not stop one agent's tests reading another's half-written change. Give each sub-agent in a wave its own checkout of the same commit (a git worktree, or a clone), on its own branch, and bring the results together when the wave ends: in task order, running the checks after each. Where separate checkouts are not possible, run the wave's tasks one after another and say that it was not parallel.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#waves
