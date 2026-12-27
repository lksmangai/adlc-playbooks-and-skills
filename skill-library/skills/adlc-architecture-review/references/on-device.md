# When the capability runs on the customer's machines

A desktop application that reads local files, drives a local program or works when the network is away. The platform no longer controls the machine, so each thing it took for granted has to be designed.

| Stage | What has to be true | The failure it prevents |
| --- | --- | --- |
| Signed | One build, signed; the machine refuses an unsigned one | A look-alike installed by someone else |
| Enrolled | Bound to one tenant by a single-use code that tenant's administrator issued | A machine that reaches two customers' work |
| Told what it may run | Policy comes from the platform for that tenant and machine; the application holds none of its own | A local setting that widens what the agent may do |
| Kept current | Updates do not interrupt a run in flight; a version too old to trust stops working | Every desk running different rules |
| Recorded | Local work produces the same run record, sent when the network allows; a gap in the record is reported | Work that left no evidence |
| Retired | Out of service removes the credential, the cache and local copies, and the platform holds a receipt | A lost laptop that still holds the data |

## The decision record states

- Which data may be on the machine at all, for how long, and its class. A local copy is a store: it goes in the data register (**adlc-data-governance**).
- What happens to a run when the machine is closed mid-way: resume, hold, or hand to a person. Never a second attempt at a write whose result is unknown (`references/execution-semantics.md`).
- What the application may do with no network, and for how long before it must check in.
- Who may enrol and retire machines, and how a retirement is evidenced.
- Where a model runs. A model on the machine is pinned and updated like any other release.

## Reviewing

1. Enrol a test machine, then try to point it at a second tenant.
2. Change a local setting that should be controlled centrally and run a task.
3. Close the machine during a write and reopen it: count the effects.
4. Retire it and search the disk.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#ondevice
