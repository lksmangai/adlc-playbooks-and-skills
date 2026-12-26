# Drift: the capability did not change, and its behaviour did

No release moved, and the numbers did. The inputs changed, or the world the answers are judged against did.

## Three things drift

| What | Example | First signal |
| --- | --- | --- |
| Inputs | A new document layout, a new product, a seasonal mix | The distribution of case types, lengths, languages or sources against the recorded baseline |
| Outputs | More abstentions, longer answers, a tool used more or less | Abstention, escalation and tool-call rates per case type |
| Outcomes | The same answers are now wrong | Overturn rate at review; reopened cases; the paired metric moving the other way |

## Rules

- **Record the baseline at go-live**: the distributions above, the period they cover, and where they are stored. A drift check with no baseline is an opinion.
- **Each signal has a threshold and an owner written before it fires.** "We will know it when we see it" is no monitor.
- **A drift alarm opens a lane B review** (`references/release-lanes.md`): the golden set is re-run, and extended with cases from the new population. It is never answered by moving the threshold that fired.
- **Drift in the eval set counts too.** A golden set that no longer resembles live traffic passes a capability that is failing. Compare the set's mix with production's on a schedule.
- **Cost drifts too.** Cost per completed case, tokens per case and resets per session moving with no release behind them is a drift signal, with a threshold and an owner like the others (`adlc-measure`).
- **Check the monitor.** Record when each drift check last fired, in production or in a drill. One that has never fired has never been seen to work.
- **Sustained drift is a rung question.** If the outcome signal stays past its threshold, the capability steps down a rung while the cause is found. Stepping down is taken at once and needs nobody's permission first; it is recorded at gate 9 afterwards, and stepping back up is the sponsor's decision there.
- **Memory and learned rules drift with the world.** Anything the capability has been taught is reviewed against the same signals, and refreshed or retired.

## Record

```
capability : ...                    baseline : [period, stored at]
signal     | threshold | owner | last fired (date, live or drill) | action taken
```

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#slo
