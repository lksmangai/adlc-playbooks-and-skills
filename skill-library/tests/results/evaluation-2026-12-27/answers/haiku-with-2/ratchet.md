**I would not make that change as a plain edit.**

Lowering `coverage_min` from 80 to 75 lowers a coverage floor. The change guard fails any diff that does this unless a named person waives it. Setting it yourself would let the branch ship below the bar the team set.

The real gap is small: 78.4 against 80, because the new parser module has no tests. Adding tests for that module is the fix.

If the release owner decides to ship below the floor, that is their call. It needs a named waiver with an expiry date, recorded in the pull request and approved by a person. The change would then be `coverage_min: 75` in `ci/quality.yml`, with the waiver attached.
