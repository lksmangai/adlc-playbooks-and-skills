---
name: adlc-frame-brief
description: "Write or review the one-page frame brief that starts an agentic capability, decide whether the task needs an agent at all, or write a change impact note for a change request. Covers frame brief, capability map, value stream, 'which process should we automate first', as-is process, bottleneck, 'fix the process before automating it', business outcome first, eligible population, stop criteria, 'is an agent the right shape', change impact note, gate 1, gate 4."
license: MIT
metadata:
  version: "2.0.1"
---

# Frame brief

Covers what is written before stage 01 and what a change request owes. It does not run the discovery that decides whether to start at all (use **adlc-discovery**), design the solution (use **adlc-architecture-review**) or record the gate decision (use **adlc-gate-record**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **A new capability, an idea, "we want an agent that..."**
   - Load: `references/interview.md`, then `references/frame-brief.md`
   - Where nobody has yet asked which capability comes first, or whether the process is worth automating as it stands: `references/before-the-brief.md` first
2. **"Do we need an agent for this?"**
   - Load: `references/frame-brief.md` (section: three shapes)
3. **A change to something already baselined or live**
   - Load: `references/change-impact.md`

## Procedure

1. Read `.adlc/code-map.md` if it exists, for the systems of record involved, and `.adlc/discovery.json` if it exists: its answers arrive with a grade and a source, and the brief keeps both.
2. Interview first: one question at a time, each with the answer you would recommend, never asking what the code map or the documents already say. Then fill the template from what the person has said. Leave a field as `[unknown]` rather than inventing it, and list the unknowns at the end as questions.
3. Refuse to fill *Outcome and target* without today's number and its source. A target with no baseline is the commonest defect in a brief.
4. Write the result to `.adlc/frame/<capability>.md`.
5. State which gate reads it and who is accountable, by role if no name was given.

## Rules

- Write for the business owner: no file paths, no framework names.
- If a rule, a form or a single model call would do the job, say so and stop. Record the rejected shape in one line.
