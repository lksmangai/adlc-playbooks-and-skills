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

## A decision covers what it was shown

A person approved the evidence as it stood on the day. If the evidence is edited afterwards, the record still says passed, and it no longer describes anything anyone approved.

- `gate.py set` stores a digest of the evidence file. Before relying on a passed gate, run `gate.py verify <gate>`. Exit 2 means the evidence changed or is missing.
- When it has changed, do not judge whether the change "counts". Tell the accountable person what changed and ask for the decision again. Record the new decision with `set`; the earlier one stays in the history.
- Do not restore the old file to make `verify` pass.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates
