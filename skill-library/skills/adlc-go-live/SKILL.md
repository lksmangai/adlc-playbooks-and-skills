---
name: adlc-go-live
description: "Prepare or review the go or no-go for a capability's first live use: a readiness checklist where every line points at evidence, a load and cost test at peak, the people who will review it trained, a route for saying a result is wrong, the capability's card, and the list of what it is made of. Covers go-live, go/no-go, launch readiness, production readiness review, load test, cost at peak, latency under load, rate limits, reviewer training, user feedback route, contest a result, system card, model card, AI bill of materials, component inventory."
license: MIT
metadata:
  version: "2.2.0"
---

# Go-live

Covers the last step before the first live case: the checklist that gate 5, go or no-go, is decided on. Is everything around the capability ready? It does not record the gate itself (use **adlc-gate-record**), run the shadow, canary and rollback (use **adlc-operate**), or build the answer key (use **adlc-eval-set**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Prepare or review the go or no-go**
   - Load: `references/readiness.md`
2. **Plan or judge a load and cost test**
   - Load: `references/load-and-cost.md`
3. **Reviewers, users and the people affected**
   - Load: `references/people.md`
4. **Write the capability's card or the list of what it is made of**
   - Load: `references/card-and-inventory.md`

## Procedure

1. Copy the checklist in `readiness.md` to `.adlc/go-live/<capability>.md`.
2. Fill each line with a pointer to evidence: a file, a run, a record, a date. Where there is none, write "not done" and who owns it. Do not write "yes" without a pointer.
3. Run or review the load and cost test, at the peak volume measured in discovery, with the budget ceiling switched on.
4. Confirm the four things that are not code: reviewers trained, a route to report a wrong result, the card, the inventory.
5. Confirm the stop control and the rollback were rehearsed, with dates.
6. Hand the checklist to the named owner. They say go or no-go. Record the decision with **adlc-gate-record**.
7. On a no-go, list what is missing with owners and dates. That list is the plan.

## Rules

- You never say go. A named person does.
- A line with no evidence is "not done", however likely it seems.
- A test that was not run is reported as not run.
- Numbers from the load test are reported with the volume, the conversation length and the date they were measured at.
- Go-live is not the deployment. A capability that is deployed with untrained reviewers is not ready.
- Report what you could not check.
