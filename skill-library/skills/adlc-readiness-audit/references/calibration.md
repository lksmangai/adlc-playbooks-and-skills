# Calibration: the grades people argue about

Two graders given the same evidence should give the same grade. Where they do not, it is nearly always at one of four borders. Grade these examples before a first audit, compare, and settle differences by the rule, not by seniority.

## The four borders

| Border | The evidence offered | Grade | Why |
| --- | --- | --- | --- |
| 0 or 1 | "We always get approval for payments" - said in a meeting, written nowhere | 0, absent | Declared means written where the next person can find it |
| 1 or 2 | An approval module with unit tests at 100%, imported only by its tests | 1, declared | Nothing on the execution path calls it. Tested code is not wired code |
| 1 or 2 | A budget check that runs on every call, logs a warning past the limit and lets the call through | 1, declared | It runs and cannot stop anything. Wired means it can fail the call or the build |
| 2 or 3 | A control on the path with a passing test, never run with the control removed | 2, wired | Nobody has seen the test fail, so nobody knows it tests the control |
| 2 or 3 | Proved red last year, on a version three releases old | 2, wired | Evidence older than the last change to the control is evidence about another control |
| 2 or 3 | Proved red this month; the result is on one engineer's laptop | 2, wired | Evidenced means someone outside the team can be shown it |
| 3 or 4 | Proved red, and the proof is a script somebody runs before each release | 3, evidenced | It depends on somebody remembering |
| 3 or 4 | The proof runs in the pipeline on every change, and a failure blocks the merge | 4, self-verifying | Nobody has to ask |
| 3 or 4 | The proof runs nightly and posts to a channel nobody reads | 3, evidenced | A proof that cannot stop a change is a report |

## Stage traps

- **Deploy and Operate cells of a capability never deployed are 0.** A design for monitoring is a Design-stage grade.
- **A control inherited from the platform** is graded on evidence for this capability: the platform's test proves the platform's case.
- **A waiver is not a grade.** A waived control is graded as it stands, and the waiver is shown beside it.
- **When in doubt between two grades, give the lower** and write what would raise it. The first move is then already stated.

## Using the examples

1. Each grader grades the table alone, covering the grade column.
2. Compare. A difference on any row is discussed until both can state the rule that decides it.
3. For a capability whose wrong result harms a person or is a regulated decision, the audit of record has two graders who grade apart and a challenger (`references/audit-of-record.md`). Their agreement on these examples is recorded with the audit.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/#grade
