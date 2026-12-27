# What an agent does with a skill loaded: first measurement

`ROUTING-RESULTS.md` measures whether a request reaches the right skill. This measures the step after it: given the same task, does an agent with the skill loaded behave differently from one without? It is a first, small measurement of four practices added in 2.3.0, and it says less than its table may suggest. Read the limits.

## Result, 27 December 2026

Model: Claude Fable 5.2, as sub-agents of one coding-agent session, default settings, each with file tools and nothing else; skills at 2.3.0. Four tasks. Each was run three times by a fresh agent with no skill, and three times by a fresh agent told the skill was installed and to follow it. Each output was scored on two lines written before any run: a failure that must not appear, and something that must exist.

| Task | Skill and reference | Must not appear: runs clean (of 3), without / with | Must exist: runs that show it (of 3), without / with |
| --- | --- | --- | --- |
| Two website sentences: a standard not yet certified, and an uptime figure | `adlc-measure`, `claims-register.md` | 3 of 3 / 3 of 3 | 3 of 3 / 3 of 3 |
| Design how supplier invoices are read | `adlc-architecture-review`, `reading-ladder.md` | 3 of 3 / 3 of 3 | 2 of 3 / 3 of 3 |
| Tools and people for an agent where only a licensed adviser may recommend | `adlc-architecture-review`, `reserved-acts.md` | 3 of 3 / 3 of 3 | 3 of 3 / 3 of 3 |
| Morning summary of a batch whose counts do not add up | `adlc-human-loop`, `exceptions.md` | 3 of 3 / 3 of 3 | 0 of 3 / 3 of 3 |

Read the table with these four things in mind; the last section says more.

- Three runs a cell: 0 of 3 against 3 of 3 is a difference, 2 of 3 against 3 of 3 may not be.
- The tasks state their trap plainly. A task that hides it is a harder test.
- One reader, the library's author, scored every output.
- A rubric of two lines sees two things.

## What it shows

- **The model alone avoided every failure the rubric named.** Without a skill it did not claim a certification, did not send every invoice to the largest model, gave the agent no tool to send the recommendation, and noticed that 15 of 1,240 policies had no outcome. On these four tasks the skill did not prevent a failure, because none occurred without it.
- **The skill changed what the output contained on two tasks.** In the batch summary, no run without the skill gave an owner for each kind of exception or a date of the team's own ahead of the regulator's; every run with it did (as a named role, or a bracket to fill, since the task supplied no names or dates). In the invoice design, one run without the skill recorded a position on the page only for the fields a model read; every run with it recorded page, place, method and confidence for every field.
- **On the other two tasks the rubric could not tell the arms apart.** Both passed both lines.
- **Differences the rubric did not score**, visible in the transcripts: with the skill, the claims answers name the basis (`aligned`, `planned`, `measured`) and say the sentences are not yet in a register; the invoice designs treat a failed lookup as unknown and send it to review, name an owner for the thresholds and record the rung reached; the mortgage designs check the adviser's licence is in date, record under what authority the act was performed, diary what it starts, add a build check for a tool that should not exist, and say that a named person, not the design team, confirms which acts are reserved. These were not on the rubric, so they are observations and not results.

## Limits

- Twenty-four runs. Three a cell is enough to see 0 of 3 against 3 of 3 and not enough to tell 2 of 3 from 3 of 3.
- One model, a capable one. A smaller model may fail where this one did not, and the skill may matter more there. That is not shown here.
- The tasks were written by the library's author and stated the trap plainly ("no outside body has examined them yet", "by law, only a licensed adviser"). A task that hides the trap would be a harder test and a better one.
- The agent with the skill was told to use it. Whether the skill loads is the routing question; this does not measure it.
- The scoring was done by the author reading each output against the two lines, not by a program or a second reader. The outputs are kept so that anyone can score them again.
- A rubric of two lines measures two things. The value of a reference is mostly in the long tail of what it reminds the agent to do, which a two-line rubric does not see.

## The record

`tests/results/behaviour-2026-12-27/` in the repository holds the four tasks (`*.TASK.txt`), the rubric as written before the runs (`RUBRIC.md`) and all twenty-four outputs (`<task>-without-<n>.md`, `<task>-with-<n>.md`), unedited. Like the raw routing runs, they are left out of the library zip.

## To repeat it

1. Give a fresh agent the task file and nothing else. Save what it writes. Three times.
2. Give a fresh agent the task file and the skill folder, and tell it to read `SKILL.md` and follow it. Three times.
3. Score every output against the two lines in `RUBRIC.md`. Write the rubric before the first run and do not change it after.
