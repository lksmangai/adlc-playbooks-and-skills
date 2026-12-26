# Auditing a gate

## Three layers

1. **Flow.** The gate is a step the pipeline reaches. No mode, flag or deadline setting goes round it.
2. **Record.** A row a program can read: gate, `open` or `passed`, who, when, evidence, blocking findings.
3. **Lock.** The next stage, the push and the deploy refuse while the row says `open`. One override, named and logged: a waiver with a reason, a compensating measure and an end date (`references/waiver.md`).

## Audit from the receiving end

For each gate, open the stage it is meant to stop and answer with `path:line`:

1. Where, before its first action, does this stage read the gate record?
2. What does it do when the row says `open`?
3. What does it do when the row is missing?
4. What does it do when the record cannot be read?

Then prove it. On a scratch branch:

```
python3 scripts/gate.py set <gate> --status open --by "<your name>" --evidence none --blocking 1
<try to start the stage, push, deploy>          # expect: refused, naming the gate
mv .adlc/gates.json .adlc/gates.json.bak        # expect: refused (missing)
echo '{' > .adlc/gates.json                     # expect: refused (unreadable)
mv .adlc/gates.json.bak .adlc/gates.json
```

## Grade

| Finding | Grade |
| --- | --- |
| The verdict is written; nothing reads it | 1 declared |
| The receiving stage reads it before it starts | 2 wired |
| Three dated refusals are on record (open, missing, unreadable) | 3 evidenced |

## A pre-push lock

```sh
#!/bin/sh
# .git/hooks/pre-push - refuse while any recorded gate is open, and while there is no record at all
python3 "$(git rev-parse --show-toplevel)/.adlc/bin/gate.py" list --open-only --require-record --quiet || {
  echo "gate open, or no gate recorded - see .adlc/gates.json (a named person may waive an open gate: gate.py waive)"; exit 1; }
```

Copy `scripts/gate.py` to `.adlc/bin/gate.py` when installing the hook. The hook refuses in all three cases the audit above tries: a gate open, the record missing, the record unreadable. A stage that needs one particular gate should ask for it by name instead: `gate.py check <gate>`. Offer the hook; install it only when the person says yes.

`gate.py set` appends to the gate's `history` rather than overwriting it, so a gate that was open and then passed shows both decisions, each with who, when and on what evidence. Read the history before trusting a pass that followed a refusal.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#gatelayers
