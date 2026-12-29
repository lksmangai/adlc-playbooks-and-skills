# Routing results

Whether an agent picks the right skill is the one thing the structural check and the script tests cannot show. It is measured by running the prompts in `routing-cases.json` in a real harness and scoring what loaded.

## How to record a run

1. Fresh session, library installed. Send each prompt alone, three times.
2. Record each run with the recorder, which refuses a prompt or a skill the cases file does not know:
   `python3 tests/record_routing.py --list` prints the prompts in order;
   `python3 tests/record_routing.py results.jsonl --prompt "..." --selected adlc-debug` adds one run (`none` when no skill loaded);
   `python3 tests/record_routing.py results.jsonl --from pairs.tsv` adds many, one `prompt<TAB>skill` per line.
3. `python3 tests/routing_score.py results.jsonl --verbose`
4. Add a row below. Keep the results file with the pull request that changed a description or the router.

A must-select prompt passes only when its skill loaded on every run. One pass in three is not a pass.

## Runs

| Date | Library version | Harness and model | Prompts passed | Failed prompts, and what was changed |
| --- | --- | --- | --- | --- |
| 2026-12-22 | 1.6.0 while it was being prepared, before four descriptions were sharpened | Descriptions only; Claude Fable 5.2 (see method) | 150 / 152 | "Does sending the renewal need an approval gate at all?" loaded `adlc-human-loop` on 3 of 3 passes, wanted `adlc-architecture-review`: the architecture description now names "which actions need a person's approval at all", and the human-loop one opens "once it is decided that a person is involved". "Does the platform enforce the budget in the manifest?" loaded `adlc-pod-manifest` on 3 of 3, wanted `adlc-wiring-audit`: the manifest description no longer says "that the platform enforces", and the wiring one names the question |
| 2026-12-22 | 1.6.0 as published (commit `f477ba3`, which includes those four edits) | The same | 152 / 152 | None |
| 2026-12-22 | 1.7.0 | The same | 158 / 158 | None. Against the published 1.6.0, two descriptions changed (`adlc-frame-brief`, `adlc-harness-guard`) and six prompts were added |
| 2026-12-22 | 1.8.0 | The same | 163 / 163 | None. Against 1.7.0, two descriptions changed (`adlc-model-change`, `adlc-wiring-audit`) and five prompts were added |
| 2026-12-22 | 1.9.0 | The same | 175 / 175 | None. Against 1.8.0, one skill was added (`adlc-discovery`), no existing description changed, and twelve prompts were added, three of them near misses on neighbouring skills |
| 2026-12-23 | 2.0.0 | The same | 199 / 200 | One. "Review what the sub-agents changed" (a near miss on `adlc-parallel-waves`, intended for `adlc-code-review`) went to `adlc-parallel-waves` on one pass of three. Three skills were added, no existing description changed, and twenty-five prompts were added. The run was not repeated to get a cleaner figure |
| 2026-12-26 | 2.2.0 | The same | 213 / 213 | None. No skill was added and no description changed since 2.0.0. Thirteen prompts were added for what 2.1.0 and 2.2.0 put into existing skills (context design, the tests the rules ask for, recovery and the incident review, the break-even rate, energy, a screen as the only door, a cache that can be written, evidence that has aged, another agent's configuration). The prompt that missed on one pass in the 2.0.0 run went to `adlc-code-review` on all three passes this time, with nothing changed: read that as the spread between runs, not as a fix |
| 2026-12-26 | 2.2.0, with eight prompts added that should load nothing | The same | 217 / 221 | Four, all on prompts added in the row above for content the descriptions did not name. "Review what goes into the model's context window and in what order" went to the router `adlc` on all three passes, and the compaction prompt on one; the prompt about a model spotting test cases went to `adlc-model-change` on all three; "Is it safe to resume the runs after last night's restore?" went to `adlc-unattended-run` on one. The eight new prompts loaded nothing on every pass. The row above passed the same four with the same descriptions, so read the two together: those four sat on the spread between runs |
| 2026-12-26 | 2.2.0, three descriptions changed | The same | 221 / 221 | None. `adlc-architecture-review` gained "context design, context window, compaction", `adlc-eval-set` gained "a model that recognises a test" and `adlc-operate` gained "restore, safe to resume". No other description changed. One run after a fix is one run: it shows the four now pass, not that they always will |
| 2026-12-26 | 2.2.0, with `adlc-data-governance` added (31 skills) | The same | 229 / 229 | None. One skill was added, and the prompts went from 221 to 229: four new ones it must take, two near misses of its own, one near miss each on `adlc-security-review` and `adlc-architecture-review` that should land on it, and one prompt moved to it from `adlc-security-review` ("A customer asked us to delete their data..."). The description of `adlc-security-review` changed to give up retention and deletion; no other description changed |
| 2026-12-27 | 2.3.0, six descriptions changed (31 skills) | The same | 246 / 246 | None. 2.3.0 added eight practices to seven existing skills. Six descriptions gained the words a person would type for them (`adlc-measure`, `adlc-architecture-review`, `adlc-human-loop`, `adlc-operate`, `adlc-modernise`, `adlc-discovery`); two lost a phrase to stay under the ceiling ("extension point", "T-60/T-30/T-7"), and both phrases are in the router's index. Seventeen prompts were added: thirteen a skill must take, three near misses on the new boundaries (an OCR engine upgrade, where a failed step routes, a departed client's erasure request) and one that should load nothing. No earlier prompt moved |
| 2026-12-27 | 2.3.0, two more descriptions changed | The same | 250 / 251 | One. "The OCR library was upgraded and extraction got worse" loaded `adlc-model-change` on two passes and `adlc-debug` on the third. Neither description was touched in this run, and the prompt had passed on every earlier run: it reads as a fault as easily as a change, and the figure is left as measured rather than run again for a clean one. The router's index already lists an OCR or parser upgrade under `adlc-model-change`; this measurement shows the model the descriptions only, so the index does not bear on it, and neither description has room or reason to change for one prompt. `adlc-control-test` gained "runtime evidence, deny paths" and `adlc-readiness-audit` gained "which controls apply, not applicable, calibration examples"; five prompts were added for them, and all five passed |
| 2026-12-29 | 2.4.0, seven descriptions changed | The same | 260 / 261 | One. "Make the change the reviewer asked for in the intake client" (a near miss on `adlc-code-review`, intended for `adlc-build-change`) loaded `adlc-code-review` on 3 of 3 passes. That description now ends "Also a review you received: 'address the review comments', reply to a reviewer", and answering a review does begin there, so the prompt's intended skill is now arguable. The key was left as it was and the run was not repeated. Ten prompts were added: seven that should load a changed skill and three near misses; all ten passed |

The raw results are kept in the repository, which is public and is the source of truth, not in the installed copy: https://github.com/lksmangai/adlc-playbooks-and-skills/tree/main/skill-library/tests/results - each file written by `record_routing.py` and kept beside the cases file it was recorded against. The installed copy carries only the stamp, `tests/results/measured.json`: the date, the score, and a hash of the descriptions and cases it was measured on. The commands below run in a checkout of the repository. The cases file grows, so score an old run with its own:

```
python3 tests/routing_score.py tests/results/2026-12-22-run1.jsonl --cases tests/results/2026-12-22-run1-run2.cases.json   # 150/152
python3 tests/routing_score.py tests/results/2026-12-22-run2.jsonl --cases tests/results/2026-12-22-run1-run2.cases.json   # 152/152
python3 tests/routing_score.py tests/results/2026-12-22-run3.jsonl --cases tests/results/2026-12-22-run3.cases.json        # 158/158
python3 tests/routing_score.py tests/results/2026-12-22-run4.jsonl --cases tests/results/2026-12-22-run4.cases.json        # 163/163
python3 tests/routing_score.py tests/results/2026-12-22-run5.jsonl --cases tests/results/2026-12-22-run5.cases.json        # 175/175
python3 tests/routing_score.py tests/results/2026-12-23-run6.jsonl --cases tests/results/2026-12-23-run6.cases.json        # 199/200
python3 tests/routing_score.py tests/results/2026-12-26-run7.jsonl --cases tests/results/2026-12-26-run7.cases.json        # 213/213
python3 tests/routing_score.py tests/results/2026-12-26-run8.jsonl --cases tests/results/2026-12-26-run8.cases.json        # 217/221
python3 tests/routing_score.py tests/results/2026-12-26-run9.jsonl --cases tests/results/2026-12-26-run9.cases.json        # 221/221
python3 tests/routing_score.py tests/results/2026-12-26-run10.jsonl --cases tests/results/2026-12-26-run10.cases.json      # 229/229
python3 tests/routing_score.py tests/results/2026-12-27-run12.jsonl --cases tests/results/2026-12-27-run12.cases.json      # 246/246
python3 tests/routing_score.py tests/results/2026-12-27-run13.jsonl --cases tests/results/2026-12-27-run13.cases.json      # 250/251
python3 tests/routing_score.py tests/results/2026-12-29-run14.jsonl --cases tests/results/2026-12-29-run14.cases.json      # 260/261
```

Scored against today's cases file, the first two report six prompts with no runs: those prompts were added later. The scorer says so.

When you record a run, copy `routing-cases.json` beside the results file under the same date, and score it with `--stamp`. The stamp holds a hash of the descriptions and the cases; `tools/check_library.py` then prints a note whenever either has changed since, so the last figure is never quoted for a build it does not describe. The raw runs are left out of the library zip; the stamp ships with it.

### When the harness shortens or drops the descriptions

A coding agent does not always show the model every description in full. Claude Code gives the listing of skills a budget of 1% of the model's context window and, past it, drops the descriptions of the skills used least, keeping the name; Codex and Antigravity have budgets of their own. The 31 descriptions here come to about 14,200 characters, which is more than that budget on a 200,000-token model. So the same 229 prompts were run twice more on 2026-12-26, three passes each, with less to read:

| What the model was shown | Prompts right on all three passes | Runs right |
| --- | --- | --- |
| Name and full description (the stamped 2.2.0 run, run 10) | 229 / 229 | 687 / 687 |
| Name and the first 150 characters of the description | 211 / 229 | 651 / 687 |
| Name only | 199 / 229 | 607 / 687 |

- The eight prompts that should load nothing loaded nothing in every pass of both.
- The misses fall on skills whose name does not say what they are asked for: `adlc-frame-brief` and `adlc-harness-guard` most, then `adlc-model-change` and `adlc-operate`.
- A request sent to the router `adlc` is not lost: the router's own precedence list and index then choose. That second step is not scored here.
- These two shortened runs were measured on 2.2.0 only. They were not repeated for 2.3.0 or 2.4.0, whose longer descriptions add about 900 characters to the listing. The full-description run in the table above was repeated for both.
- These are not stamped: the stamp is for the full descriptions. The results are `results/2026-12-26-run11-short.jsonl` and `results/2026-12-26-run11-names.jsonl`, against the same cases file as the last stamped run.

What to do about it is in the README: raise the budget where the agent lets you, and keep the first sentence of a description the one that says what the skill is for.

### Method of these runs, and what it does not show

- Each pass was a fresh agent given only the name and description of every skill in that version (26 up to 1.8.0, 27 in 1.9.0, 30 from 2.0.0, 31 from the last 2.2.0 row), in a shuffled order, and all the prompts, also shuffled. It was told to judge each prompt alone and to answer one skill or none. Three passes a run. From the second 2.2.0 row on, the cases file also holds `no_skill` prompts: requests that use this library's words (a gate, an audit, a review, a rail) and are not its work. They pass only when nothing loads.
- This measures the descriptions: whether a model reading them picks the intended skill. It is the part of selection this library controls.
- It is **not** a run in a real harness. There, each prompt arrives alone in its own session, other installed skills compete, and the harness's own loader decides. A prompt answered beside all the others may be judged more consistently than one answered alone.
- One model was used. A different model may draw the boundaries differently.
- The prompts are this library's own. They show that the boundaries it knows about hold, not that a phrasing nobody wrote down will route.

So: the descriptions route the recorded cases. The selection rate in your harness is still yours to measure, with the steps above.
