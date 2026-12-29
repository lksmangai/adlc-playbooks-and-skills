---
name: adlc-unattended-run
description: "Run a build pipeline with nobody watching, or resume one: resolve the three settings, apply the rule for every wait, record agent-accepted assumptions and write the stop record. Covers unattended, headless, autonomous mode, CI or scheduled run, run_state.py mode/stop/status/decide/fix-cycle/limits, run ceilings, time limit, diff-size limit, spend cap, circuit breaker, needs_person, approved_by: agent, .adlc/run_state.json, 'continue the build', 'why did it stop'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.4.0"
---

# Unattended run

Use when a run has no person at the keyboard, when someone asks to set how much runs automatically, or when resuming after a stop. It does not schedule parallel work (**adlc-parallel-waves**) or record a person's gate decision (**adlc-gate-record**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Set or explain the mode; start an unattended run**
   - Load: `references/contract.md`
2. **Resume; "why did it stop?"; "continue the build"**
   - Run `python3 scripts/run_state.py status`, then load `references/resume.md`

## Every session, in this order

1. `python3 scripts/run_state.py mode` - never read the settings any other way.
2. `python3 scripts/run_state.py status` - if `needs_person` or `failed`, do not proceed past it.
   Then `python3 scripts/run_state.py limits` - before each task. Exit 2 means stop with `needs_person`.
3. Read `.adlc/progress.md`. Start from the file, not from a summary of an earlier conversation.
4. Before ending for any reason: `run_state.py stop <state> --reason ...`. A session with no stop record reads as a crash.

## Rules

- Unattended is not a lighter mode. Every gate, hook and test runs.
- Never choose "skip" for a review, a test run or a design check.
- A binding gate stops the run with `needs_person`, whatever `SIGNOFF` says. A run never waives a gate.
- Every accepted draft and every assumption is recorded with `run_state.py decide` before the work that depends on it.
- A failing check gets `run_state.py fix-cycle <check>` before each attempt. That command counts: to look at the count without using a cycle, add `--show`. Exit 2 means stop: the bound is exceeded, or the count cannot be read. The check itself is never edited.
