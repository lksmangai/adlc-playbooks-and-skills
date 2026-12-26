---
name: adlc-parallel-waves
description: "Split a task list across several code agents safely: extract dependencies and file writes, compute waves with a program, brief each sub-agent, validate its completion report and apply shared-record changes once. Covers parallel, fan-out, sub-agents, waves, waves.py plan, tasks.json, report_check.py, write-write conflict, hub file, completion report done|partial|failed."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.2.0"
---

# Parallel waves

Use when more than one agent will work a task list at once. Extract with judgement; schedule with the program. Never work the schedule out by reasoning.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Plan the fan-out**
   - Load: `references/extract.md`, then run `python3 scripts/waves.py plan .adlc/tasks.json`
2. **Brief sub-agents; handle their reports**
   - Load: `references/report.md`

## Procedure

1. Write `.adlc/tasks.json` per `references/extract.md`.
2. `python3 scripts/waves.py plan .adlc/tasks.json --max-width <N>`. An error means nothing is scheduled: show it to the person.
3. Show the plan and the reason each waiting task waits. Attended: wait for go-ahead.
4. Per wave: brief each sub-agent, collect reports, run `python3 scripts/report_check.py <report>` on each.
5. After the wave, the coordinating session alone applies reported changes to the coordinator-only files, once each.
6. Run the regression tests for everything the wave touched before the next wave.

## Rules

- `--max-width` is the number of diffs a person can review together, not the number of agents available. Default 3.
- Sub-agents do not spawn sub-agents.
- A failed task: write one line of diagnosis, retry once with it. A second failure is `needs_person`.
- A report is a claim. The verifier still runs the software.
