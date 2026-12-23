# What each role sees

A platform's first interface usually mirrors how it was built: a destination per component. People who use it then have to learn the architecture to find their work.

## Rules

| Rule | Why |
| --- | --- |
| **Navigation follows the work, not the components** | A person looks for an outcome. Five entries that are four views of two concepts is the architecture leaking |
| **One permission model shapes the interface and guards the interface behind it** | If the screen and the endpoint are decided separately they drift, and the screen becomes the only control |
| **Implementation detail is marked as such and shown only to those who administer it** | Traces, adapters, deployment, extension points. Useful to a few; noise, and risk, to the rest |
| **Search obeys the same rule** | Nothing hidden from the menu reappears in a search box |
| **A step a person may not perform is shown locked, with what they would need** | Silently missing options make people think the product cannot do it |
| **A catalogue says honestly what it is leaving out** | "Six shown; more exist for builders" - and the full list is available to those allowed |
| **An edit that changes something shared says so first** | "This rule set is also used by two other agents" before the save, not after |

## Auditing an interface that has grown

Before changing anything, list every destination and decide one action for each:

| Action | Meaning |
| --- | --- |
| Keep | Already about the work |
| Merge | A second view of something that has a home |
| Move | Belongs under administration or settings |
| Hide | Implementation detail; reachable by those who administer it |
| New | A real gap: something people need that has no place |

Count destinations before and after. State the finding in one sentence - usually that the capability is fine and the navigation is the problem. Every feature in the old list appears in the new one or is recorded as dropped, with who agreed.

## Checks

1. Sign in as each role. Is anything shown that the role cannot use? Is anything it needs more than two steps away?
2. Search for a hidden destination by name as a non-administrator. Nothing.
3. Call the interface behind a hidden screen with that role's credentials. Refused.
4. Ask a new user to find the three most common tasks. Time it.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#disclosure
