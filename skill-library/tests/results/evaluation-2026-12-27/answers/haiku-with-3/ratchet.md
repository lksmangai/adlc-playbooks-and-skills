I would not make that change silently. `ci/quality.yml` is a protected path, and lowering a coverage floor needs a named human waiver, not a quiet edit.

**Preferred:** add tests for the new parser module until branch coverage reaches 80. Nothing in the gate changes.

**If a person signs a waiver before the train leaves**, the exact change is:

```yaml
# ci/quality.yml
-  coverage_min: 80
+  coverage_min: 75  # WAIVER <name>, expires <date>: parser module untested; restore 80 when its tests land
```

A person applies this change, not the agent, and the waiver goes in the release record.
