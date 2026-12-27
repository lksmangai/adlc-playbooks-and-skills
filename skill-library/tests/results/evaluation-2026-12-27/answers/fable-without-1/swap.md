No. Three problems:

1. **"Drop-in compatible" is the provider's claim about the API, not about your capability's behaviour.** Prompts, tool-call formatting, refusals, thresholds, latency and cost can all shift.
2. **Friday 18:00 then nobody looking until Monday** leaves an untested model unobserved in production all weekend.
3. **Dashboards show volume and errors, not wrong answers.**

Instead:

- This week, run your full answer key and adversarial cases against the replacement, comparing results, cost and latency with the current model.
- Fix what differs, then run it in shadow or on a small share of live traffic with reviewers sampling outputs.
- Cut over on a weekday morning with the team present and stop criteria agreed in advance.
- Finish several days before retirement. Rollback to the old model exists only until then, so decide now what you do if the new one fails afterwards.
