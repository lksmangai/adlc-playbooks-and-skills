---
name: adlc-operate
description: "Operate a live agentic capability: route a change to its release lane, plan and judge a model or provider swap, watch for drift, retire a capability, review the compensation left over from an older model, write an incident record, and check the run record and objectives. Covers release lane, prompt change, threshold or rule change, knowledge release, retrieval index, shadow, canary, rollback, drift, decommission, retire an agent, model swap, swap rehearsal, model retirement, watch card, incident record, severity, run record, end_state, fallback, compensation review, fleet register, an account or client leaves, restore, safe to resume."
license: MIT
metadata:
  version: "2.3.0"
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
4. **A prompt, threshold, rule, knowledge release, retrieval index or manifest is changing; "which lane?"; shadow or canary**
   - Load: `references/release-lanes.md`
5. **Behaviour moved and nothing was released; drift; "is the eval set still like production?"**
   - Load: `references/drift.md`
6. **Switch a capability off for good; decommission; an agent with no owner**
   - Load: `references/retire.md`
7. **A recovery plan, a restore, "is it safe to resume?", or "what should happen when X fails?"**
   - Load: `references/recovery.md`
8. **One customer, client or business unit leaves and the capability keeps running**
   - Load: `references/account-leaves.md`

## Rules

- Never propose relaxing a control because a model is stronger. Compensation may be re-opened; the approval gate, the allow-list, budget ceilings and validators may not.
- A fallback never crosses a data-classification or residency boundary.
- Rollback restores the version, not the world. List the effects that already landed.
- Do not run commands against production. Prepare them and show them.
- Severity is the effect that landed, not the size of the error.
