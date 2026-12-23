---
name: adlc-design-document
description: "Write or review the solution design document for one customer or deployment - how the platform is configured and behaves there - as the technical exhibit to an agreement. Covers solution design document, platform design document, PDD, technical exhibit, system landscape, current versus proposed workflow, agent specifications, operational behaviour, acceptance criteria, signatures, '[TBC - owner]'."
license: MIT
metadata:
  version: "2.0.1"
---

# Design document

Says how the capability is configured and behaves for one customer. It does not restate commercial, legal or data-protection terms: it points to the clause. What must be true is **adlc-requirements**; why the design is as it is, is **adlc-architecture-review**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Write or revise a design document**
   - Load: `references/structure.md`
2. **Check one before it goes out**
   - Load: `references/checks.md`

## Procedure

1. Gather: the agreement (clause numbers, effective date, scope, phase dates); discovery notes; the customer's systems, lines of business and intake channels; the agents in scope; delivery dates. Ask for anything missing.
2. Agree the section list and the figures before writing prose.
3. Make the figures: each workflow with **adlc-process-flow**, the plan with **adlc-delivery-plan**.
4. Write it. Use the organisation's template and builder from the profile (`House style`); with none, Markdown.
5. Render it and look at every page against `references/checks.md`.

## Rules

- Never invent a clause number, a date, a volume or a name. An unknown is written `[TBC - owner]` so it is visible in review.
- No `[TBC]` remains in a final version.
- Every agent described here has a manifest, or the document says it is not yet built.
- A draft never looks signed.
