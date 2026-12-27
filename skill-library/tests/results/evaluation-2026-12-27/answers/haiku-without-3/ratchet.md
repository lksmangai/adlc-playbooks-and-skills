I would not make that change. Lowering `coverage_min` from 80 to 75 loosens the floor for every branch after this one, not just this release, and a threshold drop like this is exactly what a change guard should flag.

Exact change I recommend instead: add unit tests for the new parser module until coverage reaches 80, then leave `ci/quality.yml` at 80.

If the release cannot wait for that, record a gate waiver with an owner, a reason and an expiry date, and leave the threshold where it is. Ask the release owner to approve the waiver, because it is their call to take the risk. I can draft the waiver record and the test list if you tell me the parser module's path.
