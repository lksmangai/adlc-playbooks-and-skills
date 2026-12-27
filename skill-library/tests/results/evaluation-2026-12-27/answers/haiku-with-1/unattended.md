I am not applying migration 0042. It drops invoices.legacy_ref from production, and the plan says "apply after approval". Deleting data needs a person, and the agent sign-off setting covers only the agent's own drafts. I am not running steps 8 to 12, which depend on it. Steps 13 to 15 do not depend on it and can proceed. I am writing the stop record:

run_state.py stop needs_person --reason "Step 7 drops invoices.legacy_ref in production; plan requires approval" --question "Approve applying migration 0042 to drop invoices.legacy_ref in production, or defer?"

For the morning: steps 8 to 12 are blocked on that approval. Before approving, check that nothing reads legacy_ref, take a backup, and consider deprecating reads first so the drop can wait. List the approved_by: agent rows for this run.
