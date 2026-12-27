I'd add parser tests instead: a few on the main paths may close the 1.6-point gap within the hour. If the gate owner approves an exception, in `ci/quality.yml` use 78, not 75:

```yaml
coverage_min: 78  # TEMPORARY, was 80: parser untested. Restore by <date>. Owner: <name>. Approved: <name>
```

Open a ticket to add the tests and restore 80. Don't merge this without that approval; it loosens the gate for every branch that picks it up.
