# The procedure

## The first fifteen minutes, in order

1. **Get the correlation id.** If the run's log lines do not carry one, that is your first finding.
2. **Check the terminal state before the content.** Stuck in `running` is a different bug from wrong output.
3. **Read the declared contract before the logs.** The manifest and the enforcement mode. A refusal you do not understand is usually a declaration you have not read.
4. **Walk forward, not backward.** Find the earliest step whose output surprises you. The loudest error is usually downstream of the fault.
5. **Separate "the lookup failed" from "the verdict was no".**
6. **Reproduce in the smallest scope** - one step, one document, one tenant, a pinned decode. Add back one variable at a time.
7. **Write the sentence:** "I expected X, I got Y."
8. **Write the test that would have caught it,** and watch it fail.

## The ledger

```
# Fault - [slug] - [date]
Expected / got : I expected ... I got ...
Reproduction   : [exact command, scope, pinned inputs]   reproduces: [n of m runs]

| # | Hypothesis | If true, then (written first) | Experiment | Result |
|---|------------|-------------------------------|------------|--------|
| H1 | The tool timed out and was read as empty | Fails with the timeout forced | force timeout in adapter | passes: REFUTED |
| H2 | ... | ... | ... | ... |
| H3 | The validator runs after the write | The write lands on a bad payload | malformed fixture, watch the ledger | lands: CONFIRMED |

Cause          : path:line - one sentence
The bug was    : [the wrong behaviour, in words a later reader cannot mistake for the fix]
Fix            : path:line - the smallest change
Regression test: [test id]  red before: [run]  green after: [run]
Neighbours     : [tests for everything that depends on the changed file] all green
Same fault elsewhere: [the search and what it found - `references/same-fault-elsewhere.md` | not owed - why]
Lesson         : [.adlc/lessons/<slug>.md | none]
Left behind    : nothing (probes removed)
```

If three hypotheses are refuted, stop and re-read the contract and the earliest surprising step before writing a fourth. Unattended: after two failed fix attempts, stop with `needs_person`.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#hypothesis
