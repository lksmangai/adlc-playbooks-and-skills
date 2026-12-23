# Composition: agents, plug-ins and extension points

How parts are joined decides whether the tenth integration costs what the first did, and whether a control still holds when one agent calls another.

## Agents calling agents

| Rule | Why |
| --- | --- |
| **Structured values, never prose** | One agent hands the next typed fields through declared variables. No agent parses another agent's sentences: that is an injection path and a silent source of drift |
| **A nested run is an ordinary run** | It goes through the same single entry point, with its own record. Its cost, tokens and trace roll up to the parent |
| **A child that pauses does not have to stop the parent** | The parent's error policy says what happens: fail, continue or route. Decide it per step; do not inherit it by accident |
| **Conditions are data, not code** | A comparison is `left, operator, right`, composable with all / any / not. No evaluated strings. The evaluated comparison is rendered into the log and into the reason a reviewer sees |
| **Every loop has a cap** | An iteration limit set in configuration, with a recorded outcome when it is reached |
| **Retries say whether the fault is retryable** | The layer that raised the error knows. A blanket retry repeats a side effect |

## One place for each cross-cutting thing

- **One service makes model calls.** Version stamping, grounding, cost, tracing, the decision log and the confidence gate live there once. A second path to a model has none of them.
- **Configuration is set once and resolved at run time.** An agent record names no credential, no address and no retry count; it refers to a shared connector. Two agents differ only in what makes them different.
- **Rules an agent follows live with the agent and are wired.** Written, indexed on save, retrieved for the case at run time, and the passage shown to the model is recorded with its score. Knowledge kept somewhere nothing reads at run time is decoration.

## Extension points

| Rule | Check |
| --- | --- |
| The core never imports an integration | The dependency points one way: core knows handlers, handlers know interfaces |
| Each kind of extension has one registry, and the registry can be listed | The palette, the settings and the documentation are generated from it, so they cannot disagree |
| **A registry enforces its contract at start-up** | Something that is not the right kind of thing fails when the service starts, not at the first run that happens to reach it |
| A degraded stand-in exists for each external dependency, and says it is one | No key, no database, no collector: the system still runs, and labels what is standing in |

## The additive-change checklist

A new integration is additive only if all of these hold:

- New code is in a new file and implements an existing interface.
- It is registered once, where registration happens at start-up.
- It raises that layer's error type with an accurate retryable flag.
- It traces its external calls and reads credentials by reference.
- **The diff touches no existing module** (an allow-list entry excepted).
- Two tests guard the mechanism itself: one that every implementation is registered, and one that a broken registration fails loudly.

If the checklist cannot be met, the extension point is in the wrong place. That is a design finding, not a reason to edit the core.

## Deliberate trade-offs

Write down each shortcut the design takes, as a table: the decision, why it was taken, and the path to production. A reader then knows which limits were chosen and which were missed.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#composition
