# Seven places delivery spend leaks

Spend on the coding, review and test agents of the delivery pipeline. Each leak raises the cost of every task a little, so none shows in a cost-per-outcome figure.

| # | Leak | First number that shows it | Lever |
| --- | --- | --- | --- |
| 1 | Standing context: instruction file and code map loaded in full on every task | A small task costs close to a large one; context above about two-fifths of input | A short index; the map split by area; the stable part first so it caches |
| 2 | Repeated reads: each task re-reads the same large files | Input high against output, same paths in consecutive tasks | A summary passed between tasks |
| 3 | Prose where a structure would do | Output around twice what the size class expects | A schema for anything a program reads |
| 4 | A cache that never hits | Hit rate near nil while instructions have not changed | Order the prompt stable-first; read hit rate beside write volume |
| 5 | Review carries the repository | Review costs more than the build of the same change | Scope review to the diff and its blast radius |
| 6 | One session per small task | Sessions rising, tasks per session at one | Batch small tasks of one area |
| 7 | Untracked sessions | Invoice minus spend attributed to a task | Close this first: it hides the other six |

## How to report it

- Tag every task S, M or L when it is planned. Report cost per completed task by class.
- Record the model per task, not per session.
- Report leak share for the pipeline at team level. Never per person.
- Pair it: a falling leak share with a rising rework rate means context was cut below what the task needed.
- Every lever is a harness change, and a harness change is a break event. Annotate and re-baseline.

## Unit economics: worth, affordable, cost

A price or a business case for agent work is argued from three numbers. Ask all three of the same cases in the same period.

| Question | Answered from | Asked alone, it gives |
| --- | --- | --- |
| What is the work worth to the buyer? | The baseline: hours, error cost and delay before, on the cases in scope | A price the buyer cannot pay |
| What can the buyer afford? | Their budget for this work today, and who holds it | A price that loses money on every case |
| What does it cost to do? | Full cost for each completed case: inference, review time, evaluation, platform, support | A price with no relation to value |

- Inference cost grows with every unit of work and faster as cases get harder. Show a price only beside its cost at the volume and case mix it assumes.
- Write a margin floor before the first proposal. A price the buyer can afford that breaks the floor is a finding: narrow the eligible cases, change the rung so fewer need a person, or move work to a cheaper method.
- Review time is a cost. Count it at the rate cases really reach a person, from the run record.
- Re-run the three numbers at every break event and at each model swap.
- You prepare the numbers. A named person sets the price and the floor.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#uniteconomics

Take figures from the harness's own usage export or the provider's usage report. Do not estimate token counts from file sizes and present them as measured.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#leaks
