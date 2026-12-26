---
name: adlc-harness-guard
description: "Set up, check or work within the guard rails on coding agents in a repository: protected paths, the pre-tool hook, the change guard on every pull request, ratchets and baselines, enforcement modes, and the practice register. Covers protected paths, third-party skill or plugin, 'is this skill safe to install', vetting an MCP or tool server, skill_scan.py, guard hook, change guard, guard_scan.py, ratchet, baseline, floor, skip/xfail added, test removed, observe|enforce soak, PASS/FAIL/NOT_RUN, practice register ENFORCED/VERIFIED/PARTIAL/ASPIRATIONAL."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.2.0"
---

# Harness guard

A session cannot edit its own contract. This skill covers the controls on the agents that write the code. Controls on the agents you ship are **adlc-control-test** and **adlc-wiring-audit**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **"May I change this file?" / a change touches CI, hooks, baselines, thresholds, golden sets or tests**
   - Load: `references/protected-paths.md`
2. **Check a branch before a pull request; set up a change guard**
   - Run `python3 scripts/guard_scan.py --base <ref>`; load `references/change-guard.md`
3. **Add or move a ratchet; turn a new control on**
   - Load: `references/ratchets-and-modes.md`
4. **"Is this practice real here?" / citing a rule in a review**
   - Load: `references/practice-register.md`
5. **Installing someone else's skill, plugin, connector or tool server; "is this safe to add?"**
   - Run `python3 scripts/skill_scan.py <folder>`; load `references/third-party.md`

## Procedure

1. Read the profile's `Guard` rows. If the repository has its own hook and change guard, use them and stop here: this library's script is for repositories with none.
2. Before any edit, check the target against the protected list. A match means stop and ask the operator. Do not look for another tool that reaches the same file.
3. Before a pull request, run the guard scan and state every finding in the description.
4. State each gate as PASS, FAIL or NOT_RUN. NOT_RUN is never a pass.

## Rules

- A baseline changes only through its ratchet's own writer, and only downwards.
- A finding clears when the path's code owner approves that commit. A label clears nothing.
- A hook is fail-open until it is made fail-closed. Every guard has a test that feeds it a known-bad input.
- Installing a hook or a CI job is itself a protected change: propose it, show it, and let a person apply it.
