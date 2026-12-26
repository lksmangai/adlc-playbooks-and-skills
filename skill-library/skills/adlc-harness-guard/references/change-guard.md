# The change guard

The hook protects sessions that load it. The change guard runs on every pull request, for every author, human or agent, with no paths filter.

## What it reports

| Finding | Shape in the diff |
| --- | --- |
| Protected path edited | Any file matching the protected list |
| Baseline raised or entry added | A `*baseline*` file that grew |
| Floor or threshold lowered | `min_accuracy`, a coverage floor, `--min` lowered; `--max-errors` raised |
| Test removed | A `def test_` / `it(` / `test(` deleted and not re-added; a whole test file deleted |
| Golden case removed | Lines deleted from a golden or eval set; the file itself deleted |
| Skip added | `skip`, `xfail`, `importorskip`, `.skip(`, `xit(`, a quarantine entry |
| Assertion removed | An `assert` / `expect(` deleted from a test file with none added |

`guard_scan.py` reports the first, the second where the file is named as a baseline, the third in common spellings, and the fourth to seventh. It is a text scan of `git diff`: it over-reports, and every finding is read by a person.

```
python3 scripts/guard_scan.py --base origin/main                     # exit 2 when there are findings
python3 scripts/guard_scan.py --base origin/main --committed-only    # in a pull-request check: commits alone
python3 scripts/guard_scan.py --base origin/main --json
```

What it reads, and why it matters:

- **Everything that differs from the base**, not only what was committed: staged and unstaged edits and files not yet added. A guard that reads commits alone answers "clean" in the middle of a session, which is exactly when an agent asks it.
- **Deletions and renames under the old path.** Deleting a test file, a golden set or a protected file is the bluntest way to weaken a contract; renaming one away is the quietest. Both are reported.
- **The summary line says which of the two it read.** Quote that line with the result, so "0 findings" is never read as covering work it did not see.

## Rolling one out

1. Run it in **observe** for a week: findings are warnings, counted per pull request.
2. Read the false positives. Fix the patterns, not the findings.
3. Switch to **enforce** with one line, on a date written down in advance.
4. A finding clears only by code-owner approval of the head commit.

## The pull request states

```
## Gates
wiring coverage   PASS   15/20 = 75%   [command]
golden eval       PASS   1317 cases    [command]
controls refuse   NOT_RUN  - why
## Change-guard findings
- tests/test_x.py: skip added (line 41) - reason, owner
## Tests changed or removed
- ...
## Where I am least confident
- ...
```

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#aitests

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#practicereg
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#judges
