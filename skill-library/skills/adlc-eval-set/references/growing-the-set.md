# Growing the set, and keeping it honest

A key that has not changed since launch grades the capability that was shipped. Live work drifts away from it.

## Every incident becomes a case

When an incident closes:

1. Write the input that went wrong as a case, with `source` set to the incident id.
2. Ask whoever owns the right answer for the expected result. Do not copy the fix's output into `expected`.
3. Put it in `regression`. Run it against the unfixed version once and confirm it fails.
4. Ask for the key to be approved again, then run `evalset.py lock`.

Do the same for a wrong result reported by a user, and for a finding from a red-team exercise.

## Samples from live work

On a calendar, take a sample of real cases as they arrived, have a person grade them, and add the ones that teach something: a new kind of input, a new exception, a disagreement between graders. Record the sample's size and dates.

## When to rotate

- **The key is saturated.** Every case passes, and has for months. Add harder cases from live work. Do not retire the old ones from regression.
- **The key has leaked.** Held-out cases were used to tune a prompt or a model. Replace them, and say so in the gate evidence.
- **The work changed.** A new product, rule or document type. Add cases before the change goes live.

## Retiring a case

A regression case leaves only through `retired`:

```json
{"id": "C-031", "reason": "the tool it exercised was removed in release 14", "by": "R. Iyer"}
```

The checker refuses a retirement with no reason or no named person. "It keeps failing" is not a reason.

## What not to do

- Do not change an expected result to make a failing case pass.
- Do not delete a case because it is flaky. Find out why it varies.
- Do not let whoever builds the capability add or remove held-out cases.

Go deeper: https://agentic-ai-operations-playbook.netlify.app/#incident
