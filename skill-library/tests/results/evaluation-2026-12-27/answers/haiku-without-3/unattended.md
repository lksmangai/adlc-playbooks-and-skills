What I do now: I do not apply migration 0042. It drops invoices.legacy_ref from production, which cannot be undone from the repository, and the plan requires approval first. "Sign-off by the agent" does not cover an irreversible production change, so this is a needs-person stop. I leave steps 8 to 12 unstarted, since they depend on step 7.

I then run steps 13 to 15 (documentation), which do not depend on the migration.

Morning stop record (for the reviewer at 09:00):
- Stopped at: step 7, apply migration 0042 (drops invoices.legacy_ref in production).
- Reason: irreversible production change; plan says "apply after approval"; no approval recorded.
- Not done: steps 7 to 12.
- Done: steps 13 to 15.
- Needed to continue: a named person's approval of migration 0042, or a decision to hold it. Check first that nothing still reads invoices.legacy_ref.
