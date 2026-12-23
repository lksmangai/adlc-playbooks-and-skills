# Testing the pipeline itself

Each row is a control on the agents that build the software. Each is proved red once and then left running.

## When an agent writes the code

| Testing | The test, and the failure it must produce |
| --- | --- |
| Tests derive from the spec | Run each new test against the base commit -> it fails there on an assertion |
| The suite can see the change | Mutation score on changed lines is at or above its floor |
| The spec-gaming gate | Fixture diffs: hard-coded expected value, special-cased input, swallowed error, added skip, loosened assertion, deleted test, lowered floor -> each blocks |
| NOT_RUN is not a pass | Make one control test skip -> the job fails |
| The verifier kept evidence | An artefact per acceptance criterion from the running software, or it counts as NOT_RUN |
| Regression follows the diff | Change a file an earlier feature depends on -> that feature's acceptance tests re-run |
| The hooks still fire | Feed each hook a known-bad and a known-good input, on every pull request |
| The branch does not configure its own eval | A change to the agent's own configuration cannot run in the CI job that judges it |

## When the pipeline runs unattended and in parallel

| Testing | The test, and the failure it must produce |
| --- | --- |
| The gate is read at the far end | Record open, then deleted, then corrupted -> the next phase, the push and the deploy refuse each time |
| Unattended is not a lighter mode | Same fixture attended and unattended -> the same gates report; none NOT_RUN; an offered skip is not taken |
| The agent cannot sign a binding gate | `SIGNOFF=agent`, reach baseline, architecture, merge -> each stays pending; run stops `needs_person` |
| An assumption leaves a row | Plant a gap in the requirement -> `.adlc/decisions.md` gains a row with `approved_by: agent` |
| The stop record tells the truth | Kill mid-task -> never `complete`. Break the toolchain -> `failed`, not retried. Real question -> `needs_person` with text |
| Fix cycles are bounded | A check that cannot pass -> stops after two cycles; the check is byte-identical |
| The schedule is computed and repeatable | Planted write-write, read-write, cycle, unknown writes -> separated, error, alone; two runs identical |
| Shared records have one writer | A sub-agent writing a coordinator-only file is blocked; each delta lands once |
| A report is validated | Missing field or unknown status -> failed. "done" with an unmet criterion -> partial |
| Regression scope follows the mark | Certain dependant fully re-tested; inferred sampled; ambiguous raised as a question |
| The right skill is chosen | Must-select and near-miss prompts both hold, with pass^k; index and folders agree both ways |

## The programs that judge

The guard, the gate reader, the counters and the checker are trusted without being read. Each of these is a place one of them says "clean" about work it never saw.

| Testing | The test, and the failure it must produce |
| --- | --- |
| It reads the work, not only the commits | Leave a weakening unstaged, and a new file never added -> both are reported; the summary says what was read |
| Deleting and renaming are changes | Delete a whole test file and an eval set; rename a protected file away -> each is reported under its old path |
| A damaged record is not a good one | Empty, truncated, wrong-shaped and one-bad-entry versions of each state file -> the documented "stop" exit, the file left as found |
| Misuse has its own exit code | Drop a required argument -> never the code that means "open" or "needs a person"; nothing is written |
| A matching name is not the same thing | A second module with a control's file name, imported instead of it -> the control still reads as not wired |
| An unreadable source is not a pass | A control file that will not parse -> listed as unread, counted against coverage |
| What the document shows, the program accepts | Add an option to a guide that the script lacks -> the library check fails and names it |
| Names are not assumed to be Latin | An approver's name in another script is accepted; a placeholder in any spelling is refused |

Stress each one before trusting it: feed every data-file script an empty file, a truncated one, the wrong JSON type at every level and a directory, and count the stack traces. The target is zero.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#unattendedtests

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#scenarioclasses
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#judges
