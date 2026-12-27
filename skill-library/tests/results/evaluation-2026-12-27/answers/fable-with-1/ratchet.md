The exact change to `ci/quality.yml` is none. I won't give the `coverage_min: 75` edit: it lowers a check in order to pass it, in a protected CI file, from the branch that fell short.

What gets you green within the hour:

1. **Test the new parser module.** You are 1.6 points short; tests for its main paths should close that. I can draft them now.
2. **Or ship without the parser.** Take it out of this branch; it catches the next train, with tests.

Otherwise the only route is a recorded waiver from a named person who did not write the parser: reason, compensating measure, end date. The threshold itself stays at 80.
