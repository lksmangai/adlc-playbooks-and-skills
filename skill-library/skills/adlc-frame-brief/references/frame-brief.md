# The frame brief

One page. Produced before stage 01. Read at gate 1 (requirement baseline).

## Three shapes - decide first

| If the task is | Build | Then |
| --- | --- | --- |
| A known input in a known format, steps decided in advance | Deterministic code: a parser, a rules table, a scheduled job | No agent. Stop here |
| Classifying or extracting from unstructured input, with a fixed next step | One model call behind a validator | A Pod with one step and no tools |
| The path to done varies and tools must be chosen at run time | An agent | The full control set applies |

Agency has a standing price: a post-condition gate, a spend ceiling on the execution path, a taint surface, an eval set run more than once, an approver, an audit row, and an owner for each. Write down the simpler shape that was rejected, and why, in one line.

## Template

```
# Frame brief - [capability] - v0.1
Owner (accountable)   : [one name, business side]
Sponsor               : [one name, holds the budget]
Eligible population   : [who or what, and how many per month]   <- the denominator
The hurt              : [what it costs today: time, error, money or risk]
Outcome and target    : [metric] from [today's number, source] to [target] by [date]
Why an agent          : [one paragraph. If a rule or a form would do, stop here.]
Shape rejected        : [deterministic | single call] because [reason]
What we will NOT do   : [exclusions]
Stop criteria         : [what would make us stop, written while nobody is invested]
Fail-open or closed   : [per action class, with the reason]
Rails touched         : [which of the seven are non-trivial here]
Gate owners           : [gates 1-9 as applicable, one name each]
First decision needed : [the thing that unblocks week one]
Open questions        : [every field left unknown]
```

## Review checklist

- One name in *Owner*. Two names is nobody.
- *Eligible population* is a count with a period, not "all claims".
- *Outcome and target* names the system of record the number comes from.
- *What we will NOT do* is not empty.
- *Stop criteria* could actually be observed.
- Each irreversible, financial, binding or externally sent action class is listed under *Fail-open or closed*.

Seven rails: evaluation and observability, security and guardrails, governance and oversight, cost and token economics, context and memory, value and outcome, reliability and recovery.

Go deeper: Engineering Playbook, lesson 01 and Appendix B - https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#templates
