---
name: adlc-eval-set
description: "Build, check, run or grow the answer key that says whether a capability behaves correctly: cases with a result a person approved, cut into a smoke set, a regression set, the full key and an adversarial set, with the path graded as well as the outcome. Covers answer key, eval set for a capability, evals, smoke set, regression set, eval cases from acceptance criteria, held-out cases, trajectory or path assertions, 'grade the path', pass rate claim, 'what does 35 of 35 support', incident becomes a case, evalset.py check/approve/lock/claim, .adlc/evalset.json, a model that recognises a test. Also multi-turn conversations, simulated user."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.4.0"
---

# The answer key

Covers the set of cases a capability is judged on: what goes in it, who approves it, when each part runs and what a result supports. It does not prove that a control refuses (use **adlc-control-test**), freeze the eval set for a change to model weights (use **adlc-model-change**), or turn the ten agentic risks into attack cases (use **adlc-security-review**, which hands its cases to this skill).

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Start a key, or add cases from requirements, watched work or an incident**
   - Run: `python3 scripts/evalset.py init` (once)
   - Load: `references/cases.md`
2. **Decide which cases run when**
   - Load: `references/four-sets.md`
3. **Grade a run, or say what a result supports**
   - Run: `python3 scripts/evalset.py claim --passed N --of M`
   - Load: `references/path-and-outcome.md`
   - A model is doing the grading, or "can we trust this judge?": load `references/graders.md`
4. **The capability holds a conversation: multi-turn cases, a simulated user**
   - Load: `references/conversations.md`
5. **The key changed, an incident closed, or the set is going stale**
   - Run: `python3 scripts/evalset.py check`
   - Load: `references/growing-the-set.md`

## Procedure

1. Keep one key, `.adlc/evalset.json`. Each case has an id, a kind (`outcome`, `path` or `must_not`), an input, the expected result, a source and the sets it belongs to.
2. Draft cases from the requirement ids, the cases watched in discovery and past incidents. Record the source on every case. Do not invent an expected result: where you do not know it, ask whoever owns the right answer.
3. Run `python3 scripts/evalset.py check` and close every gap it prints.
4. The person who owns the right answers approves the key before any build starts: `evalset.py approve --by "<person>"`. Run it only when that person has said so in this session or in a record you can cite.
5. Once a regression case exists, run `evalset.py lock`. From then on a regression case leaves only through `retired`, with a reason and a named person.
6. Run the sets at their moments (see `four-sets.md`). Run each case of the full key more than once and report how many runs passed every check.
7. Report a result with `evalset.py claim`, in its words. Give the count with the rate.
8. When an incident closes, add its case to the regression set, ask for the expected result to be approved, and lock again.

## Rules

- Whoever builds the capability does not see held-out cases, and an agent never edits a case it is graded on.
- If an input or an expected result changes, the approval no longer counts. Ask for it again. Do not edit `approval` or `locked` by hand.
- A smoke result is a filter. Never report it as a quality figure.
- Exit codes are the answer: `check` 0 means the key is sound, 2 means gaps. Any other exit means stop and report.
- A failing case is fixed in the capability. Changing the expected result to match the output needs the approver, by name.
- The checker reads the shape of the key. It cannot tell whether an expected result is right. Say so when you report a clean check.
