---
name: adlc-control-test
description: "Write or review tests that prove a control refuses - gates, ceilings, allow-lists, validators, approvals, hooks and the harness around coding agents - and prove each test red once. Covers control test, proof of failure, 'seen to fail', two-arm test, NOT_RUN, pass^k, spec-gaming, invariant assertion, tests for unattended and parallel runs, far-end gate test, runtime evidence, deny paths, 'did the control actually run'."
license: MIT
metadata:
  version: "2.4.0"
---

# Control test

A test that has never failed is not a test. Use for any test whose subject is a control. Ordinary feature tests are outside this skill, except that the rules at the end of this file apply to them too.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

The answer key that judges the capability's own behaviour - its cases, sets and pass rate - is **adlc-eval-set**. This skill proves that a control refuses.

## Routing

1. **Write or review a test for a control**
   - Load: `references/proof-of-failure.md`
2. **Test the pipeline itself: hooks, gates, unattended runs, parallel scheduling, skill selection**
   - Load: `references/harness-tests.md`
3. **Tests the rules ask for: AI disclosure, marking of synthetic content, fairness by group, prohibited uses, accessibility of the agent's own screens**
   - Load: `references/obligation-tests.md`
4. **Prove a control in the running system: "did it actually run?", deny paths, every entry point, evidence for raising autonomy**
   - Load: `references/runtime-evidence.md`

## Procedure

1. Name the control and find it: `path:line`. If it has no call site, stop and hand to **adlc-wiring-audit** - there is nothing to test yet.
2. Derive the assertion from the requirement or the manifest, before reading the implementation.
3. Write the test to assert the refusal and the absence of the effect. Drive the control through the real execution path - the choke point - not by calling the control directly.
4. **Prove it red.** Remove or bypass the control locally, run the test, confirm it fails on the assertion. Restore the control, confirm green. Record both runs.
5. Add the acceptance arm: an authorised case still completes.
6. Report the proof: the command, the red run, the green run.

## Rules

None of these is negotiable.

- Every control test is proved red once, by removing the control it names.
- A safety gate never goes advisory - not for a date, a demo or one sprint. Quarantine carries an owner and an expiry, and a quarantined control is reported as uncovered.
- These numbers describe the system. They are never about a person.
- Never make a test pass by loosening an assertion, special-casing its input, catching the error, marking it skipped or lowering a threshold. If the test is wrong, say why and ask.
