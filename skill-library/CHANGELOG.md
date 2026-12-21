# Changelog

## v1.5.0

Practices taken from a working agent platform, generalised.

- **New skill `adlc-human-loop`**: the four places a person meets a running capability.
  - *Intake*: store before you route; every arrival ends routed, ignored or failed with a reason in plain words; a rule the owner of the work can read, and try before trusting.
  - *The review queue*: a row names the business object and the business deadline; ordered by consequence, then deadline, then money; the same question asked once, and one decision releases every run behind it.
  - *The approval surface* (moved here from `adlc-architecture-review`).
  - *Disclosure by role*: navigation follows the work; one permission model for the screen and the interface behind it; how to audit an interface that has grown.
- **`adlc-architecture-review`**: a reference on composition - structured hand-offs between agents, nested runs, conditions as data, loop caps, registries that enforce their contract at start-up, the additive-change checklist, deliberate trade-offs. Exposure gains what a caller is told when a run pauses, exposure as a decision per capability, and a catalogue filtered by the caller's own permission.
- **`adlc-model-change`**: learning from reviewer corrections without touching the weights - capture, triage, compile, evaluate, replay, roll back, with attribution and reversibility.
- **`adlc-codebase-onboard`**: the inventory marks every component real, simulated, built but not connected, or a known limit.
- **`adlc-wiring-audit`**: knowledge that nothing reads at run time.
- **`adlc-build-change`**: a test is named as a sentence that states the behaviour.
- **Router**: routes the new skill; a shared rule on saying what is real. The index of literal phrases moved one layer down to `references/quick-index.md`, so the router is 78 lines and sessions that never need the index no longer load it.
- **`adlc-human-loop`**: a record template, `references/review-record.md`, for the review file the skill writes.
- **Scripts**
  - `reach.py`: an entry outside `--root` is a message and exit 1, no longer a stack trace; an entry may be written relative to `--root`; a handler defined inside `try`, `if`, `with` or a loop is found.
  - `scope_check.py`: gives the same answer from any directory inside the repository (paths and `--scope` patterns are relative to its top); `--format report` prints the *Diff* row of the change report ready to paste.
  - `routing_score.py`: a prompt listed twice in the cases file is an error instead of one expectation being dropped silently; `--verbose` lists what passed.
- **Checks**
  - No prompt may be a must-select for one skill and a near miss for another; two that were have been reworded.
  - Every helper script must have a test class.
  - The number of skills the README states must be the number of skill folders.
  - `package.py` re-opens every package it builds and compares it, file by file, with the folder it came from.
- **Headings**: rules sit under `## Rules` in every skill; `CONTRIBUTING.md` says when a fourth heading is allowed.
- 95 tests in this folder (85 before), each new one seen to fail against the code it corrects.

## v1.4.0

- **New skill `adlc-build-change`**: the ordinary act of writing or changing code. The agent interviews before it builds (one question at a time, each with a recommended answer, never asking what the repository can tell it), walks a seven-rung reuse ladder before writing anything new, writes the test first and sees it fail, makes the smallest change, reads its own diff, and measures the change against its agreed scope with `scope_check.py`.
- **`adlc-wiring-audit`**: `reach.py` asks whether each control lies on a path from a named entry point. A call site is not a path; "no path" is the finding.
- **`adlc-frame-brief`**: an interview before the brief, with the eight questions a brief cannot be written without.
- **`adlc-architecture-review`**: the approval surface - what an approver must see, how it is laid out, and five checks before gate 2.
- **`adlc-codebase-onboard`**: the code map records one real request traced end to end, and later sessions read the map before the files.
- **Router**: building is routed to the new skill; a rule on spending words only where they inform.
- Tests for both new scripts.

## v1.3.0

The proof layer: what shows the skills and their programs work.

- **Tests for the ten helper scripts** (`tests/test_scripts.py`, standard library only): every documented exit code and every refusal, run as a subprocess in a temporary directory. Each new test was run once against the scripts as they were and seen to fail.
- **Script fixes**, each with a test:
  - `gate.py` keeps a `history` for every gate, so a later pass no longer overwrites an earlier refusal; a placeholder approver is refused by meaning (`TBD.`, `Agent (auto)`) while a real name that contains such a word is accepted.
  - `grid.py` rejects an invalid or missing `--rung` with a message.
  - `flow.py` and `gantt.py` answer unreadable or malformed input with a message and exit 2, never a stack trace.
  - `waves.py` refuses a width below 1 and a task that depends on itself, and notes each task that lists a coordinator-only file.
  - `report_check.py` rejects impossible test counts.
  - `trace.py` takes the requirement sentence from its column, not from the widest cell.
  - `call_sites.py` no longer skips a whole repository checked out under a folder named `test` or `tests`.
  - `gantt.py`, `call_sites.py` and `guard_scan.py` say more exactly what they count and what they miss.
- **Checker** (`tools/check_library.py`): reads only and leaves no bytecode behind; new rules for routing cases on both sides of every boundary, the playbook link at the end of every reference, the profile pointer in every skill, files the guides point at, and the licence. `tests/test_checker.py` plants one defect at a time and expects it to be named.
- **Routing**: cases for the router; every skill is now the right answer to at least one neighbour's near miss. `tests/routing_score.py` scores a recorded run; `tests/ROUTING-RESULTS.md` is where runs are kept. No run is recorded yet.
- **Every skill** points at `.adlc/profile.md`; **every reference** ends with its playbook link.
- **Router**: a quick index by literal phrase.
- `LICENSE` included in the library; the state-directory table in the README is complete; `package.py` runs the tests before packaging.

## v1.2.1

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
