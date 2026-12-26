# Where the person sits: before the action, beside it, or after it

"Human in the loop" names three different arrangements. A design that does not say which one it means gets the weakest.

| Mode | The person | Fits | The surface it needs |
| --- | --- | --- | --- |
| **In the loop** | Decides each case before the effect lands | Recommend; Act with approval (rungs A1-A3) | The approval surface, `references/approval-surface.md` |
| **On the loop** | Watches a stream that acts by itself, can stop it, and reviews a sample and every exception | Act within guardrails (A4) | A queue of exceptions and samples, a stop control, a regular report |
| **Out of the loop** | Sets the policy and audits outcomes afterwards | A5, rare | The audit and the policy change record |

The mode is a consequence of the rung, and the rung is capped by the weakest rail. A surface cannot grant a mode the rung does not allow.

## What on-the-loop owes

Moving a person from approving each case to watching the stream removes a control. These replace it.

| Owed | Rule |
| --- | --- |
| A sample, not only exceptions | A stated share of runs the system thought were fine is reviewed. Exceptions alone show what the system doubted, never what it got wrong with confidence |
| The sample is drawn by a program | Fixed rate, stratified by risk class, chosen before the outcome is known. Never "a few that look interesting" |
| A stop within reach | One action pauses the capability for that population; who may use it is named; it has been used in a drill |
| An overturn rate | Share of sampled runs the reviewer would have decided differently. It is the number that says whether this mode is still safe |
| A way back | A written threshold on the overturn rate or on exceptions returns the capability to in-the-loop without a meeting. Returning needs nobody's permission; going forward again is a rung decision |
| Staffing | Reviews per person per hour at expected volume, and what happens to the sample when that person is away |

## Oversight wears out

A person who approves a hundred correct proposals approves the hundred-and-first without reading it. A person who no longer does the work loses the skill to judge it. Both happen to careful people, and a richer screen does not prevent either: more to read usually means faster approval. Design for it.

| Measure | Rule |
| --- | --- |
| A high approval rate is not evidence of quality | Read it beside the overturn rate from an independent sample. Never use it alone to argue for a higher rung |
| Known-wrong cases in the queue | On a calendar, cases with a planted fault are put through the normal queue. The share that reviewers catch is reported. The reviewers know the practice exists, not which cases |
| Decisions faster than a read are counted | A decision made faster than the case can be read is counted, and never blocked: a minimum review time produces theatre. A rising count is a finding about the load, not about the person |
| Fewer, better questions | Low-risk cases are settled by a written policy, not by a prompt each time. A person is asked only where their answer can change the outcome |
| The one thing to check | The screen shows the real operands and names the check this decision needs. It does not show everything the system knows |
| Practice | Reviewers still do a share of the work by hand, so that they can tell a wrong result when they see one |
| Limits on a shift | Reviews per person per hour and per shift are set from what was measured, and the queue respects them |

The people who receive the result share in the oversight. Tell them what the capability can and cannot do and how to say a result is wrong (`references/disclosure.md`, and **adlc-go-live** for the route).

## Routing a case to the right mode

- By what the action can do, not by how confident the model is: irreversible, external or above a value limit goes in-the-loop at every rung.
- A case the system abstains on, or that breaks a rule, is an exception. An abstention may go to a person; a violation is refused and recorded, never offered for approval.
- First of a kind - a new counterparty, a new document type, the first run after a release - goes in-the-loop until a stated count has passed review.
- A run paused for a person tells its caller so (**adlc-architecture-review**, exposure).

## Checks

1. Ask where a named run from yesterday was seen by a person. "It would have been flagged" is not an answer.
2. Pull the sample for one day. Count it against the stated rate.
3. Ask who can stop the capability at 02:00, and when they last did it in a drill.
4. Read the overturn rate for the last four periods beside the threshold. No threshold written down is the finding.
5. Ask for the catch rate on planted cases, and the date of the last batch. "We trust our reviewers" is not a rate.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#oversightwords
