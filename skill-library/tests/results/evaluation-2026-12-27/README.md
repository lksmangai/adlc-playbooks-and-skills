What is here: the twelve tasks (`*.TASK.txt`), the rubric as written before any run (`RUBRIC.md`), every answer
(`answers/<model>-<with|without>-<run>/<task>.md`, with the order each agent took them in `ORDER.txt`), and the scoring:
`scores/s1-*.json` and `scores/s2-*.json` are the two scorers' own files, keyed by the shuffled number each answer was
shown under; `scores/KEY.json` maps those numbers back to the runs; `scores/FINAL.json` is the score used, with the four
adjudicated answers named. Scorer 1 could not write its files for three tasks (unattended, erasure, golive); it reported one
score for all 54 of those answers (the bad line absent, the good line present), which is what FINAL.json uses for it.
