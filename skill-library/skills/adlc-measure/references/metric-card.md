# The metric card

The card, not the slide, is the contract.

```
Metric              : [name]
Definition          : [one sentence, including what counts as the end state]
Formula             : [numerator] / [denominator - say what stays in]
Source events       : [event names emitted by the system]
Unit and grain      : [unit, per what, rolling window]
Owner               : [role; independent of the build for quality numbers]
Tier and confidence : [who is shown it; High | Medium | Low and why]
Paired metric       : [the number that moves the other way]
Known distortions   : [how it gets gamed or mis-recorded]
Re-baseline trigger : [which change makes the series non-comparable]
Baseline            : [value, n, method, date, signed by]
```

## Five dimensions - none is read alone

Outcome, Flow, Autonomy, Quality and Safety, Economics.

## The pairs to add first

| Reported | How it gets gamed | Its pair | Read together |
| --- | --- | --- | --- |
| Delivery throughput | Work is sliced finer | Realised value, and the size distribution | A rising count with flat value is slicing |
| Straight-through processing | Hard cases are quietly not attempted | Not-completed rate and abstention mix by reason | STP / (STP + abstained + abandoned) |
| Cost per case | A cheaper model is adopted on a cost slide | Quality on the same slice, same period | Both from one evaluation slice or neither means anything |
| Approvals per week | Volume rises while depth falls | Unrevised approval rate | Rubber stamps are not oversight |
| Incident count | Reclassified as expected behaviour | Time to detect, and repeat signatures | A stable count with rising repeats is re-learning |

## Notices

| Notice | Sent when | Says |
| --- | --- | --- |
| Measurement break | A series stops being comparable to itself | What broke, metrics affected, window and severity, what is still valid, what is being done |
| Correction | A published figure was wrong | Old value, new value, cause. Never a silent replacement |
| Re-baseline | A re-baseline trigger fired | The event, the old and new baseline, the date comparisons restart |

Break events: a model swap, a prompt edit, a harness or framework version, a tool-definition change, a change to sub-agent structure, a retrieval-corpus or context-strategy change, a golden-set version, a routing-policy change.

## The break-even rate

When the agent cannot finish a case, the attempt is still paid for, then the person, then the hand-over between them.

`cost per case = attempt + (1 - r) x (person + hand-over)` and `break-even r = (attempt + hand-over) / (person + hand-over)`

- `r` is the share of cases finished and later verified right, not the share closed. Its pair is the reopen rate.
- Measure the hand-over: time a sample of escalated cases against cases that came to a person first.
- Put cost per escalated case on its own line, and the break-even rate beside the actual rate.

## Four words for a saving

Label every benefit figure with the step it has reached, and never add figures from different steps.

| Step | What shows it | Who can say it is true |
| --- | --- | --- |
| 1 Time saved | Timed cases before and after, built the same way | The team lead |
| 2 Capacity released | The same people and volume, fewer hours booked to that work | The line manager |
| 3 Capacity redeployed | A named destination and what it produced | The manager who received it |
| 4 Realised | A budget line that changed, or an outcome the business owner signs | The budget holder |

A figure with no evidence for its step moves down to the last step it can show.

## Energy and carbon

- A provider's per-prompt figure is a median for its own product and is not your figure. Published figures differ in what they count.
- Measure calls and tokens per completed case, by model tier, from the same run records as cost per case.
- Convert with the provider's own factor where one is published; state the factor and what it covers.
- Report an estimate with its method, never a measurement. Its pair is cost per completed case.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#cards

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#estimates
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#energy
