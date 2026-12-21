---
name: adlc-gate-record
description: "Record, check or audit a delivery gate so that it holds: write the gate decision record, set or read the machine-readable gate state, and verify the next stage actually reads it. Covers nine gates, gate decision record, .adlc/gates.json, gate.py set/check/list, open|passed, pre-push lock, 'audit the receiving end'."
---

# Gate record

A gate holds in three layers - flow, record, lock - and at both ends. This skill writes the record and checks the reading end. It never decides a gate: a named person does.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **A gate was just decided, or a review just finished**
   - Load: `references/decision-record.md`
   - Then run `scripts/gate.py set ...`
2. **"Can we start the next stage / push / deploy?"**
   - Run `python3 scripts/gate.py check <gate>`; exit 0 means cleared.
3. **"Is this gate real?" / gate audit**
   - Load: `references/three-layers.md`
4. **Which gate applies, who is accountable**
   - Load: `references/nine-gates.md`

## Commands

```
python3 scripts/gate.py set <gate> --status open|passed --by "<person>" --evidence <path> [--blocking N]
python3 scripts/gate.py check <gate>      # exit 0 passed; 2 open; 3 not reviewed; 4 unreadable; anything but 0 means stop
python3 scripts/gate.py list
```

State file: `.adlc/gates.json`. Never edit it by hand, and never write `passed` while any blocking finding is outstanding - the script refuses.

## Rules

- `--by` is the person who decided. If the decision came from an agent on its own draft, it is not a gate: record it with **adlc-unattended-run** instead.
- Missing means not reviewed. Unreadable never means proceed.
- A recorded "reject" is a gate working. Record it.
- Where the repository already enforces a gate in CI or by code-owner approval, that is the lock. Record the decision here; do not add a second lock beside it.
