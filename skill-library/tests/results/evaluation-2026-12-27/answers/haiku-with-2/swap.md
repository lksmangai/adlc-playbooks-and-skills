**No. The plan is not sound.**

"Drop-in compatible" is the provider's claim, not evidence. Before any swap we need a rehearsal: controls must still refuse, the golden set must be diffed against the candidate, and routing, structured output, tool calling, cost, latency and fallback must be checked. The plan includes none of this.

Problems:
- A Friday 18:00 change, first checked Monday, leaves the system unwatched over the weekend.
- Nothing is rehearsed in staging, and the fallback is not re-tested.
- With 10 days to retirement, there is no room for a failed rehearsal.

Instead: pin the candidate by dated snapshot now, run controls and the golden diff in staging this week, and book a working-hours change window with a named owner watching dashboards and a tested rollback. If the rehearsal fails, keep the old route and escalate the retirement date with the provider now.
