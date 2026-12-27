---
name: adlc-human-loop
description: "Design or review the places where people meet a capability, once it is decided that a person is involved: how work arrives, the review queue, the screen a person approves from, and what each role is shown. Covers intake, trigger, inbox, mailbox, webhook, 'how does work reach the agent', review queue, needs review, work queue, approval screen, approval surface, human in the loop, HITL, human on the loop, HOTL, oversight mode, sampled review, exception monitoring, exception contract, standing instructions, suppression list, stop control, who sees what, role-based navigation, disclosure, attention list, 'only when it needs a person'."
license: MIT
metadata:
  version: "2.3.0"
---

# The human loop

Covers the four places a person touches a running capability, and which kind of oversight each one is. It does not decide whether an action needs approval at all (use **adlc-architecture-review**), declare the gate in the manifest (use **adlc-pod-manifest**) or prove the gate refuses (use **adlc-control-test**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **"How does work reach it?" / a trigger, an inbox, a webhook, a task from another system**
   - Load: `references/intake.md`
2. **A review queue, "needs review", how paused work is shown and ordered**
   - Load: `references/review-queue.md`
3. **The screen or message a person approves or rejects from**
   - Load: `references/approval-surface.md`
4. **What each role sees; navigation; "this is too technical for the people who use it"**
   - Load: `references/disclosure.md`
5. **In the loop or on the loop; "do they approve each one or review a sample?"; exception monitoring**
   - Load: `references/oversight-mode.md`
6. **What happens to the cases it cannot finish: the exception contract, batch outcomes, deadlines set outside, standing instructions, "never contact" lists**
   - Load: `references/exceptions.md`

## Procedure

1. Read the process flow and the manifest for the capability. Every approval step in the flow and every gate in the manifest must appear on a surface a person actually uses.
2. For each door, each queue and each approval, write down who the person is, what they know, and what they are in the middle of when it reaches them.
3. Check the design against the reference for that surface. Cite `path:line` where a surface exists in code; mark the rest as intention.
4. Run the reference's checks with a person who has not seen the design, and record what they did.
5. Write the record to `.adlc/reviews/human-loop-<date>.md` using `references/review-record.md`: the surface, the rule it breaks, the evidence, and whether it weakens a control.

## Rules

- A surface is part of the control it serves. A gate nobody can read is a gate that approves.
- A capability that starts only when somebody presses a button is a demonstration. Name the doors work really arrives through.
- Nothing that arrives is dropped unrecorded. Store it, then decide what to do with it.
- Quiet when it works. A person's attention is spent only where a person is needed.
- The words are the user's: the account, the deadline, the amount. Never the model, the node or the internal timer.
