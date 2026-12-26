# An audit of record

A grid someone filled in alone is a working note. A level that a gate will read needs the rules below. You can prepare every part of this; you take none of the five roles.

## Five roles, five names

| Role | Who | What they do |
| --- | --- | --- |
| Rail owner, one for each rail | On the delivery team | Proposes each grade in the column and produces the artefact behind it |
| Challenger, one for each rail | Outside the team | Grades the same column independently and asks for the artefact |
| Sign-off approver | The accountable owner of the capability | Signs each rail's level, not only the total |
| Facilitator | Not on the delivery team | Runs the session, keeps time and holds the ten-minute rule |
| Re-audit owner | Named on the sheet | Watches the triggers below and calls the next session |

Ask a week before for: the entry-point list, the baseline and its method, every manifest in scope, the pipeline history for the last three releases, the runbooks and the decision record. A grade nobody can be shown the artefact for is a 2 at most. If these cannot be produced, "not ready to audit" is the outcome: record it, read the level as L1 and set the date.

## Four rules that keep the grades honest

1. **Two graders for each rail.** Where they differ, the lower grade stands until the artefact is produced, inside ten minutes. A 3 that cannot be shown in ten minutes is a 2. Record the disagreement in their words.
2. **Every 3 or 4 names its artefact** and its date: a link, a build number, a record id. No artefact, no grade.
3. **Every change of grade is dated and reasoned:** old grade, new grade, date, reason, who agreed, and the version of the sheet. A grid that only ever moves up is the first to sample.
4. **A level is sampled before a gate reads it.** Someone outside the team re-checks a sample of the cells graded 3 or 4, and picks it in three steps:
   - First, any such cell that guards an action which cannot be undone, and any that has risen since the last audit.
   - Second, one cell drawn at random from every rail that has a 3 or 4 and is not yet in the sample.
   - Third, more drawn at random until there are at least five.
   - That is five to seven cells on most grids. Seven rails can each need one, so five is the least and never the most. The first step alone can take it past seven; then every cell it names is re-checked.
   - Fewer than five cells at 3 or 4: re-check all of them. None: the level cannot read above L3.
   - One failure re-grades that whole rail, all seven cells. Rails whose sampled cells held are left alone.

Write the list of sampled cells in `.adlc/audit/<date>.md` beside the date and the re-checker's name.

## After the level is read

- One sheet for one capability on one path. An estate on two paths gets two sheets.
- The capability runs at the rung its level allows. The sign-off approver decides between running lower and waiting.
- Each first move leaves the session with one owner and a date. It is closed by the artefact that raises the cell, shown to the challenger, and not by its date passing.
- The way back is narrow: re-grade only the rails that hold the weakest cells, with both graders.

## Re-audit when

| Trigger | How much to re-grade |
| --- | --- |
| A model or provider swap, or a change to the prompt, retrieval or tool set behind a graded cell | Evaluation, Security and Cost, from Build to Operate |
| A change of path, a new entry point or a new side effect | Ground and Design on every rail |
| A raised action tier or target rung | The whole grid |
| A severity-1 or severity-2 incident | Reliability always, and every rail the review names |
| A quarter has passed in operation | The whole grid, with the sampling rule |

Set the next date before the session ends.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/#grade
