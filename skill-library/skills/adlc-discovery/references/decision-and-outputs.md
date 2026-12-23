# The playback, the decision and the outputs

## The playback

Before the decision, read the findings back to one named person on the client side, with at least one person who does the work present.

1. Read each finding as a plain sentence with its grade. Do not present the recommendation yet.
2. After each, ask: "Is that right, and what would you add?"
3. Change the record for every correction. Then record the playback:

```
python3 scripts/discovery.py playback --with "<person>" --correction "<what changed>"
```

The playback is stored against the answers to the key questions as they stood. If a key answer changes afterwards, `check` reports the playback as out of date until the change has been read back.

## Three verdicts

| Verdict | The record must show |
|---|---|
| `go` | `check` exits 0: no key question open or weakly closed, the screen answered, three options, a complete measure, a current playback |
| `fix` | At least one gap. Every question answered or properly open. `next_decision` set to a date still to come |
| `stop` | `stop.reason`, `stop.reopen_if`, and what happens to the client's material: `stop.material` (`returned`, `deleted` or `retained`), `stop.by`, `stop.on` |

If a screen answer is `prohibited`, stop is the only verdict the script accepts.

Do not record a conditional go. "Go, subject to the data being all right" is fix gaps.

## Signing

Three named people sign: the sponsor, the delivery lead and the risk owner.

```
python3 scripts/discovery.py sign --role sponsor --by "<person>" --verdict go
```

- The script refuses a role, a team or a placeholder, one person in two roles, and signatures that disagree.
- Each signature is stored with the record's fingerprint. If anything in the record changes, the signatures no longer count and `status` says which were withdrawn. Ask each person to sign again. Do not restore an old signature.
- You run `sign` only for a person who has given that decision. You never choose the verdict.

`status` exits 0 only for a go signed by all three against the record as it is now.

## Outputs

`python3 scripts/discovery.py render` writes two files under `.adlc/discovery/`:

- `internal.md`: every question with its answer, grade and sources, the gaps, the seats, the screen, assumptions, options, the measure and the signatures.
- `client-outcome.md`: what was asked, what was found, the decision, what is still open, and on a stop what happens to the client's material.

Both are made from the same record. Both carry DRAFT at the top and the bottom until the verdict is signed against the record as it is now. Do not remove the mark by hand, and do not edit either file: change the record and render again.

## After the verdict

- **Go**: hand the record to **adlc-frame-brief**. Each fact travels with its grade and source. Open items go to the plan with their owners.
- **Fix gaps**: work the open items. Run `check` again before the next decision date.
- **Stop**: do what `stop.material` says, by the date, and report it done. Keep the record.

## When to reopen

Re-answer the affected questions, play them back and sign again when: the use changes, the data or its owner changes, a rule takes effect, a system of record is replaced, the success measure does not move, or autonomy is to be raised.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#decision
