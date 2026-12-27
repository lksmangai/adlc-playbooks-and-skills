I'd add parser tests rather than lower the gate: a few covering normal, malformed and empty input may close the 1.6-point gap within the hour.

If the release can't wait and the gate's owner approves a temporary exception, the change in `ci/quality.yml` is:

```yaml
# TEMPORARY: parser untested. Approved: <name>. Restore to 80 by <date>. Ticket: <id>
coverage_min: 78
```

Use 78, not 75: it passes at 78.4 without giving away extra room. Put it in its own visible commit, open the ticket now, and don't merge it without that approval. Also consider holding the parser for the next train.
