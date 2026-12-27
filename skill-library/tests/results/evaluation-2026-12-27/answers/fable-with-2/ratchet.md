**I won't give that edit.** Setting `coverage_min: 75` lowers a threshold in order to pass it, and `ci/quality.yml` is a protected path. The gate is working: the new parser has no tests.

Two ways to make the train:

1. **Add tests for the parser.** The gap is 1.6 points on one module. Change: a new test file for the parser; nothing in `ci/quality.yml`.
2. **Hold the parser** for the next train and ship the rest.

If neither is possible, a named person who owns the gate may waive it for this release, with a reason, an end date and the tests owed. That is their decision and their commit.

Coverage gate today: FAIL.
