# The contract for a run nobody is watching

## Three settings

Resolved by `run_state.py mode`: environment (`ADLC_EXECUTION`, `ADLC_SIGNOFF`, `ADLC_CONTINUE`), then `.adlc/settings`, then the default.

| Setting | Values, default first | Changes | Never changes |
| --- | --- | --- | --- |
| `EXECUTION` | attended, unattended | Whether the run waits between tasks; whether independent tasks may fan out | Every gate and hook runs in both |
| `SIGNOFF` | person, agent | Who accepts the agent's own working drafts: plan, task breakdown, a choice between offered options | Binding gates: baseline (03), architecture (06), merge (14), go-live, autonomy |
| `CONTINUE` | stop, continue | Whether a passed phase check starts the next phase | A failed check: two fix cycles, then stop |

`.adlc/settings` format: one `KEY=value` per line, `#` comments.

Moving a setting towards *person*, *attended* or *stop* needs nobody's permission. Moving it the other way is a loosening: a person does it.

## The rule for every wait (when `EXECUTION=unattended`)

| The procedure says | Do |
| --- | --- |
| Choose between options | Take the option marked recommended. If none is marked, the one that changes least. Never "skip" a quality step |
| Approve your own draft | Re-read it once against the requirement, fix what is plainly wrong, accept. `run_state.py decide --type accepted` |
| Information is missing | Take the most conservative assumption the requirement supports. `run_state.py decide --type assumption` |
| A person is genuinely required | `run_state.py stop needs_person --reason ... --question "<the exact question>"` and end the session |

## When a person is genuinely required

A credential or secret. Spending money. Deleting data. A new paid third-party service. A contradiction in the requirement that no assumption resolves. Any binding gate. A check that still fails after two fix cycles. A task that failed twice.

Do not look for another route round any of these.

## The stop record

| State | When | Carries |
| --- | --- | --- |
| `running` | A session starts or resumes a phase | The phase |
| `phase_done` | A phase check passed and `CONTINUE=stop` | Next: start phase n+1 |
| `needs_person` | Anything in the list above | The exact question |
| `failed` | Retrying will not fix it: tooling, environment, a missing dependency | The error |
| `complete` | Every phase and the final gate have passed | - |

## At the end of the run, report

- Count of `approved_by: agent` rows in `.adlc/decisions.md` for this run, listed.
- The stop state and its reason.
- Every check that used a fix cycle.

The reviewer at the merge gate reads the agent-approved rows before the diff.

Go deeper: https://agentic-ai-dev-playbook.netlify.app/#unattendedrun
