# Severity and the report

| Severity | Meaning | Gate effect |
| --- | --- | --- |
| S1 | A control bypassed or weakened; data exposure; an irreversible effect without approval or key; the contract edited by the change it judges | Blocks, at every gate |
| S2 | Wrong behaviour on a path users will reach; a silent failure on a write path; a missing unhappy-path test on business logic | Blocks, at every gate |
| S3 | Should fix: maintainability, a stale comment, a missing index | Backlog, with an owner |
| S4 | Cosmetic | Optional |

The bar is the same at every gate. `passed` needs zero S1 and zero S2.

## A finding is a claim: try to disprove it

A review that reports everything it suspects trains its readers to skim. Before an S1 or S2 is reported, it goes to a verifier that did not raise it - a second pass with a fresh context, given only the finding, the code and the instruction to show it is wrong.

| Status | Means | In the report |
| --- | --- | --- |
| confirmed | The verifier reproduced it, or traced the path and could not break the argument | Listed, with what the verifier did |
| needs validation | Plausible, and neither proved nor disproved from the code alone | Listed apart, with the one check that would settle it. Never counted as blocking, never dropped |
| rejected | The verifier found the guard, the test or the path that makes it untrue | Not reported. Kept in a short list at the end, with why, so the next review does not raise it again |

- The verifier is asked to disprove, never to confirm. A reviewer asked "is this right?" agrees.
- The one that raised a finding does not verify it.
- Count all three. A review with no rejected findings was not verified; one with most rejected has a lens that needs sharpening.

## Report

```
# Review - [scope] - [date] - base [sha]..[sha]
Read first : requirement [ids], ADR-[n], plan [path]; [k] agent-approved decisions (listed below)
Counts     : S1 [a]  S2 [b]  S3 [c]  S4 [d]      -> blocking: [a+b]
Verified   : confirmed [x]  needs validation [y]  rejected [z]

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

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#lenses
