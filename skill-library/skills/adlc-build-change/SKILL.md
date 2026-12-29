---
name: adlc-build-change
description: "Make a change to code the disciplined way: settle what is being built by asking, reuse before writing, a failing test first, the smallest diff that passes it, then read your own diff and run the repository's checks. Covers implement, add a feature, build this, refactor, 'make the change', test first, TDD, smallest change, minimal diff, reuse, standard library first, new dependency, scope creep, scope_check.py, 'before I start coding'. Also lessons, 'have we hit this before'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.4.0"
---

# Build a change

Covers the ordinary act of writing or changing code. It does not diagnose a fault (use **adlc-debug**), review somebody's finished change (use **adlc-code-review**) or prove that a control refuses (use **adlc-control-test**).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Any request to implement, add, extend or refactor**
   - Load: `references/before-you-write.md`, then `references/smallest-change.md`
2. **"Is this change bigger than it was asked to be?" / before opening a pull request**
   - Run `python3 scripts/scope_check.py --base <ref> --scope '<pattern>'`
3. **"Have we hit this before?" / the change taught something the next one needs**
   - Load: `references/lessons.md`

## Procedure

1. Read `.adlc/code-map.md` for the area, and the requirement or brief the change serves. If neither exists, say so. Search `.adlc/lessons/` and `.adlc/bugs/` for what the change touches.
2. Settle what is being built. Ask one question at a time, each with the answer you would recommend, and never ask for what the repository can tell you. Write the agreed scope as files and behaviours, and what is out of scope.
3. Walk the reuse ladder before writing anything new. Record which rung answered.
4. Write the test first and run it. It must fail, and fail for the reason you expect.
5. Make the smallest change that passes it. Nothing rides along: no rename, no tidy-up, no second feature.
6. Read your own diff from top to bottom as a reviewer would. Remove what the task did not ask for.
7. Run the repository's own checks from the profile, then `scripts/scope_check.py`. Report each as PASS, FAIL or NOT_RUN with the command.
8. Hand the change to **adlc-code-review**. Do not merge on your own reading.

## Rules

- A test written after the code has never been seen to fail. If the order was reversed, revert the change, watch the test fail, and restore it.
- A new dependency is the last rung, never the first. Declaring one is a finding to explain, not a detail.
- If the smallest change is large, the task is two tasks. Say so and split it; do not shrink the report.
- A change to a protected path stops here: use **adlc-harness-guard**.
- Say what was not run, and name the part of the change you are least sure of.
