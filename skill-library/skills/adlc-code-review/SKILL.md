---
name: adlc-code-review
description: "Review a change, a pull request or a phase of work through five separate lenses and report evidence-backed findings with a severity that decides the gate. Covers code review, PR review, phase review, review lenses, silent failure, severity S1-S4, findings with file:line, 'is this ready to merge', review report in .adlc/reviews/. Also a review you received: 'address the review comments', reply to a reviewer."
license: MIT
metadata:
  version: "2.4.0"
---

# Code review

Reads a change that works. For a change that misbehaves use **adlc-debug**. For "does this control run" use **adlc-wiring-audit**. The review produces findings; the merge decision is a person's (gate 3).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Review a diff, a pull request or a phase**
   - Load: `references/lenses.md`, then `references/report.md`
2. **A design decision or a trade-off, not a diff**
   - Load: `references/lenses.md` (section: positions)
3. **Comments have come back on a change: "address the review", "the reviewer says..."**
   - Load: `references/answering-a-review.md`

## Procedure

1. Establish the change set: `git diff <base>...HEAD --stat`. Read the requirement, the ADR and the plan it claims to implement - not the author's reasoning.
2. Read `.adlc/decisions.md` rows marked `approved_by: agent` for this change **before** the diff. Each is something nobody decided.
3. Make five passes, one lens each. In a pass, report only against that lens's question.
4. Every finding: `path:line`, the lens, what is wrong, why it matters, severity. No location, no finding.
5. Check the change against the profile: each rule under *Rules that must not break*, each item under *Done means*, and the dependency rule (a new third-party import is declared in the same change).
6. Check the contract was not edited by the change: tests, golden sets, baselines, thresholds, hook and skill configuration. Any such edit is S1 until its owner signs.
7. Write `.adlc/reviews/<scope>-<date>.md` and state the counts. If asked to record the gate, hand the counts to **adlc-gate-record** as `--blocking <S1+S2>`.

## Rules

- You do not approve or block a merge. You report.
- Do not review a change you wrote in this session as if independent. Say so.
- A review comment is a claim, whoever made it. Check it against the code before acting on it or refusing it.
- Praise is not a finding. Leave it out.
