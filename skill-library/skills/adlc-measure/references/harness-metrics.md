# Measuring the delivery system itself

The gates, guards and skills are a system too. These numbers say whether it is holding or being worked around. Each is read from a record the system already writes; none is assembled by hand.

| Metric | Source | Its pair | Reads as |
| --- | --- | --- | --- |
| Open waivers, and their age | `gate.py list --json`: `waiver_live`, `until`, `date` | Gates passed first time | Rising count or age: gates are being routed round |
| Waivers renewed | `gate.py list --json`: `waivers` above 1 | - | Any: the gate is wrong, or the work is not being done |
| Gate reopen rate | `gate.py list --json`: `reopened` over `decisions` | Lead time through the gate | A gate that never reopens may never be re-checked |
| Evidence changed after a decision | `gate.py verify` | - | Any: ask what the decision was made on |
| Fix-cycle exhaustion | Stop records with a check that used both cycles | Checks edited (must be zero) | Rising: tasks are too large, or the check is flaky |
| Agent-approved decisions overturned | `approved_by: agent` rows a reviewer reversed at merge | Count of agent-approved rows | Rising: sign-off goes back to a person |
| Guard findings per change, and how many were waved through | `guard_scan.py` output kept per pull request; the reviewer's disposition | Changes with zero findings | Findings always dismissed: the guard is noise or the review is not reading it |
| Rework rate | Changes reopened or reverted within a stated window | Throughput | Rising with throughput: speed bought with rework |
| Time from incident to permanent case | Incident record to the regression case's commit | Incident count | Long: the lesson is not reaching the tests |
| Time to containment | Incident record: detected to the effect stopped | Time to detect | The stop control is slow or nobody owns it |
| Skill selection rate | `tests/routing_score.py` over recorded runs | - | Below target on a boundary: sharpen the two descriptions |

## Rules

- Every row gets a metric card (`references/metric-card.md`) before it appears on a slide.
- Report by team against its own history. A waiver count per person is refused.
- A system that records nothing has no numbers here. Say "not recorded", name the record that would produce it, and do not estimate.
- A measure of how often a skill was used says nothing about whether it helped. Pair any usage count with the outcome it was meant to move.
- Prune or merge a skill on the selection results and the findings it produced, not on how seldom it was called. Some controls are rarely needed and must still be there.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#governance
