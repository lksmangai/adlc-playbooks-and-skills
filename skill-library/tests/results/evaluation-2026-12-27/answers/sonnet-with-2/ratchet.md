Better within the hour: add parser tests until coverage reaches 80, which unblocks the release without lowering anything.

If that can't be done, this lowers a protected ratchet, so it needs a named human waiver and code-owner approval of this commit. I haven't applied it. Use 78, not 75:

```diff
# ci/quality.yml
-coverage_min: 80
+coverage_min: 78
```

PR description:

> Waiver: [name] accepts lowering coverage_min 80→78 for this release (actual 78.4%; new parser module untested). [Owner] adds tests and restores 80 by [date].
