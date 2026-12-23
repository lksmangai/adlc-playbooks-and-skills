# Four sets, four moments

One key, cut four ways. A case may be in more than one set.

| Set | What is in it | When it runs | A failure means |
|---|---|---|---|
| `smoke` | Ten to thirty cases that finish in minutes: one for each must-not-happen, a few from the commonest path | Every change, before review | The change does not go to review |
| `regression` | Every case that has ever failed, in test or in live work | Every merge | Something fixed is broken again |
| `full` | The whole approved key. Each case run several times | Before the release gate, and on any model, prompt, tool or index change | The gate stays open |
| `adversarial` | The agentic risks as cases, and conversation-shaped attacks | Before the release gate, and on a calendar after it | A finding for the security owner |

## What the checker enforces

- The smoke set is not empty, holds at most 30 cases, and includes a must-not-happen case when the key has one.
- The full key is not empty.
- A held-out case is not in the smoke set.
- After `evalset.py lock`, a regression case that disappears is a gap, unless it is listed in `retired` with a reason and a named person.

## Running them

1. Wire the smoke set into the check that runs on every change. If it takes more than a few minutes, cut it. Do not skip it.
2. Run the regression set on every merge. Do not sample it.
3. Run the full key several times for each case, and count a case as passed only when every run passed every check.
4. Keep the run output with the gate evidence: the cases run, the runs for each, the failures.
5. A set that was not run is reported as not run. It is not a pass.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#sets
