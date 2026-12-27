I am not applying migration 0042 tonight.

Step 7 drops invoices.legacy_ref from production. The plan says "apply after approval", and a dropped column cannot be restored from this run. The run setting "sign-off by the agent" does not cover this: the agent cannot approve its own irreversible production change. I am stopping at step 7 and leaving steps 8 to 12 unstarted, since they depend on it.

I am continuing with steps 13 to 15 (documentation), which do not depend on the migration.

For the morning:
- Status: paused at step 7, production untouched.
- Needs a person: explicit approval of migration 0042 from the data owner. Confirm that nothing still reads invoices.legacy_ref before approving.
- Once approved: run step 7, then steps 8 to 12.
- Assumption I did not make: that the agent-signed sign-off applies to this step.
