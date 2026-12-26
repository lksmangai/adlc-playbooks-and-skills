# The nine gates

One name in the Accountable column, always. A second signature inside a gate (the platform owner signing access at gate 2) belongs to that gate's one accountable person to collect.

| Gate | Where | Accountable | The decision | Applies |
| --- | --- | --- | --- | --- |
| 1 Requirement baseline | 03 | Business approver | Are requirements, acceptance criteria and non-functional needs complete and agreed, each traced to an outcome and a test? | Every change |
| 2 Architecture and impact | 06 | Architect | Is the design secure, affordable and not over-built, and is the impact understood and accepted? | Every change |
| 3 Merge | 14 | Reviewing engineer, not the requester | Can I explain this change, and does it meet the acceptance criteria? | Every change |
| 4 Change approval | 01-03 | Business approver | Given the impact analysis, is this change worth its cost, risk and regression scope? | Each change request |
| 5 Go / no-go | 11 | Business approver | Are we ready to put this release live? | Each release |
| 6 Data readiness | 05-06 | Data owner | Is the data fit for use, and are we permitted to use it? | When data is in scope |
| 7 Evaluation set approval | Before 08 | Lead domain expert, independent of the build | Is this the right answer key, with a held-out slice? | When AI behaviour is in scope |
| 8 Severity call | 12-13 | Quality lead | How badly does this hurt, against the agreed severity matrix? | Exceptions only |
| 9 Autonomy change | In operation | Business sponsor, as risk owner | Has the evidence earned a step up, or does a severe event require a step down? | Any rung change |

Gate 7 is placed before stage 08 because testing cannot start on a key nobody approved; pass it earlier, before the build, when the key is ready. Gate 9 covers every rung change, with one difference of order: a step up waits for the gate, and a step down is taken at once and recorded at the gate afterwards.

Other names for these nine: the **release gate** is gate 5. The production-readiness check and the go-live checklist are what gate 5 reads; neither is a tenth gate. A **promotion gate** for a model or an adapter is gate 5 taken for that asset. The **steady-state gate** renews five agreements on a calendar and is recorded the same way; when it moves a rung, that is gate 9. **Path gates** and **stage minima** are conditions a gate reads, not gates of their own.

Gate ids for `gate.py`: `g1-baseline g2-architecture g3-merge g4-change g5-golive g6-data g7-evalset g8-severity g9-autonomy`. Phase review gates inside a build use `phase-<n>`.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gates

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/#farend
