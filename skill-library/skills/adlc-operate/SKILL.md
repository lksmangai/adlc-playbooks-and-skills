---
name: adlc-operate
description: "Operate a live agentic capability: plan and judge a model or provider swap, review the compensation left over from an older model, write an incident record, and check the run record and objectives. Covers model swap, swap rehearsal, model retirement, T-60/T-30/T-7 watch card, incident record, severity, run record, end_state, fallback, compensation review, fleet register."
---

# Operate

For a capability that is live. Build-time faults go to **adlc-debug**; defining a metric goes to **adlc-measure**. This skill prepares records and checks; severity, rollback and rung decisions are people's.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **A model version is changing, retiring, or behaving differently**
   - Load: `references/model-swap.md`
2. **Something went wrong in production**
   - Load: `references/incident.md`
3. **"What should the run record hold?" / objectives / first queries**
   - Load: `references/run-record.md`

## Rules

- Never propose relaxing a control because a model is stronger. Compensation may be re-opened; the approval gate, the allow-list, budget ceilings and validators may not.
- A fallback never crosses a data-classification or residency boundary.
- Rollback restores the version, not the world. List the effects that already landed.
- Do not run commands against production. Prepare them and show them.
- Severity is the effect that landed, not the size of the error.
