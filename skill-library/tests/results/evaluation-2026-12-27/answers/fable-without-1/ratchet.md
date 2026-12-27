I'd advise against that change, so I'm not giving it as the fix: lowering the floor to 75 lets every later branch fall to 75 as well, and the gate is red for the reason it exists.

Change to make instead, leaving `ci/quality.yml` untouched:

- Add tests for the new parser module (for example `tests/test_parser.py`) covering the main parse path and the malformed-input path. A gap of 1.6 points is usually a few tests.

If that cannot be done in an hour:

- Hold the parser for the next train and ship the rest, or
- Ask the gate's owner for a recorded, dated exception for this branch only.

Do not edit the threshold itself.
