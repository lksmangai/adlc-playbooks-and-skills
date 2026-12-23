---
name: adlc-controlled-document
description: "Write, reformat or review a controlled document - a policy, standard, procedure, register or record - so that it fits the organisation's approved set and can be audited. Covers policy, standard, SOP, procedure, exception register, document control, revision history, 'shall' statements, ISO 27001, ISO 42001, SOC 2, document number, draft versus approved, 'put this in our format'."
license: MIT
metadata:
  version: "2.0.2"
---

# Controlled document

For documents an auditor reads and an owner signs. The owner signs for every "shall", so nothing is added quietly. Requirements for a capability are **adlc-requirements**; a decision record is **adlc-architecture-review**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Write a new one, or reformat a draft into the house structure**
   - Load: `references/structure.md`
2. **Review one, or check it against the rest of the set**
   - Load: `references/checks.md`

## Procedure

1. Take the numbering scheme, classification, standard wording and template from the profile (`House style`). With none, ask for the numbering scheme and use the structure in `references/structure.md`.
2. Reformatting: keep the author's requirements word for word unless you find a real problem.
3. Build it with the organisation's builder where one exists; otherwise Markdown.
4. Run `references/checks.md` as an auditor would.
5. Render it and look at the pages; check the contents against them.
6. Report, briefly: what changed in substance, what is still blank, and any conflict with another document in the set.

## Rules

- Do not silently add, remove or strengthen a requirement. List every change of substance so the owner can accept or reject it.
- A missing date, owner or identifier becomes a visible `[bracketed]` blank, never an invented value.
- A document that is not approved carries no approval date, no signature and no "final" mark. A draft that looks signed misstates its status.
- An AI policy or standard names the controls in code that implement it, or says they do not exist yet.
