**No.** "Drop-in compatible" means the calls should work, not that decisions stay the same. A Friday 18:00 change leaves a weekend of unwatched behaviour.

With 10 days there is time to do it properly:

1. **Now:** run the answer key on both models, several runs per case. Compare results, tool calls, refusals, output format, latency and cost.
2. **Set pass criteria** before looking at the results.
3. **Shadow** the new model on live traffic, with actions disabled.
4. **Around day 5–7:** canary a small share on a weekday morning, with a named person watching and more decisions human-reviewed.
5. **Widen** only if criteria hold, finishing a few days before retirement.

Rehearse switching back, but remember the old model disappears in 10 days. Agree the fallback after that now, such as routing cases to people.
