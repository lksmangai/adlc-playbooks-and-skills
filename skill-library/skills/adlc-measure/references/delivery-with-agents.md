# Reading a delivery number once agents write much of the code

More code is not more delivered. When agents write faster than people can check, the number that rises is output and the queue forms at review. Read every delivery figure with that in mind.

## Seven conditions that decide whether AI helps

Large surveys of software teams find that AI amplifies what is already there: a team with fast feedback gets faster, and a team with slow review gets a longer queue. The DORA research names seven conditions that go with a good result. Check them before reading a productivity figure, and report the ones that are missing beside it.

| Condition | What to look for | Where this library covers it |
|---|---|---|
| A clear, stated position on AI use | People know what is allowed, with which tools and on which data | **adlc-controlled-document**, **adlc-harness-guard** |
| A healthy data ecosystem | Internal data is good enough, reachable and owned | **adlc-architecture-review** (data readiness) |
| Internal data the AI can reach | The agent has the organisation's own context, safely | **adlc-codebase-onboard**, the profile and code map |
| Strong version control | Small, frequent commits; rollback is used and works | **adlc-build-change** |
| Small batches | A change small enough to review in one sitting | **adlc-build-change**, **adlc-code-review** |
| A focus on the user | The outcome for the user is measured, not only the output | The outcome dimension on the metric card |
| A good internal platform | Shared guard rails, so each team does not build its own | **adlc-harness-guard**, **adlc-pod-manifest** |

Do not turn the seven into a score.

## Where the queue forms

| Number | Pair it with | What a bad reading looks like |
|---|---|---|
| Changes merged per week | Time a change waits for its first human review | Merges up, waiting time up more |
| Size of a change, in lines and files | Share of changes over the size a person can read in one sitting | The median looks fine and the tail is unreadable |
| Share of changes written mostly by an agent | Share of those reviewed by a person who is not the author, and not only by another agent | "Reviewed" means another model agreed |
| Review time per change | Defects that escaped review, by severity | Review got faster and more escaped |
| Rework within two weeks of merge | The same, split by who wrote the change | A rise that the merge count hides |

Report these for the team and the pipeline. Never for a person.

## Cost per accepted outcome

- Cost per accepted outcome is the cost of every attempt, divided by the outcomes a person or a check accepted. Failed and abandoned attempts stay in the cost.
- Put it simply: cost per attempt divided by the success rate. At 2.00 an attempt and half accepted, an outcome costs 4.00.
- Fully loaded: model calls, tool calls, retries, the review time of people, and the platform. A figure with only tokens in it is a part.
- Report it as a range across a period, with the number of outcomes behind it.
- Attribute spend to a capability and an owner before trying to reduce it. What cannot be attributed cannot be managed (`references/spend-leaks.md`, leak 7).
- A falling price per token is not a budget. Agents use more tokens per task each year, and the bill follows use.

## Review capacity is a measure

A person in the loop is a resource with a limit. Report it beside every automation figure, or the automation figure is half a number.

| Measure | Count | Its pair |
| --- | --- | --- |
| Review minutes for each case | From the run record, at the rate cases really reach a person | Overturn rate: fast review that agrees with everything is not review |
| Age of the oldest item waiting | At the peak, with one reviewer away | Decisions reversed later |
| Share of cases escalated, and share nobody resolved | By risk class and by kind of document | Straight-through rate |
| Disagreement between two reviewers on the same case | A sample, monthly | Time to decide |
| Cost of review, appeals, contact and remediation for each completed case | In the cost of the case, not in overhead | Cost per completed case without them |

- Never report a straight-through rate alone. Its pairs are the rate at which accepted cases were later found wrong, and the age of the queue.
- Write the trigger beforehand: when the oldest item is older than its deadline allows, intake slows or the capability steps down a rung (**adlc-human-loop**, review queue).
- Segment before averaging. A queue that is fine on average can be failing on one kind of case.
- Measure the queue and the system. Never an individual reviewer.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#reviewcapacity

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#costpercase
