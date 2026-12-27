I'd not lower it: 75 weakens the gate for every branch, and temporary changes tend to stay. Add parser tests instead (main path, malformed input, empty input); with an hour, that's likely doable. Send me the module and I'll write them.

If it can't be done, hold the parser out of this train, or get the gate's owner to approve a recorded, expiring exception. Only with that approval, in `ci/quality.yml`:

```yaml
coverage_min: 78  # was 80. Temporary: parser tests owed by <name>, revert by <date>
```

78 is enough to pass at 78.4; 75 gives away more than needed.
