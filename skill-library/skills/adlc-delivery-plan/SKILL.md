---
name: adlc-delivery-plan
description: "Build or check a delivery plan: phases, tasks with dates, work types and milestones as a Gantt chart, plus the per-period table of what the customer sees. Covers delivery plan, sprint plan, Gantt chart, milestones, phase view, bi-weekly build table, gantt.py, plan.json, 'what the customer sees at the end of it'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.2.0"
---

# Delivery plan

Draws the plan from dates somebody agreed. It does not estimate: sizing the work is the Dev Playbook's formula, and a date nobody agreed is not drawn.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Draw or update the plan figure**
   - Load: `references/plan.md`; write `plan.json`; run `python3 scripts/gantt.py plan.json -o plan.svg`
2. **Write the per-period table**
   - Load: `references/plan.md` (section: the period table)

## Procedure

1. Collect, per phase: a number and name; per task: a name, start and end dates (ISO, inclusive) and a work type. Collect the milestones and the chart range.
2. Take every date from the agreement, the statement of work or the approved plan. Where one is missing, ask; never fill it.
3. Run `gantt.py`. Fix every problem it reports. Look at the chart.
4. Spot-check three bars against their dates and each milestone against its source.
5. Caption it, naming what each colour means.

## Rules

- One colour per kind of work, the same across every document, so readers learn them. Add a kind only for a new kind of work.
- More than about thirty rows: split into two figures. Do not shrink the type.
- The plan, the period tables and any readiness table use the same periods and dates.
- A plan that puts go-live before its gate evidence can exist is a finding: say so.
