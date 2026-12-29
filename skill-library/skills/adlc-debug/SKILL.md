---
name: adlc-debug
description: "Diagnose and fix a fault in an agentic system or its build the disciplined way: triage, reproduce, one written hypothesis at a time, the smallest fix, a regression test seen red first. Covers bug, broken run, 'not working', stuck in running, wrong output, silent tool failure, hypothesis ledger, correlation id, root cause, .adlc/bugs/. Also 'where else do we do this', the same fault elsewhere."
license: MIT
metadata:
  version: "2.4.0"
---

# Debug

No fix before a reproduction. No reproduction before the contract has been read.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Any report of unexpected behaviour**
   - Load: `references/procedure.md`
2. **The failure looks specific to agents: plausible wrong answer, different path each run, empty tool result**
   - Also load: `references/agent-failures.md`
3. **The cause is confirmed: "where else do we do this?"**
   - Load: `references/same-fault-elsewhere.md`

## Three doors first

| Door | Signals | Do |
| --- | --- | --- |
| Environment | Will not start; module not found; setting undefined at boot; hook or build tool failing | Fix the environment. No bug record. State what was wrong |
| Trivial | One obvious cause, one line | A failing test, the fix, done |
| Real fault | Anything else | The full procedure and a ledger in `.adlc/bugs/<date>-<slug>.md` |

## Rules

- One hypothesis at a time, each with a prediction written before its experiment. After three are refuted, stop and re-read before writing a fourth.
- One variable per experiment.
- The fix changes the confirmed cause and nothing else. No refactor rides along.
- The regression test fails before the fix and passes after. Show both runs.
- Never fix the detector: do not delete, loosen or skip the failing check.
- A confirmed cause in a control, an approval, a tenant boundary or a swallowed error is searched for across the repository before the ledger closes.
- Remove the probes and extra logging in the same change.
- No row marked confirmed, no pull request.
- Until a cause is proven, the answer is "not known yet" plus the check that will prove it. Never plan a fix, estimate an effect or recommend a retrain from an unproven cause.
- Record what the bug *was*, not only what the code now does.
