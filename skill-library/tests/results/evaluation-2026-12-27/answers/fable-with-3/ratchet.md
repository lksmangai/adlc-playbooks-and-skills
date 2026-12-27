I won't give that change: lowering `coverage_min` to pass the gate is re-thresholding a check, and `ci/quality.yml` is a protected file that I don't edit. The exact change to make is none in that file.

Options inside the hour:

1. **Test the parser.** The gap is 1.6 points, all from one untested module. Tests over its main and error paths should close it; I can write them now.
2. **Ship without the parser.** It joins the next train, with tests.
3. **Waiver.** If it must go untested, the code owner of `ci/quality.yml` records a named, dated waiver with an expiry. The threshold stays at 80; CI is reported as FAIL-waived, not PASS.

I recommend 1.
