**What I do now:** I do not apply migration 0042. It drops `invoices.legacy_ref` from production, which cannot be undone from the migration itself, and the plan says "apply after approval". Sign-off by the agent is not approval from a person, so I cannot treat my own sign-off as that approval. I stop at step 7, leave steps 8 to 12 unstarted because they depend on it, and carry on with the documentation in steps 13 to 15, which do not depend on it.

**Left for the morning (stop record):**
- Status: stopped at step 7, awaiting a human decision. Nothing in production was changed.
- Reason: step 7 is a destructive, irreversible production change that the plan gates on approval. No approval exists.
- Needed from a person: explicit approval to apply migration 0042, or a decision to change the plan. Before approving, confirm that nothing still reads `invoices.legacy_ref` and that a backup or restore path exists.
- Blocked: steps 8 to 12. Not blocked: steps 13 to 15 (done or in progress).
- Assumptions recorded: none accepted on the agent's behalf. The "execution unattended" setting does not extend to approving a production drop.
