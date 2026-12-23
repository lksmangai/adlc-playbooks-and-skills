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

Take figures from the harness's own usage export or the provider's usage report. Do not estimate token counts from file sizes and present them as measured.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#leaks
