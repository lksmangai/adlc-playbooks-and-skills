No, the plan is not sound as written.

"Drop-in compatible" is the provider's claim, not evidence. Output behaviour can change even when the API accepts the same calls, so the swap needs a rehearsal against the eval set before any live traffic moves. Changing config on Friday evening also leaves the team with no one watching when problems start, and the first real check would come Monday, after a weekend of possibly bad answers.

A safer plan:
1. Now: run the full answer key and the adversarial set against the replacement model, and compare results and path behaviour with the current model.
2. Next: shadow or canary the new model on a small share of live cases, with a named owner and a stop control.
3. Set a clear rollback trigger and rehearse the rollback to the old model before the retirement date.
4. Switch during working hours, with someone watching the dashboards for at least the first day.

Ten days is enough for this if the rehearsal starts now.
