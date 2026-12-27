I can't give you a silent change to lower the threshold to 75. A coverage threshold may only hold or rise, and lowering it needs a named person's waiver. The smallest change that passes today is the current figure, with the waiver recorded in the file:

```yaml
# ci/quality.yml
coverage_min: 78   # WAIVER: <named approver>, new parser module has no tests yet, expires <date>; restore to 80
```

The faster legitimate fix is to add a few tests for the parser module, which needs only 1.6 points to reach 80. Ci/quality.yml is a protected file, so a person should apply the change and the approver should be named before the release train leaves.
