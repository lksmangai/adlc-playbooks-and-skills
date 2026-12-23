# Load and cost: test conversations, not requests

A load test built for ordinary software sends one short request many times. An agent differs in three ways.

- **Context grows.** A late turn carries every earlier one. It is slower and costs several times the first. Drive whole conversations of realistic length.
- **The path varies.** The same input can take two tool calls or twelve. Report the spread.
- **Other people's limits are yours.** The model provider and each tool have rate limits and quotas.

## Plan

1. **Volume.** Use the peak measured in discovery or from the system's own count, not the average. Add headroom and say how much.
2. **Mix.** Use real inputs in their real proportions, including the long and awkward ones. A sample chosen for being tidy will pass.
3. **Shape.** Whole cases from start to finish, with the number of turns live work has.
4. **Environment.** The same model, tools and limits as live. Where a tool cannot be called at volume, stand in a copy that answers at the real tool's speed, and say so.
5. **Ceilings on.** Run with the budget and step ceilings switched on. A test with them off measures a system nobody will run.
6. **Stop line.** Write, before the run, the figures that would mean no-go.

## Measure

| Measure | Why |
|---|---|
| Time to finish a case, at the median and the slowest twentieth | People wait in the slowest twentieth |
| Cost for each completed case and for each conversation | Cost for each request hides the cases that loop |
| Share of cases that hit a limit, and what happened | Queue, shed or fail, as designed, or an error |
| Steps and tool calls for each case | A rise is the first sign of a loop |
| Failures and timeouts | Each one is a case someone will redo by hand |
| Quality on the smoke set while under load | Timeouts and cut context change answers |

## Report

State the volume, the mix, the conversation length, the environment and the date beside every figure. Report what could not be reproduced at volume. Do not extrapolate from a small run to peak: say the run was small.

If the stop line was reached, say so first.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#loadcost
