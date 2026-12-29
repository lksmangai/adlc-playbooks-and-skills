---
name: adlc-readiness-audit
description: "Grade an agentic capability on the seven-stage by seven-rail readiness grid, read a grid code, find the rail that caps autonomy and name the first move. Covers readiness audit, 49 cells, grade 0-4 absent/declared/wired/evidenced/self-verifying, ADLC1- grid code, grid.py, level L1-L5, rung A1-A5, 'can we raise autonomy', the cap, which controls apply, not applicable, calibration examples."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.4.0"
---

# Readiness audit

Grades; it does not fix. After naming the capping rail it hands off to the skill that owns the fix.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **A grid code is given, or "what level are we?"**
   - Run `python3 scripts/grid.py <code> [--rung A<n>]`
2. **Grade a cell, a rail or the whole grid**
   - Load: `references/grading.md`
3. **"Can we move to A<n>?"**
   - Run `grid.py` with `--rung`, then load `references/cap.md`
4. **An audit a gate will read: who grades, who challenges, the sample, when to audit again**
   - Load: `references/audit-of-record.md`
5. **One control followed across the set: where it is enforced, proved and watched; "does this capability meet the standard"**
   - Load: `references/control-register.md`
6. **"Does this control apply to us?" / not applicable, a profile by risk, a low-risk capability**
   - Load: `references/applicability.md`
7. **Two graders disagree; a borderline grade; preparing graders for a first audit**
   - Load: `references/calibration.md`

## Procedure for grading

1. Take one rail at a time, down its seven stages.
2. For each cell ask to be shown the evidence. Grade what you were shown, not what was described.
3. Record each grade with its evidence as `path:line`, a build link or a dated record, in `.adlc/audit/<date>.md`.
4. Produce the grid code and run `grid.py`.
5. Report: system level, the capping rail and stage, the autonomy ceiling, the first move.

## Rules

- Nothing averages. A rail is its weakest stage; the system is its weakest rail.
- An ungraded cell reads as absent.
- "It runs and has tests" is a 2. A 3 needs the failing run as well as the passing one.
- A gate graded from the end that writes it is a 1. Grade from the stage it is meant to stop.
- Never grade your own work in the same session that produced it. Say so and ask for a second grader.
