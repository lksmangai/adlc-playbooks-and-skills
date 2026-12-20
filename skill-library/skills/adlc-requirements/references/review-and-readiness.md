# Review, readiness and change

## Reviewing

Report findings; do not edit. Review twice: as a domain expert and as a solution architect. Group by:

1. Incorrect statements.
2. Material omissions: the thirteen themes; absence against failure; the quiet failures; prohibitions without a must-not-happen scenario; unregistered numbers; missing joins.
3. Traceability gaps - from `trace.py`, not from reading.
4. Status claims without evidence.
5. The readiness score.

Cite section and identifier for each finding, and say what would fix it.

## Build-readiness score

| Dimension | Weight |
| --- | --- |
| Requirements can be failed; non-functional targets measurable or marked not assessed | 20 |
| Traceability in both directions, generated, no gaps | 20 |
| Architecture decisions resolved | 15 |
| Status verified or marked unverified | 15 |
| Scenario coverage: every class used or not applicable; one must-not-happen per prohibition | 15 |
| Every number in the parameter register | 10 |
| Companion artefacts in step | 5 |

Issue for build at 90 or above. Any pending decision topic caps the score at 85. Record the score, and how each dimension was scored, in document control. The score supports gate 1; it does not decide it.

## Before issue

1. Run the reviewer's checklist and record every answer.
2. Run `trace.py`; zero gaps.
3. Remove template guidance and placeholders.
4. Render it and look at every page; the contents match.
5. Tell the owner what else must change: every document that cites this one or is cited by it.

## Changing an issued document

- No "new", "added", "updated" or "revised" markers in the body. It reads as if it was always there. The change is recorded in the revision history and the change-control section only.
- Consolidating drafts: write an independent document on the template, merge what the drafts had that it missed, and never cite the drafts in it.
- An issued document keeps its numbering unless deliberately restructured; a restructure records the old-to-new section map.
- Corrections found by checking the code are recorded with the prior wording quoted.
- Adding a document to a set: update the set's index and its totals, and every register the set keeps, losing no existing content.
- A change to a signed baseline goes through **adlc-frame-brief** (change impact note) and gate 4.

## The template itself

A controlled artefact: a row in its revision history, a version bump everywhere the version appears, and no renumbering of appendix letters, identifiers or figures.

Go deeper: https://agentic-ai-engineering-playbook.netlify.app/#failable
