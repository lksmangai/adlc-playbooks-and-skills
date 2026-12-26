# Briefing a sub-agent, and its report

## The brief contains

- The task, its acceptance criteria, and the files it may write (its `writes` list, nothing else).
- The instruction file and the slice of `.adlc/code-map.md` for its area.
- "Do not edit coordinator-only files. Report what should change in them."
- "Do not spawn sub-agents."
- "End with exactly one JSON object matching the schema below."

## The report

```json
{
  "task_id": "T3",
  "status": "partial",
  "files_modified": ["src/tools/lookup.py"],
  "files_created": [],
  "tests": {"passed": 4, "total": 4},
  "criteria": [
    {"text": "Returns the top five matches", "met": true, "note": ""},
    {"text": "Handles a lookup timeout", "met": false, "note": "no timeout fixture in the test env"}
  ],
  "blockers": [],
  "decisions": [{"title": "Validate payloads at the adapter", "why": "untrusted input", "touches": "src/tools/lookup.py"}],
  "map_update": "tools: lookup gained a timeout parameter",
  "error": null
}
```

`status` is `done`, `partial` or `failed`. `decisions` lists only hard-to-reverse choices; routine work is `[]`.

## Handling it

| `report_check.py` exit | Meaning | Do |
| --- | --- | --- |
| 0 | done | Verify by running the software; mark the task done |
| 2 | partial (stated, or downgraded because a criterion is unmet or a test fails) | Keep the met work; open a follow-up task for each unmet criterion |
| 3 | failed | Diagnose in one line, retry once |
| 4 | invalid | Treat as failed. Do not repair or reinterpret the report |

After the wave, apply each report's `decisions` and `map_update` to the coordinator-only files once. Commit only where the profile allows it.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#waves
