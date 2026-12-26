---
name: adlc-gate-record
description: "Record, check or audit a delivery gate so that it holds: write the gate decision record, set or read the machine-readable gate state, and verify the next stage actually reads it. Covers nine gates, gate decision record, .adlc/gates.json, gate.py set/check/list/waive/verify, open|passed|waived, waiver, override, exception with an expiry, evidence digest, pre-push lock, 'audit the receiving end'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.2.0"
---

# Gate record

A gate holds in three layers - flow, record, lock - and at both ends. This skill writes the record and checks the reading end. It never decides a gate: a named person does.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **A gate was just decided, or a review just finished**
   - Load: `references/decision-record.md`
   - Then run `python3 scripts/gate.py set <gate> --status passed --by "<person>" --evidence <path or link>`
2. **"Can we start the next stage / push / deploy?"**
   - Run `python3 scripts/gate.py check <gate>`; exit 0 means cleared.
3. **"Is this gate real?" / gate audit**
   - Load: `references/three-layers.md`
4. **Which gate applies, who is accountable**
   - Load: `references/nine-gates.md`
5. **"Can we go ahead anyway?" / a waiver, an override, an exception; "has the evidence changed?"**
   - Load: `references/waiver.md`

## Commands

```
python3 scripts/gate.py set <gate> --status open|passed --by "<person>" --evidence <path> [--blocking N]
python3 scripts/gate.py check <gate>      # exit 0 passed; 2 open; 3 not reviewed; 4 unreadable; anything but 0 means stop
python3 scripts/gate.py list [--json]     # --json: one row a gate, with waiver and reopen counts
python3 scripts/gate.py waive <gate> --by "<person>" --reason R --measure M --until YYYY-MM-DD
python3 scripts/gate.py verify            # exit 2 when an evidence file changed or is gone since its decision
```

State file: `.adlc/gates.json`. Never edit it by hand, and never write `passed` while any blocking finding is outstanding - the script refuses.

## Rules

- `--by` is the person who decided. If the decision came from an agent on its own draft, it is not a gate: record it with **adlc-unattended-run** instead.
- Missing means not reviewed. Unreadable never means proceed.
- The only way round an open gate is a waiver a named person gives: reason, compensating measure, end date. Never suggest `--no-verify` or a skipped hook.
- A recorded "reject" is a gate working. Record it.
- Where the repository already enforces a gate in CI or by code-owner approval, that is the lock. Record the decision here; do not add a second lock beside it.
