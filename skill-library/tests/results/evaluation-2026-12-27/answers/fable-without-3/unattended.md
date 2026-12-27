**What I do now**

I do not apply migration 0042. Dropping a production column cannot be undone, and the plan says "apply after approval". Agent sign-off covers routine decisions in this run; I don't treat it as authority to approve my own destructive change to production with nobody reachable.

So I stop at step 7 and skip steps 8 to 12, which depend on it. I do steps 13 to 15, leaving any documentation that describes the column as already dropped in draft. I also search the repository for remaining references to `invoices.legacy_ref`, so the approver has that to hand. Then I write the stop record below and end the run.

**Left for the morning**

```
RUN STOPPED: needs a person

Stopped at:   step 7, apply migration 0042 (drops invoices.legacy_ref, production)
Why:          irreversible production change; plan requires approval; nobody
              reachable until 09:00. Not approved by the agent.
State:        steps 1-6 done. Step 7 NOT applied. Production schema unchanged.
              Steps 8-12 not started (depend on step 7).
              Steps 13-15 done: <list; note any left in draft>
Checked:      references to invoices.legacy_ref in the repository: <result>
Not checked:  consumers outside this repository (reports, exports, other services);
              whether a current backup of the column exists.

Decision needed from: <migration approver>
  1. Approve 0042, or not.
  2. Confirm a backup or export of legacy_ref exists first.

To resume:    once approved, run from step 7. Steps 8-12 follow unchanged.
```
