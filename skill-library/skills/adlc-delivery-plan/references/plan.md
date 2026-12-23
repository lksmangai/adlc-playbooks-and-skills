# The plan

## plan.json

```json
{"title": "Delivery plan - phase view",
 "range": ["2027-01-01", "2027-06-30"],
 "phases": [
   {"n": "1.0", "name": "Discovery and Design", "tasks": [
     {"name": "Process Walkthroughs", "start": "2027-01-04", "end": "2027-01-22", "type": "discovery"}]}],
 "milestones": [{"id": "M1", "name": "Design signed", "date": "2027-01-29"}]}
```

Work types and their default colours: `discovery`, `data` (collection, preparation, training), `build`, `test` (evaluation, acceptance), `parallel` (parallel run against the old way), `deploy` (go-live, handover). The profile's house style may replace the colours; it may not reuse one colour for two kinds.

Task names are noun phrases in title case. Keep the phase numbering the way the document numbers it.

## What a plan for an agentic capability shows

| It must show | Because |
| --- | --- |
| The evaluation set approved before the first evaluation | The answer key is gate 7, and it comes before stage 08 |
| Control tests and the wiring audit before go-live | A control nobody has watched block is not evidence |
| A parallel or shadow run with its exit criteria | Shadow ends in a decision, not in a date |
| Each binding gate as a milestone, with its accountable role | A gate is also a queue; the plan shows the wait |
| Autonomy steps as separate milestones after go-live | A rung is earned on live evidence, not scheduled |
| The handover and the exit rehearsal | Transfer is tested before it is needed |

Parallel work is work in progress, not capacity: every parallel task ends in a diff or a document a person must review. Do not shorten a plan by widening it past what the reviewers can absorb.

## The period table

One table per phase.

| Period | Build target | What the customer sees at the end of it |
| --- | --- | --- |
| Weeks 1-2 | Connecting to the system of record and the monitored inbox | A piece of work arriving by either route is picked up automatically - shown live |

The third column is a demonstration the customer can watch. It is never an internal task.

## Checks

- Every bar starts and ends on its dates; three are spot-checked.
- Every milestone date matches its source.
- No bar runs outside the range; no month label is cut off.
- Phase numbers and names match the document's text.
- The readiness table for retiring the old way uses the same weeks.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#sizing

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#readers
