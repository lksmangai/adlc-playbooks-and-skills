# Before you write

Two things are settled before any code: what is being built, and whether it already exists.

## Settle what is being built

Most wasted changes are correct implementations of the wrong thing. The cure is an interview, run by the agent, before the first edit.

| Rule | Why |
| --- | --- |
| One question at a time | A list of ten questions gets ten shallow answers. Each answer changes the next question |
| Every question carries the answer you would recommend, and the reason | The person can say "yes" in one word, and a wrong recommendation is itself a finding |
| Never ask for what the repository, the documents or a command can tell you | Look it up, cite `path:line`, and ask only whether it is still true |
| Ask about decisions, not preferences | "What happens when the reference does not resolve?" not "How should errors be handled?" |
| Follow each decision to the ones that depend on it | Stop when every branch ends in a behaviour that could be tested |
| If the questions do not converge, the scope is too large | Say so. Split the work and settle one piece |

Finish by writing the agreement down, in the change description or `.adlc/frame/`:

```
Building:      <behaviours, each one testable>
Touching:      <files or areas>
Not building:  <what was raised and left out, and why>
Assumed:       <anything nobody answered - each one marked as an assumption>
```

In an unattended run there is nobody to ask. Take the most conservative reading, record every assumption with `approved_by: agent`, and stop where a wrong assumption could not be undone.

## The reuse ladder

Walk it top to bottom. Stop at the first rung that does the job, and record which one it was.

| Rung | Look for | How to check |
| --- | --- | --- |
| 1. Nothing | The behaviour is already there, or a setting turns it on | Search the code map and the configuration; run it |
| 2. This codebase | A function, component or pattern that does this already | Search for the behaviour, not the name you would have chosen |
| 3. The language's standard library | Dates, parsing, retries with back-off, paths, collections | Read the library index for the installed version |
| 4. The platform | What the browser, the database, the framework or the runtime gives for nothing: a native input, a constraint, a built-in queue | Read the platform's documentation for the installed version |
| 5. A dependency already declared | Something the project already ships and maintains | Read the dependency file |
| 6. New code | Only what the rungs above did not provide | - |
| 7. A new dependency | Last. It adds supply-chain surface, an upgrade duty and a licence | State why rungs 1 to 6 failed; a person approves it |

Code that is not written has no defects, needs no tests and costs no tokens to read next time. The second-best change is the one that deletes more than it adds.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#buildchange
