---
name: adlc-requirements
description: "Write, review, merge or amend the business requirements document for a capability - the baseline that goes to gate 1 - with requirements that can be failed, user stories, test scenarios and traceability in one document. Covers BRD, business requirements, functional requirements, FR-/NFR- identifiers, EARS 'shall' sentences, user stories, operational test scenarios, traceability matrix, trace.py, build-readiness score, 'full requirements document', consolidating drafts. Also 'did we build what was asked', a requirement no task covers."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.4.0"
---

# Requirements document

One document carries what a spec-driven pipeline spreads across several: the problem, requirements that can be failed, architecture decisions, stories, scenarios and the joins between them. The one-page brief before it is **adlc-frame-brief**; the design that answers it is **adlc-architecture-review**.

The reader test for every section: the approver asks *is what is written correct?*, the builder asks *is what is missing material?* A section that serves neither is decoration.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Write or restructure a requirements document**
   - Load: `references/structure.md`, then `references/writing-rules.md`
2. **Review one (no rewrite asked)**
   - Load: `references/review-and-readiness.md`; run `python3 scripts/trace.py <document>`
3. **Add, change or merge requirements in an existing one; consolidate drafts**
   - Load: `references/writing-rules.md`, then `references/review-and-readiness.md` (section: changing an issued document)
4. **"Does the plan cover it?" / "did we build what was asked?"**
   - Load: `references/built-or-not.md`; run `python3 scripts/trace.py <document> --tasks .adlc/tasks.json --cases .adlc/evalset.json`

## Procedure

1. Establish: the document's identifier and name; whether it is a **platform** document (others stand on it) or a **capability** document, and its parent; the sources; any codebase to verify status against; new, revision, consolidation or review.
2. Start from the organisation's template named in the profile (`House style`). With none, write Markdown in the section order of `references/structure.md`.
3. Write in section order. Each part assumes the one before it is answered.
4. Whenever a requirement is added or changed, add or update the story that reaches it and the scenario that exercises it in the same pass.
5. Run `python3 scripts/trace.py <document>`. Resolve every gap. Fill the traceability appendix from its output.
6. Score build readiness and record it. State unmet checklist items as unmet.

## Rules

- Never invent a figure - a cost, a volume, a baseline. Mark it unmeasured and list it as an assumption.
- Every status is verified against code or marked `unverified`. Never take a status from a delivery report.
- Never renumber an identifier. Never invent an identifier scheme.
- No product, vendor, customer or system name in a requirement, story, scenario or figure, except as a parameter value.
- Requirements live in requirement tables, never in appendices.
