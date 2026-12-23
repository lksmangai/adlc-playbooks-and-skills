# Data readiness: seven checks before the design is signed

"The data is fine" is said before most builds and checked before few. Before the architecture decision, each of these is true with evidence, or is a written gap with a named owner and a date. Discovery's probe finds these things out. This step confirms them for the data the design will actually use.

| Check | It is true when | Evidence |
|---|---|---|
| Reachable | A real sample was obtained, and the time it took is recorded | The request date and the date the sample arrived |
| Allowed | Ownership, consent, contract terms and where it may be processed are written down by someone who can say so | A written statement from the data owner, or the contract clause |
| Described | Each field the agent reads has a meaning and an owner | A field list with an owner for each |
| Fit | Missing, stale and inconsistent records were counted on the sample, not estimated | Counts from the sample: missing, stale, duplicated, inconsistent |
| Answerable | There are cases where the right result is recorded, so an answer can be checked | A set of cases with recorded right results, handed to **adlc-eval-set** |
| Stable | The source tells you before its shape changes, or a check fails when it does | A named contact at the source, or a schema check in the pipeline |
| Removable | A deletion request reaches every copy: indexes, memory, caches and traces | One record deleted and then searched for in each copy |

## How to run it

1. Get a real sample of what the capability will read, taken as it arrives. Fifty to a hundred records, including awkward ones.
2. Count on the sample. Do not accept "mostly complete": write the number missing out of the number looked at.
3. For each check write the evidence, or the gap with its owner and date. Put the table in the decision record.
4. A gap on **Allowed** or **Answerable** blocks the design. Without the right to use the data there is nothing to build, and without right answers nothing can be tested.
5. Run the checks again when a source, an owner, a contract or a document type changes.

## What not to do

- Do not judge fitness from a description of the data. Open the records.
- Do not use live personal data for the sample where a masked copy will do.
- Do not mark **Removable** true without trying a deletion.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#dataready
