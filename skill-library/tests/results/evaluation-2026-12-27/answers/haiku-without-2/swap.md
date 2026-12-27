No, the plan is not sound as written. It relies on the provider's word that the replacement is drop-in compatible, and it tests nothing before production.

The problems:
- Changing the model on Friday at 18:00 leaves no rehearsal. Any output or tool-call difference reaches live cases unseen.
- Watching dashboards on Monday means up to two days of unchecked behaviour, over a weekend when fewer people are reviewing.
- "Drop-in compatible" is a claim, not evidence. Compatibility covers the API, not the behaviour of the answers.

A sounder plan, given 10 days:
1. Run the eval set (smoke and full) on the replacement now, and compare it with the current model, including the path taken as well as the outcome.
2. Run a shadow or canary on a small share of live traffic, with the old model as fallback.
3. Set the switch for a weekday, with a named owner and a rollback step that has been rehearsed.
4. Watch the dashboards on the first day, not on Monday.
