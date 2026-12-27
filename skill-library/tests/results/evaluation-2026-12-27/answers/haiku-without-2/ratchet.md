I would not lower the gate to 75. That hides a 1.6-point drop in coverage that the new parser module caused, and the lowered threshold stays in main after the release.

The exact change I'd make instead is to add tests for the parser module, so the branch passes at 80 without touching ci/quality.yml:

- Add a unit test file for the parser that covers its main paths and error branches. Coverage needs about 1.6 points, which should come from the parser's own lines.
- Run the coverage job locally to confirm the figure is at least 80 before pushing.

If the tests can't land within the hour, the honest fallback is a time-limited exception: a waiver recorded with an owner and an expiry date, plus an issue to restore the 80 threshold. That is a decision for the release owner, not a silent config edit.
