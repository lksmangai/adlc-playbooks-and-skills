# Writing tasks.json

```json
{
  "hub_files": ["src/core/types.py"],
  "tasks": [
    {"id": "T1", "deps": [], "writes": ["api/quote.py"], "reads": ["src/core/types.py"], "size": "M"},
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

Go deeper: https://agentic-ai-dev-playbook.netlify.app/#waves
