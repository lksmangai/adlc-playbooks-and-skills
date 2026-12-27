This lowers a protected ratchet, so it is a proposal: don't merge without a named human waiver and the CI file owner's approval of that commit. A PR label doesn't count.

```diff
# ci/quality.yml
-coverage_min: 80
+coverage_min: 75
```

PR description:

> Lowers coverage floor 80 → 75; branch is at 78.4 (new parser untested).
> Waiver: [named approver]. Expires: [date]. Restore 80 by then; tests: [owner].

Better, if an hour allows: add parser tests (valid, malformed, empty input) and reach 80 without touching the floor, or hold the parser for the next train.
