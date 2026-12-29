# Is this repository ready for coding agents?

When an agent does badly in one repository and well in another, the difference is usually the repository. Check it before raising how much the agent does alone. This is about the place the code is written. How ready the *capability* is remains **adlc-readiness-audit**, and the two are never combined.

## Ten checks

Each is answered by a command or a file, not an opinion. Record **yes**, **no** or **not checked**, with the evidence. Run commands only after a person has said this repository's own scripts may be run, and never one listed under Hazards.

| # | Check | Yes means |
| --- | --- | --- |
| 1 | A clean checkout builds with one written command | It ran on a fresh machine or container, today |
| 2 | Tests run locally, without a shared service or a person's credential | One command, and it exits non-zero when a test fails |
| 3 | The fast part of the suite answers quickly | The time is recorded. An agent that waits twenty minutes stops running it |
| 4 | The same commit gives the same answer | The suite ran three times with one result. An agent reads a flaky failure as its own fault and "fixes" it |
| 5 | Style and types are checked by a program | One command. No review comment is needed for either |
| 6 | Dependencies are pinned | A lock file, and the build fails when it is out of step |
| 7 | One test can be run alone | The command is in the profile |
| 8 | The running software can be looked at | It starts locally, and a log or a trace shows what one request did |
| 9 | The rules that must hold are enforced outside the agent | Protected branch, change guard, secret scan: each seen to refuse once |
| 10 | Work arrives with what "done" means | The issue or task template asks for it, and recent ones carry it |

## What it allows

| Missing | Then |
| --- | --- |
| 1 or 2 | The agent cannot check its own work. Every change is run by a person |
| 4 | No unattended run. A fix-cycle limit spent on a flaky test hides a real failure |
| 9 | No unattended run and no parallel run |
| 3, 5, 6, 7, 8 or 10 | Attended work is fine. Expect more rework, and fix the one that costs most |

There is no score. Seven of ten with number 9 missing is not better than six of ten with it present.

## Report

Write it under *Ready for agents* in `.adlc/inventory.md`: the ten answers with their evidence, what they allow today, and the one to fix first with its reason. Offer the fix as a separate change. Many of the files involved are protected paths, and a person applies those.

Check again when the build, the test runner or the CI configuration changes, and before anyone turns on unattended runs.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#agentready
