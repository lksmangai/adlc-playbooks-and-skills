# The human-loop review record

Write one per review to `.adlc/reviews/human-loop-<date>.md`. Keep it to what was looked at and what a person did.

```
# Human-loop review - <capability> - <date>

Reviewed by:      <name>           Surfaces reviewed: <doors | queue | approval | role views>
Sources:          <flow, manifest and code paths read, each with path:line>

## Findings
| # | Surface | Rule it breaks | Evidence (path:line, or what the person did) | Weakens a control? | Severity |
| - | ------- | -------------- | -------------------------------------------- | ------------------ | -------- |

## Checks run with a person
| Check | Who (role, not name) | What they did | Time taken | Result |
| ----- | -------------------- | ------------- | ---------- | ------ |

## Counts
Arrivals / runs / ignored / failed for the day checked:   <n> / <n> / <n> / <n>     (cmd: ...)
Decisions per reviewer per hour at expected volume:       <n>                       (measured | assumed, range)

## Not checked
<each surface or check that was not run, and why>

## Least sure of
<the finding a second reviewer should look at first>
```

Rules for filling it in:

- A row in *Findings* without evidence is removed, not softened.
- *Checks run with a person* records what the person did, not what the designer expected. "Approved it without opening the evidence" is a result.
- A count carries the command that produced it, or is marked assumed with a range.
- An empty *Not checked* section means everything in the references was run. Say so only if it is true.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#reviewqueue
