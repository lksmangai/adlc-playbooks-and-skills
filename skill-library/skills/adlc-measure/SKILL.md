---
name: adlc-measure
description: "Define, defend or review a number about agentic delivery: write a metric card, find the paired metric, send a measurement-break notice, set a baseline, or find where delivery spend leaks. Covers metric card, paired metric, harness metrics, waiver count, gate bypass, rework rate, overturn rate, time to containment, baseline, straight-through processing, cost per completed case, measurement break, re-baseline, spend leaks, cost by size class S/M/L, 'is this metric safe'."
license: MIT
metadata:
  version: "2.1.0"
---

# Measure

Defines and checks numbers. It does not read production dashboards for an incident (**adlc-operate**) or grade readiness (**adlc-readiness-audit**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Define a metric, or review one on a slide or dashboard**
   - Load: `references/metric-card.md`
2. **"Where is the AI spend going?" / cost of the build pipeline**
   - Load: `references/spend-leaks.md`
3. **"Is the process holding?" / waivers, overrides, rework, overturned decisions, time to containment**
   - Load: `references/harness-metrics.md`
   - "Are we faster with AI?", review queues, or cost per accepted outcome: load `references/delivery-with-agents.md`
4. **A series changed because the model, prompt, harness or instrumentation changed**
   - Load: `references/metric-card.md` (section: notices)

## Procedure for any reported number

1. Find or write its card. No card, no claim.
2. Name its pair - the number that moves the other way when the first is gamed. If the pair is not reported beside it, the report is incomplete.
3. State the denominator and what it excludes. Failed and abandoned cases stay in.
4. State the source events. A number assembled by hand afterwards is not a measurement.
5. Check for a break event in the window: a model, prompt, retrieval, harness, golden-set or routing change. Annotate it.
6. State the sample size and whether the movement is larger than noise.

## Rules

None of these is negotiable.

- Measure the system and teams, never individuals. Refuse any per-person cut.
- Each team against its own history, never ranked - not on one number and not on several combined.
- A safety gate overrides every target.
- Never build a composite score from the pairs.
- Never invent a figure. A missing baseline is reported as missing.
