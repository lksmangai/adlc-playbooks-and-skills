# What grades a case, and when to trust a model that judges

A case is only as good as the thing that grades it. There are three kinds of grader. Use the cheapest one that can decide the question.

| Grader | Decides | Strength | Weakness |
|---|---|---|---|
| A program | Facts and structure: the record exists, the amount is right, the tools were called in order, the output fits its schema | Fast, cheap, the same every time | Rejects a right answer that is worded or reached differently |
| A model as judge | What a program cannot: tone, whether a reply is grounded in its sources, whether a summary left something out | Handles open-ended output | Varies between runs, has biases, and must be checked against people before it is trusted |
| A person | The cases that set the standard, and the sample that checks the other two | The reference | Slow and costly. Two people disagree more often than teams expect |

## Grade what happened, not what the agent said

- The outcome is the state of the world at the end: the row in the system of record, the file, the message sent. An agent that reports "payment posted" has made a claim. Read the ledger.
- Grade the path separately (`references/path-and-outcome.md`). A run can end in the right state by a route that must never be repeated.
- Do not require one exact sequence of steps where several are valid. Grade what was produced and the steps that are rules, and leave the rest free.
- A task with several parts may earn part credit in the quality figure. A must-not-happen case never does: it passed or it failed.
- Start every run from a clean environment. A file, a cache or a memory entry left by the last run makes two runs depend on each other, and the result stops meaning anything.

## Before a model judges anything

1. Take a few dozen to a hundred real outputs. Include the hard and borderline ones on purpose.
2. Have people who own the right answer grade them, with a short reason for each. Where two people disagree, settle it and keep the case: it shows where the rubric is unclear.
3. Run the judge on the same outputs. Report agreement with a figure that allows for chance, such as Cohen's kappa, and read every disagreement.
4. Fix the rubric, not the cases. Repeat until agreement is good enough for the decision the judge will drive. Write that bar down first.

Rules for the rubric:

- One question per judge. "Is every claim supported by a cited source?" can be answered. "Is this a good reply?" cannot.
- Ask for pass or fail, or for which of two is better. A score from 1 to 10 drifts.
- Let the judge answer "cannot tell", and send those to a person.
- Judge with a different model from the one being judged where you can. A model tends to prefer its own output.
- Known leanings to test for: longer answers, the first option shown, tidy formatting. Shuffle the order and see whether the verdict moves.

## Keeping a judge honest

- The judge's prompt and model version are pinned. Changing either is a measurement break: check agreement again before comparing with earlier results (**adlc-measure** covers the notice).
- On a calendar, a person grades a fresh sample of what the judge passed and what it failed. Record both error rates. A judge that only ever agrees is not being checked.
- A judge never decides a must-not-happen case alone. Those are graded by a program on the outcome.
- When a pass rate falls, read the runs before blaming the capability. The fault may be an ambiguous case, a grader that rejects a valid answer, or a broken environment.
- When a pass rate stays at the top for months, the set has stopped measuring. See `references/growing-the-set.md`.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#graders
