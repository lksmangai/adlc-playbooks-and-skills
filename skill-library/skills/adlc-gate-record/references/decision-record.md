# The gate decision record

One record per gate, whatever the outcome. Write it to `.adlc/gates/<gate>-<date>.md`, then set the state.

```
# Gate decision - [gate n, name] - [capability] - [date]
Decision               : approve | approve with conditions | reject | defer
Accountable            : [one name]        Consulted : [names]
Evidence read          : [artefact, version, date - list it, do not summarise]
Conditions             : [each with an owner and a date, or "none"]
What I could not verify: [explicit. An empty line here is a warning sign.]
Reversal               : [what would make us revisit this decision]
Time in queue          : [raised] -> [decided] = [days]
```

## Mapping to state

| Decision | `gate.py set` |
| --- | --- |
| approve | `--status passed --blocking 0` |
| approve with conditions | `--status open --blocking <number of conditions>` until each is closed |
| reject, defer | `--status open` |

For a review gate, `--blocking` is the count of findings at the top two severities. `passed` requires zero.

Fill the record from what the accountable person said. Do not draft their reasoning for them; ask.

Go deeper: https://agentic-ai-engineering-playbook.netlify.app/#gates
