No. "Drop-in compatible" covers the interface, not your behaviour, and a Friday 18:00 switch watched on Monday leaves a weekend unobserved.

Instead, within the 10 days:
1. Now: run your eval set on old and new, side by side, including tool calls, refusals, output format, latency and cost. Set pass thresholds first.
2. Shadow or canary on live traffic, with irreversible actions disabled in shadow.
3. Switch early in a working week, days before retirement, with someone named to watch.
4. Agree rollback triggers and rehearse the rollback. Rollback dies on retirement day, so also decide the fallback: manual handling or pausing the capability.
5. Record the exact model version, not an alias.

If there's no eval set, build a small one from real cases today.
