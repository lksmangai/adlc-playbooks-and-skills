# Changelog

## 1.2.1 - 2026-12-20

- Nineteen more "Go deeper" links from the skills to the playbook sections added this month (failable requirements, practice register, repository profile, scenario classes, process flow, policy chain, estimates, hazards, cycle sheet).

## v1.2.0

- Six document and figure skills, organisation-neutral: `adlc-requirements` (with `trace.py`), `adlc-design-document`, `adlc-process-flow` (with `flow.py`), `adlc-delivery-plan` (with `gantt.py`), `adlc-controlled-document`, `adlc-walkthrough-deck`.
- The profile gains `House style`: organisation name, numbering, templates, identifiers, mandatory conditions, wording and theme. No skill names an organisation.
- Router: documents routed by their reader; figure skills shared by the document skills.

## v1.1.0

- The repository comes first: every skill reads `.adlc/profile.md` and uses the repository's own locations, tools and version-control policy.
- New skill `adlc-harness-guard`: protected paths, change guard, ratchets, enforcement modes, practice register; `guard_scan.py`.
- New skill `adlc-model-change`: training cycles, eval sets, promotion evidence.
- Profile gains Locations, Own tools, Policy, Guard, Hazards, Rules that must not break and Done means.
- Shared rules: checked facts only, calculated estimates, plain-word reporting, no edits to protected paths.
- Reviews, tests, manifests and debugging pick up practices from the four onboarded codebases.
- Adoption guidance and a starter-profile format (repository-specific profiles are kept in each repository, not here).

## v1.0.0

- First release: the `adlc` router and fifteen skills covering frame, architecture, manifest, wiring audit, control tests, review, debugging, unattended and parallel runs, readiness audit, measurement, operations, modernisation and codebase onboarding.
- Deterministic helpers: `gate.py`, `run_state.py`, `waves.py`, `report_check.py`, `grid.py`, `call_sites.py`.
- `tools/check_library.py` and `tools/package.py`.
