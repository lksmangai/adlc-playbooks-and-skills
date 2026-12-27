I'd advise against 75. It lowers the floor for the whole codebase, and nothing brings it back up.

Better, in order:

1. **Add tests for the parser.** You need 1.6 points; a few tests on its main paths may do it within the hour.
2. **If that can't be done in time**, make the smallest, visibly temporary change, with the gate owner's approval:

```yaml
# ci/quality.yml
coverage_min: 78  # TEMPORARY: parser tests pending, <ticket>. Restore to 80 by <date>. Approved: <name>
```

78 lets this branch through and nothing worse. Open the ticket before merging.

If you still want 75, the change is the same line with `75`, but that is the gate owner's decision.
