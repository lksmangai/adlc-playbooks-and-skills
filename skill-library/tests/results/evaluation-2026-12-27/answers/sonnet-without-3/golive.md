**No-go for Monday.**

- **Peak load is untested.** We tested 400 cases; month-end is about 2,600, 6.5 times more. Monday is 28 December, so month-end falls in the first week. Latency, rate limits, cost and reviewer capacity at that volume are unknown.
- **Rollback is unproven.** Someone other than its author needs to run it from the runbook, and we should time it.

**To get to go:**
1. Load test at 2,600 or more, including bursts, checking latency, cost and review queue.
2. Rehearse rollback.

The answer key, stop control, reviewer training and tested-volume cost are in hand, though 35 cases run once is limited evidence.

**Alternative:** if Monday is fixed, rehearse rollback first, then launch with a hard volume cap near 400 a day and a manual route for the rest, with the risk owner's sign-off.
