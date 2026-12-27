**No, the plan is not sound.** "Drop-in compatible" is the provider's claim, not evidence, and a Friday 18:00 change with checks on Monday leaves the weekend unwatched and no way to test the swap first.

**Instead, within the 10 days:**

1. **Now:** pin the replacement by version. Run the golden set against it in staging and diff it against the current model. Re-run every control, and each must still refuse.
2. **Before the change:** check routing, structured output, tool calling, tokens and p95 latency, and the fallback against written acceptance criteria. If any fail, keep the old route.
3. **Change:** on a weekday morning, not Friday evening, with the fallback re-tested that day and someone on call.
4. **Watch:** check the dashboards through the first day, not on Monday. Mark the swap as a measurement break.
5. **Keep** the old pin loadable until retirement.
