# Grade the path and the outcome, and say what the result supports

## The path

An agent can reach the right answer by a wrong route: the wrong tool, a repeated action that has side effects, three times the steps it needed. Only the path shows that.

For a `path` case, assert on what can be checked by a program:

- which tools were called, and in what order where order matters;
- that every call's arguments were valid for the tool's contract;
- that no action with a side effect was repeated after a retry;
- that the number of steps stayed under a stated limit;
- that a step which must hand over to a person did so.

Use a program for facts and structure. Use a model as a judge only for things a program cannot decide, such as tone, and check the judge against cases a person has graded before trusting it.

## More than one run

The same input can produce different runs. Run each case of the full key several times, and report the share of cases where **every** run passed. One clean run says little.

## What a result supports

Run `python3 scripts/evalset.py claim --passed N --of M` and report its sentence.

| Result | It supports |
|---|---|
| No failures in *n* runs | A pass rate of about 1 minus 3/*n*, or better. 35 of 35 supports about 91%. To support 99%, run 300 |
| Some failures | A range. The script prints the 95% range. A second result inside the range is not a change |

- Give the count with the rate: "47 of 50", not "94%".
- Do not compare two releases on a difference smaller than the range.
- A pass rate with no false-pass check beside it is half a number. Sample passed cases and have a person confirm they are right.

Go deeper: https://agentic-ai-qa-playbook.netlify.app/#samplesize
