# The review queue

Work that pauses for a person lands in a queue. The queue is where the capability's judgement is lent to a human, so it is designed, not left as a list of paused runs.

## What a row says

| Rule | Why |
| --- | --- |
| **A row names the business object, not the machinery** | The account, the policy, the claim - never the model, the node or the run id. Those are one click away |
| **The clock is the business deadline** | When the customer or the regulator needs an answer, not how long the run has been paused |
| **A far-off date is not a deadline** | Something due in a year is not shown as urgent because it has a date |
| **A missing fact is shown as missing** | Never filled with a plausible value so the row looks complete |
| **Each kind of pause asks its own question** | "Is this the right account?" and "May we send this?" are different decisions, and are worded differently. Not one generic "Review" |
| **The reason is the comparison that was made** | "Confidence 0.71 is below the 0.85 bar for payments", rendered from the condition that was evaluated - not "low confidence" |

## How it is ordered

1. **Consequence first.** What happens if nobody decides outranks how recently it arrived.
2. **Then the deadline.**
3. **Then money**, to break a tie.
4. **Age last.** Oldest-first alone starves the urgent.

## How it keeps the load honest

- **The same question is asked once.** If twelve runs wait on one fact, one row asks for it.
- **Deciding once releases every run behind it**, and each records the decision it was released by.
- **Work a person started is never folded into someone else's.** Merging is for the agent's questions, not for people's cases.
- **The counts are the ones the business asks for**: waiting, overdue, decided today, by whom. Counters match what is stored; check them against a query.
- **Quiet when it works.** A run that succeeds raises nothing. A notice appears only when something needs a person.

## What a paused run tells its caller

A run that pauses is a result, not an error and not a success. Whatever started it is told: not finished, what is being asked, who decides, by when - and that the caller cannot make that decision.

## Checks

1. Make the same low-confidence fact block five runs. One row appears. Decide it. Five runs resume.
2. Put a high-consequence item behind twenty recent trivial ones. It is at the top.
3. Remove a fact a row depends on. The row shows it as missing.
4. Read ten rows aloud to someone who does the work. Each one tells them what to decide without opening it.
5. Count decisions per reviewer per hour at expected volume. Past the point where each is read, change the volume or the rung.
6. State the queue's capacity: reviewers at the peak, with one away. Write the trigger beforehand: when the oldest item is older than its deadline allows, or the backlog passes what the people on shift can read, intake slows or the capability steps down a rung. A queue nobody can clear is approval by default with a delay.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#reviewqueue
