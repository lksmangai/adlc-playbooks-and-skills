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

Go deeper: https://agentic-ai-architecture-playbook.netlify.app/#toolrouting
