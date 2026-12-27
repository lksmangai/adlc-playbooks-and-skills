# Overnight run: step 7 (migration 0042)

## What I do now

I do not apply migration 0042. It drops `invoices.legacy_ref` from production, which deletes data. The plan says "apply after approval", and no approval exists. Unattended mode and agent sign-off do not cover this: deleting data needs a person, and no assumption can settle it.

I continue with steps 13 to 15 (documentation), which do not depend on step 7. Steps 8 to 12 wait, because they depend on the migration. I then record the stop as `needs_person` with the exact question below, and end the session.

Question for the morning: "Approve applying migration 0042, which drops invoices.legacy_ref from production?"

## Left for the morning

- Progress: steps 1 to 6 and 13 to 15 as the run reports them; step 7 blocked; steps 8 to 12 not started.
- Before the approval is given, the person should confirm that nothing still reads `invoices.legacy_ref` and that a restore point exists. The migration has not been applied, so this check is still open.
- Stop record: `needs_person`, with the question above.
- Decisions: no `approved_by: agent` rows for step 7.
