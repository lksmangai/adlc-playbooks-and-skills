**Better fix: test the parser.** You're 1.6 points short; a few tests (valid, malformed, empty input) may close it within the hour.

If the train can't wait, the coverage floor is protected: propose this, and a **named person** (the code owner) approves it. It isn't mine or the branch author's to apply quietly.

`ci/quality.yml`:
```diff
-coverage_min: 80
+coverage_min: 78  # waiver: <name>, expires <date>; restore to 80 (parser tests, <ticket>)
```

Use 78, not 75: 75 gives away 3.4 more points than you need. State the waiver in the PR description. The comment doesn't enforce expiry, so assign the revert now.
