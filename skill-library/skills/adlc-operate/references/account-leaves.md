# An account leaves a capability that keeps running

Retiring a capability is `references/retire.md`. This is the more frequent case: one customer, client or business unit leaves, and the capability goes on serving the rest. Open a case on the day the departure is confirmed and work it as a checklist.

```
account           : [identifier]            confirmed_on : [date]   by : [named person]
reason            : [left | transferred | contract ended | merged]
contested         : yes | no                decided_by   : [named person]

[ ] standing instructions stopped          on ________   (list each: reports, certificates, reminders, scheduled runs)
[ ] suppression added                      on ________   (no automated contact from any capability)
[ ] work in flight listed, each decided    finish | hand over | cancel
[ ] handover pack given                    to ________   on ________   (what, in what form)
[ ] their access to our systems closed     on ________
[ ] our agents' grants to their systems closed   on ________   (credentials revoked, not only unused)
[ ] final accounting settled               by [a person]
[ ] file placed under the retention schedule    each store, with the date it is cleared
[ ] fleet register and data register updated
```

## Rules

- Stop standing instructions the same day. A report sent after the client has left is the most visible failure there is.
- Nothing is left running by default. Every item in flight has a recorded decision.
- People decide whether to contest, agree the handover and settle money. You prepare the lists.
- Departure does not erase a duty to keep a record, and does not create a right to keep everything. Each store gets its date from the data register (**adlc-data-governance**).
- Revoke credentials; do not leave them unused.
- Check a month later: search the run record for the account. Any run after the confirmed date is an incident.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#standing
