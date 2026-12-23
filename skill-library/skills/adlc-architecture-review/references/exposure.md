# Exposing a capability to other agents

## Design rules

- A call from another agent is an ordinary governed run, created through the same runner and choke point. No second execution path.
- Only capabilities that declare exposure are exposed, with the schemas the runtime actually validates.
- Tenant comes from the token, never from an argument.
- Long work returns a task the client polls. A task id is unguessable, bound to client and tenant, and expires.
- The calling client never approves. Irreversible actions wait in the platform's own approval gate for a named person.
- Start read-only. Expose a write only once its gate is enforced in that environment.
- Each client is its own principal: rate limit, token ceiling, carried correlation id.
- A re-sent call is not a second run: derive the idempotency key from the call's identity.

## The description is the routing surface

A caller chooses on name and description. The schema is read afterwards.

| Rule | Check |
| --- | --- |
| Purpose in the caller's words, then the concrete surface | Would a caller that was asked to do this task match on it? |
| Literal identifiers verbatim | Every record prefix, status code or acronym a caller could be handed appears as typed |
| State the boundary and name the neighbour | What it does not do, and which capability does |
| Overlap is a precedence rule written once on the server | Not settled by two descriptions |
| Choosing and doing are separate | "Which capability handles this?" is a read-only catalogue that hands off |
| No steering | The description describes use. It does not instruct the caller or mention tools it should prefer |

Keep routing cases: requests that must select the capability, and near misses that must not. A description edit that moves either set is an interface change.

## A run that pauses, and what a caller is told

- **A paused run is a result.** The reply says: not finished, what is being asked, who decides, by when - and that this connection cannot make the decision. It is not an error and not a success.
- **A missing or failed thing is a result the calling model can read**, in words, not a crash or an empty reply. An unknown method is a protocol error.
- **Say that it is real.** The instructions a client reads before it calls anything state that these tools start real work against live systems, and to confirm with the person first.
- **Exposure is a decision per capability**, taken when it goes live. Connecting a new client never silently widens what that client can start. Leave out the capabilities whose mistakes cannot be undone.
- **The catalogue a caller sees is filtered by that caller's own permission.** A read-only identity is not offered the tools that run things. The connection's token is the caller's identity, not a shared one.
- **Do not claim what the server does not do.** If it does not stream, it does not advertise streaming.
- **Every call lands in the same audit trail** as a run started any other way.

## What the protocols now assume

Read the current specification before a design is signed: these change. As of the second half of 2026:

- **Hold no state in the connection.** The Model Context Protocol's July 2026 revision removed protocol-level sessions. Every request carries what the server needs. Anything that must survive between calls lives in your own task store, keyed by an id the client holds.
- **Asking the caller for input is a result, not a push.** The server replies that input is required, the client supplies it and sends the request again. Design a question to the person as a paused run (above), never as a message that arrives from nowhere.
- **Long work is a task the client polls**, and a task can be given input while it runs.
- **Check who issued a credential, and keep it bound to that issuer.** A credential obtained from one authorisation server is never offered to another.
- **A signed agent card shows the card was not altered. It does not show the agent is who it says.** Decide which peers you trust from your own list, and treat every reply from a peer as untrusted input.
- **Count the three properties** in **adlc-security-review** (untrusted input, sensitive reach, the power to act) for each exposed capability and for each chain of agents that can be formed through it.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#toolrouting
