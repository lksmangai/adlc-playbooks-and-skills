# Severity and the report

| Severity | Meaning | Gate effect |
| --- | --- | --- |
| S1 | A control bypassed or weakened; data exposure; an irreversible effect without approval or key; the contract edited by the change it judges | Blocks, at every gate |
| S2 | Wrong behaviour on a path users will reach; a silent failure on a write path; a missing unhappy-path test on business logic | Blocks, at every gate |
| S3 | Should fix: maintainability, a stale comment, a missing index | Backlog, with an owner |
| S4 | Cosmetic | Optional |

The bar is the same at every gate. `passed` needs zero S1 and zero S2.

## Report

```
# Review - [scope] - [date] - base [sha]..[sha]
Read first : requirement [ids], ADR-[n], plan [path]; [k] agent-approved decisions (listed below)
Counts     : S1 [a]  S2 [b]  S3 [c]  S4 [d]      -> blocking: [a+b]

## S1
- path/file.py:142 [contract] The filing call is reached without the approval check
  (approval.py:41 is not on this path). Irreversible effect with no gate.

## S2 ...
## Agent-approved decisions reviewed
- D-004 half-up rounding - [agree | overturn: reason]
## Where the change is least certain
- [the part a reviewer should read twice]
## Not reviewed, and why
- [paths or concerns outside what you could verify]
```

Report the overturn count of agent-approved decisions. A rising rate means sign-off should go back to a person.

Go deeper: https://agentic-ai-qa-playbook.netlify.app/#lenses
