# The practice register

Instructions, reviews and pull requests cite a practice **id**, not a document. A document can be wrong; an id carries a status and the command that proves it.

| Status | Meaning |
| --- | --- |
| ENFORCED | Verified, and a CI gate fails when it is broken |
| VERIFIED | Real, and the code demonstrably follows it. Evidence attached |
| PARTIAL | Sound, and followed incompletely. The gap is named |
| ASPIRATIONAL | Sound, stated somewhere, not yet true in code. Never cite it as shipped |
| REJECTED | Appears in a circulating document and is wrong for this codebase |

## Rules

- Two authorities only: the codebase, and the decision records. If a practice and the code disagree, the code is right and the practice is the bug.
- Before citing a practice as a reason, check its status. ASPIRATIONAL is a to-do, not a rule the code obeys.
- Moving a practice to ENFORCED needs the gate and a test that the gate fails.
- A measured figure never overwrites a target or a contracted figure. Write it alongside, with its sample size and the time it was taken.
- When a count in an instruction file changes, run the command that produces it and move the "counts verified" date.

## A row

```
| id    | practice                                   | status   | proof                                          |
| P-014 | Idempotency keys derive from the action    | ENFORCED | ci: run-scoped-key grep; tests/test_keys.py    |
| P-031 | Every Pod declares an eval block           | PARTIAL  | manifest ratchet: 4 in the baseline            |
```

Mapping to the readiness scale: ASPIRATIONAL is grade 1, PARTIAL is 1 to 2 by cell, VERIFIED is 2, ENFORCED with a proof seen red is 3.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#practicereg
