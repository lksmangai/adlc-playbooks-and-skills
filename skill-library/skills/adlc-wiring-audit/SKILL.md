---
name: adlc-wiring-audit
description: "Find out which controls actually run: count call sites, find irreversible actions without a key or approval, second doors out of the perimeter, policy held in prompts, unmarked untrusted input and excess authority. Covers wiring coverage, pre-flight, six scans, call_sites.py, reach.py, request path, entry point, reachable, 'declared but not wired', feature flag, registry entry, tool binding, wired by configuration, 'is what the manifest declares actually enforced', choke point, 'is this control connected', 'nothing calls it'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.4.0"
---

# Wiring audit

A control that exists is not a control that runs. This skill counts. It does not judge design (**adlc-architecture-review**) or write the missing tests (**adlc-control-test**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Full pre-flight on a repository**
   - Load: `references/six-scans.md`
2. **"Is control X wired?"**
   - Run `python3 scripts/call_sites.py <controls-dir> --root <src>`; then open each reported call site.
3. **"Is it on the request path?" / a control that is used but may never run**
   - Run `python3 scripts/reach.py <controls-dir> --root <src> --entry <handler.py[:function]>`; "NO PATH" is the finding, and a printed path is a lead to open, not proof.
4. **A gate or handoff between two stages or two skills**
   - Use **adlc-gate-record**, which audits a gate from the receiving end.

A call site shows a control is connected. Whether it was seen to run and to refuse in the running system is **adlc-control-test** (`runtime-evidence.md` there).

## Procedure

1. Take module locations from `.adlc/code-map.md`. If it is missing, run **adlc-codebase-onboard** first.
2. Run the scans in order, using the repository's own coverage and ratchet commands from the profile where they exist. Scans 2-6 over-report on purpose: open and read every hit.
   - Read a wired line with its call count, and record each control's enforcement mode (`observe` or `enforce`). A control that only observes is wired, not enforcing.
   - List every gate job that does not block, by name.
3. For each finding give `path:line`, the scan, and the grade it implies (0 absent, 1 declared, 2 wired).
4. Write `.adlc/audit/wiring-<date>.md` with the counts and the command that produced each one.
5. Order the fix list by blast radius: tenant scoping, output validation, approval of irreversible actions, taint, tool allow-list, budget, idempotency, trace, metrics.

## Rules

- A count comes from a command run in this session. Print the command beside the number.
- A call site is not a path. A control called only from a script nobody runs, or from an old handler, is wired on paper. Name the real entry points and ask `reach.py`.
- `grep` finding the name is not a call site. A comment, a docstring, an import with no use and a test do not count.
- Zero hits counts only if the pattern was derived from what is installed, not from memory.
- Do not fix during the audit. Report first.
