# Five lenses

## Before the lenses: can this be reviewed at all?

- **Size.** If the change cannot be read in one sitting, return it to be split. Do not skim it and sign. The size limit belongs where the change is planned (**adlc-build-change**), and review is the last place it is enforced.
- **Intent first.** Read what the change is meant to do before the diff: the requirement, the plan, the impact note. A change with no stated intent is reviewed against a guess.
- **Independence.** The author does not give the only review, and that holds when the author is an agent. A review by the same model in the same session is the author reading its own work. A second agent's review is an input to a person's decision on a binding gate, not a substitute for it.
- **Say what was read.** The report lists what was not reviewed and why (`references/report.md`). "Looks good" on four thousand lines is a statement about the reviewer.

## What was taken away

A diff shows what was removed and not why it was there. For each deleted or loosened check, handler, condition or test, read its history before the lenses: `git log -S'<the removed text>' --oneline -- <path>` and `git blame <base> -- <path>`.

- It came in with a bug fix, an incident or a security change: the fault may be back. S1 or S2 until the change shows what now does its job.
- Nothing says why it was there: ask. "It looked unused" is a claim about callers, and callers can be counted.
- Then count who calls what changed. The more callers, the more a test of the changed function alone leaves unsaid.

## The passes

One pass each. A pass may only answer its own question.

| Lens | Its question | What it flags |
| --- | --- | --- |
| Silent failure | Where can this fail without anyone finding out? | An empty catch. An error logged then swallowed. A default served in place of a result with no record. Optional access on a value that must exist. An unawaited async call. One handler covering "the lookup failed" and "the verdict was no". A tool error read as an empty answer. Success inferred from absence |
| Contract | Does what crosses each boundary match what was declared? | A response parsed but not validated. A type widened to quiet the compiler. A schema and its code disagreeing. A tool call outside the manifest. An idempotency key with a run id in it. Enforcement added at a call site instead of the choke point |
| Test adequacy | If the behaviour were wrong, would a test notice? | Tests of implementation detail. No unhappy path. An assertion that accepts anything truthy. A new test that passes on the base commit. Tests that pass only in order. A control test never seen red |
| Stated intent | Do comments and documents still describe this code? | A comment contradicting the code. A renamed thing still named in prose. A stale to-do. An instruction file or code map the change made untrue |
| Simplicity | What could be removed with behaviour unchanged? | Dead exports. Nesting a guard clause would flatten. An abstraction with one caller. A dependency for one call. A refactor riding along with a fix |

## From this repository, inside the lenses

- A bug fix that does not say what the bug *was*. A reader who does not know which behaviour was wrong will restore it.
- A new control without all three of: the call site, the entry in the list of control names, the catalogue row.
- A departure from a spec with no `DEVIATION FROM SPEC:` note.
- A measured figure written over a target, or a count changed without re-running its command.
- A preview, dry run or what-if path that can write.
- A direct read of the clock where the codebase injects one.
- An error message that does not say what is wrong and what to do.

## Agentic-specific checks, inside the lenses

- A prompt instruction where a code gate is needed.
- A new code path that defaults to permissive.
- A budget checked after the call.
- Per-run state in a module global.
- Retrieved content treated as trusted.
- A child agent given a fresh budget or wider authority than its parent.
- A refusal retried as if transient.
- A new or upgraded dependency, tool server, connector or model with no pinned version, no stated reason and no person's approval.
- A secret, token or key in the diff, in a fixture or in a log line.
- A prompt, threshold, rule or knowledge release changed in the same diff as code: two kinds of change in one release.

## Positions, for a decision rather than a diff

Brief three or four reviewers to argue deliberately opposed priorities: speed of delivery, correctness, operability, cost. Record where they disagree beside the decision. Agreement from one prompt asked three times is one opinion.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#lenses
