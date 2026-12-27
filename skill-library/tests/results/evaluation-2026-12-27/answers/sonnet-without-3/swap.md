No. "Drop-in" means the API accepts it, not that it behaves the same. A Friday evening switch leaves it unwatched all weekend, and dashboards may not show wrong decisions.

With 10 days there's time to do it properly:

1. **Now:** run the eval set on both models, including tool calls, refusals, injection cases, latency and cost. Agree pass thresholds first.
2. **Next:** fix any failures, then shadow or replay recent real traffic, with side effects disabled.
3. **Around day 5–7:** canary a small share early on a working day, with someone watching and sampling outputs. Widen in steps.
4. **Before switching:** name an owner and rollback triggers.

Rollback only works until the old model is retired. Agree a fallback for after that, such as human handling or pausing the agent.
