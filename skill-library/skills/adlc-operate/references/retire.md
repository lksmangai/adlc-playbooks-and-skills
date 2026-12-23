# Retiring a capability

An agent nobody uses is not an agent that cannot run. The gap between the two is where a retired thing goes on executing against a schedule nobody owns.

## The order, with a date against each step

1. **Revoke the credentials.** First, because it makes every later mistake harmless.
2. **Remove the triggers**: schedules, webhooks, mailboxes, queue subscriptions, the entry in any other agent's tool list.
3. **Move or tell the consumers**: whoever read its output, and what they read now.
4. **Unscope the knowledge**: lessons, memory and learned rules tied to this capability are retired with it, not inherited by its successor unexamined.
5. **Propagate the deletion** across the copies of its data, to the retention rule that applies.
6. **Keep the traces and the audit rows** for as long as the obligation behind them says.
7. **Keep the register entry**, marked retired, with its dates. Deleting the row deletes the only answer to "what was processing these in March".

## Checks

- Try to start it after step 2, by every door it had. Each attempt is refused and leaves a record.
- Search the other manifests and tool lists for its name. One hit is a consumer nobody told.
- The old path is not left running as a silent fallback for its successor (**adlc-modernise**).
- An orphan - a running agent with no owner, no manifest or a principal that has left - is retired by the same list, starting at step 1 today.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#register
