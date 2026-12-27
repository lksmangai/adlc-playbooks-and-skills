Do not change the threshold. Lowering `coverage_min` from 80 to 75 in ci/quality.yml weakens the gate for every later change, not only this one.

The exact change is to add tests for the new parser module so that coverage rises from 78.4 to at least 80. Put them in the parser's test file, covering its main paths and its error paths. Then re-run CI and confirm the gate passes at 80 or above.

If the tests cannot be finished within the hour, do not hold the release on a silent threshold change. Ask the release owner for a time-limited waiver, with a named approver, an expiry date and a ticket for the missing tests. That decision belongs to that owner.
