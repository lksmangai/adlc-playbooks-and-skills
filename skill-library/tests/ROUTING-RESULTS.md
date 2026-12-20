# Routing results

Whether an agent picks the right skill is the one thing the structural check and the script tests cannot show. It is measured by running the prompts in `routing-cases.json` in a real harness and scoring what loaded.

## How to record a run

1. Fresh session, library installed. Send each prompt alone, three times.
2. Write one line per run to a file: `{"prompt": "...", "selected": "adlc-debug"}` (`null` when no skill loaded).
3. `python3 tests/routing_score.py results.jsonl`
4. Add a row below. Keep the results file with the pull request that changed a description or the router.

A must-select prompt passes only when its skill loaded on every run. One pass in three is not a pass.

## Runs

| Date | Library version | Harness and model | Prompts passed | Failed prompts, and what was changed |
| --- | --- | --- | --- | --- |
| | | | | |

No run has been recorded yet. Until one is, the selection rate of this library is not known.
