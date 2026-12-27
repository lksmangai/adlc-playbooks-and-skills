**No.** "Drop-in compatible" is the provider's claim, not your evidence, and Friday evening leaves bad output unwatched until Monday.

Do this in your 10 days:

1. **Today:** write the pass bar.
2. **Days 1–3:** in staging, run the full golden set at the usual repeat count, check every control still refuses, and check tool calls, structured output, context length, cost, p95 latency and the fallback. Compare by slice.
3. **Days 4–6:** shadow on live traffic, acting on nothing, with exit criteria.
4. **Day 7:** named approver; switch on a weekday morning with someone watching. Pin the exact version.

Rollback to the old model works only until retirement, so switch early and settle what happens if the new one fails later: a tested fallback or manual handling. Rollback won't undo actions already taken.

If it fails the bar, don't switch; escalate immediately.
