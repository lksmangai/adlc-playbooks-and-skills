---
name: adlc-measure
description: "Define, defend or review a number about agentic delivery: write a metric card, find the paired metric, send a measurement-break notice, set a baseline, check what the team says outside against its evidence, or find where delivery spend leaks. Covers metric card, paired metric, harness metrics, waiver count, gate bypass, rework rate, overturn rate, time to containment, baseline, straight-through processing, cost per completed case, measurement break, re-baseline, spend leaks, unit economics, margin floor, cost by size class S/M/L, claims register, claims.py, 'can we say this on our website', 'is this metric safe'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.3.0"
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
5. **A figure or a compliance statement used outside the team: a website, a proposal, a slide, a security questionnaire; "can we say this?"; two documents that disagree**
   - Load: `references/claims-register.md`
   - Run `python3 scripts/claims.py check`; `python3 scripts/claims.py quote <id>` prints one claim to paste
6. **"Is this capability worth running?" / price against cost, margin per case**
   - Load: `references/unit-economics.md`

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
