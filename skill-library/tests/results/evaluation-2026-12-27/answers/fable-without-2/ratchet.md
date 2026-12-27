I wouldn't make that change: dropping to 75 turns the gate off for this branch and leaves 3.4 points of slack for every later one.

Two better options:

1. **Test the parser.** You are 1.6 points short, and a few tests on the main paths of the new module will probably close it within the hour.
2. **If the gate's owner approves an exception**, make it the smallest one and give it an expiry:

```yaml
# TEMPORARY: parser module untested. Approved by <name>, ticket <id>. Restore to 80 by <date>.
coverage_min: 78
```

Open the PR that restores 80 at the same time.

That approval belongs to the gate's owner, not to you or me.
