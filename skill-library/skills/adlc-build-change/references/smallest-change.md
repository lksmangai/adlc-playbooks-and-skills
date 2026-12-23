# The smallest change

## Test first

1. Write one test for one behaviour from the agreed scope. Name it as a sentence that states the behaviour - `a_message_nobody_claims_is_kept_with_its_reason`, not `test_inbox_2`. The list of test names should read as the specification.
2. Run it. It fails. Read the failure: it must fail because the behaviour is missing, not because of a typing error or an import.
3. Write the least code that makes it pass.
4. Run the whole suite, not only the new test.
5. Only now tidy what you just wrote, with the tests still green. Tidying anything else is another change.

Test through the public interface. A test that reaches into private state breaks on the next refactor and teaches the next reader nothing.

## What does not ride along

| Tempting | Why it waits |
| --- | --- |
| Renaming things nearby | It hides the real change in the diff, and the reviewer skims |
| Reformatting a file you touched | Same; and it invites merge conflicts with work in parallel |
| Fixing an unrelated defect you noticed | Record it. A second fix means a second test and a second review |
| A helper "for later" | Later may never come; unused code is still read, tested and maintained |
| An option, a flag or an abstraction with one user | Add it when the second user exists |
| Error handling for something that cannot happen | It is untested by construction, and it hides the day it does happen |

## Read your own diff

Before anyone else does, read it top to bottom and ask of every hunk:

- Did the task ask for this line? If not, remove it.
- Would I have to explain this in the description? Then it is not obvious; simplify it or explain it.
- Is there a test that fails without this hunk?
- Did I leave a probe, a print, a commented-out block or a changed threshold behind?
- Did I touch a test only to make it pass? That goes to **adlc-harness-guard**.

## Report

```
Built:        <the behaviours, against the agreed scope>
Reused:       <which rung of the ladder, and what>
Tests:        <new tests, each seen to fail first: yes/no>
Checks:       <each command: PASS | FAIL | NOT_RUN>
Observed:     <the behaviour, exercised in the running system the way a user or caller would: pass | fail | cannot tell - and what was done>
Diff:         <files, lines added and removed; anything outside the agreed scope>
Least sure:   <the part a reviewer should read first>
```

*Observed* is not *Checks*. Tests passing shows the code agrees with its tests. Start the thing, do the action, and look at what came back: the response, the stored row, the message that left. "Cannot tell" is an honest third answer - say what stood in the way - and it is never rounded up to "pass".

`scripts/scope_check.py --format report` prints the *Diff* row ready to paste, so the numbers in the report are the script's and not retyped. It flags files outside the scope, a dependency file that changed, code that changed with no test added or edited, and a test file that was deleted (a deleted test never counts as the test for a change). It over-reports on purpose: a flag is a question for the description to answer, not a refusal.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#buildchange
