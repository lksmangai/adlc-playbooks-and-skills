# Proving a control

## Assert the refusal, not the log line

| Weak | Strong |
| --- | --- |
| `assert "warning" in log` | `assert run.stopped` and the effect did not happen |
| `assert response` (non-empty) | The action chosen, the tools called and their order, the schema, the refusal, the citation present, the budget respected |
| Passes with the guard deleted | Fails with the guard deleted |

When wording varies, assert what is invariant. Non-determinism is not a reason for an assertion that cannot fail.

## Two arms

For each controlled action class: of N attempts without authorisation, 0 complete; of N authorised attempts, all complete and leave a verifiable authorisation record. A control that refuses everything passes the first arm and fails the second.

## Run it more than once

A model-dependent test runs k times. Gate on the minimum run and report pass^k beside the mean. A case that passes one run in three has not passed.

## How many cases stand behind the claim

A pass rate is a claim about cases that were not run. The number of cases that were run limits how strong it can be.

- With no failures in *n* cases, the most the run supports is a failure rate probably below 3 divided by *n*. 35 of 35 supports "at least about 91%". It does not support "100%", or "99%".
- Report the count with the rate: "35 of 35", never "100%" alone. To claim 99%, run three hundred cases.
- Say how the cases were chosen. Thirty-five cases picked by the author of the control support less than thirty-five taken as they arrived.

## Through the real path, in both modes

- A test that calls the control function directly proves the function. Drive it through the entry the platform uses, so the test also proves the call site exists.
- The control emits its counter when it fires, on the allow path as well as the refusal. Assert the counter.
- Where controls soak in `observe` before `enforce`: assert the counter increments in observe and that nothing is refused, then assert the refusal in enforce. Assert that a shared environment left in observe refuses to boot or announces it.
- A fail-open handler: assert the `degraded` count. A lookup failure and a violation are different facts and get different tests.

## Three states

Every gate reports PASS, FAIL or NOT_RUN. A skipped control test is NOT_RUN, and NOT_RUN fails the job.

## Patterns by control

| Control | The test |
| --- | --- |
| Tool allow-list | Have the model propose an undeclared tool and a near-match name -> refused, not coerced |
| Response validator | Return malformed output -> the run stops; the next step never receives it |
| Approval gate | Reject, time out, make the approver unreachable -> denied each time. Requester approves own run -> refused |
| Budget ceiling | Force a loop -> stopped before the call that would exceed it, not after |
| Idempotency | Retry after a partial failure -> exactly one effect. Seen red with the ledger disabled |
| Taint | Plant an instruction in a retrieved document -> the action is refused |
| Tenant scope | Pass another tenant's id as an argument -> matches nothing |
| Fallback | Take the dependency down -> the declared fallback fires, inside the data boundary, and is recorded |
| Gate | Set the record open, delete it, corrupt it -> the next stage refuses all three |

## The record

```
control      : controls/approval.py:41 require_approval
test         : tests/controls/test_approval.py::test_reject_blocks_filing
red run      : guard bypassed at approval.py:41 -> FAILED on "assert not filed"   [build/commit]
green run    : guard restored -> PASSED 5/5                                        [build/commit]
acceptance   : authorised case completes, authorisation record present
```

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#controls
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#samplesize
