---
name: adlc-process-flow
description: "Draw or check a process flow for a capability: intake tracks, the steps and who owns each (an AI agent, a system, a person), decisions, the steps that can fail and where each failure routes. Covers process flow, workflow diagram, swim lanes, as-is / to-be flow, exception queue, document handoff, flow.py, flow.json, Mermaid flowchart, 'draw the flow'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.2.0"
---

# Process flow

Collect the process before drawing it. The figure is evidence for the requirements and the design document, so every step has an owner and every failure has a route.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Draw a flow, or turn notes into one**
   - Load: `references/collect.md`; write `flow.json`; run `python3 scripts/flow.py flow.json -o flow.mmd`
2. **Check an existing figure**
   - Load: `references/collect.md` (section: checks)

## Procedure

1. Write the process as a plain list first: tracks, steps in order with owner, decisions with branch labels, steps that can fail, where tracks converge.
2. Where the material is unclear about ownership or branching, ask. Do not invent a step.
3. Write `flow.json` and run `flow.py`. Fix every problem it reports; do not delete a `can_fail` to clear one.
4. Render the Mermaid output, or hand `flow.json` to the organisation's figure skill where the profile names one. Look at the picture.
5. Caption it: "Figure N - what the figure shows." Put the one-line summary the script prints under it.

## Rules

- A step an agent performs names the agent, exactly as its manifest does.
- Every step that can fail has an exception route, and every route starts at a step marked as able to fail.
- A decision has labelled branches.
- An agent in the list performs at least one step; remove it from the legend otherwise.
- Three line kinds only: flow, document handoff, exception.
