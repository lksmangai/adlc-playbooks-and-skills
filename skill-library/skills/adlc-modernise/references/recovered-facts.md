# Every recovered fact carries how it was established

Every entry in a dependency map, a constraints register or an entry-point inventory carries one mark.

| Mark | Means | How it may be used |
| --- | --- | --- |
| `extracted` | Read directly from code, schema, configuration or a production trace. A parser could have produced it | As a fact |
| `inferred` | Your reading of a link nobody wrote down: a naming convention, a call by reflection, a job that appears to feed a report. Carries a confidence 0.0-1.0 | As a lead. Probable in impact analysis. Promoted only when a person confirms or a characterisation test passes |
| `ambiguous` | Two readings the evidence cannot separate, or a link with no visible other end | Goes to the person who knows why. Never loaded automatically. Never settled by re-running the model |

## Rules

- Set the mark when the fact is recorded. Cite `path:line` for every `extracted` entry.
- You may not promote your own `inferred` entry by re-reading it.
- Publish the share still `inferred` or `ambiguous`. It should fall before each gate.
- Regression scope when a component changes: re-test everything `extracted` as depending on it, sample what is `inferred`, ask about what is `ambiguous` before the change is planned.

## Where knowledge goes

| What | Home |
| --- | --- |
| Constraints the system imposes | The inherited-constraints register |
| Behaviour | Characterisation tests, captured from production behaviour |
| Reasons | Decision records, each with a scope and an owner |

A conversation is not a home.

## More than one source for a rule

A model reads old code quickly and explains it fluently, and it is confident whether or not it is right. Treat its explanation as `inferred` until something else agrees.

| Source | What it gives | Its blind spot |
| --- | --- | --- |
| The code | What the system can do | Paths that never run, and rules that live in data or in configuration |
| The data, and how it changes | What the system does: which fields change together, in what order | Why |
| The screens and reports | What the users were shown and asked | Batch work nobody sees |
| Logs and traces from production | Which paths run, how often, with what input | Rare paths, such as year end |
| The people | Why, and the exceptions done by hand | Memory, and what was never written down |

- A rule is `extracted` when it is read directly from one of these. It is confirmed when a second, different source agrees. Record both.
- Where the code and the observed behaviour differ, the behaviour is what the business runs on. Record the difference and ask which is wanted. Do not pick.
- Capture behaviour as characterisation tests before changing anything, wrong behaviour included. A known defect goes on the deliberately-dropped list with a decision by a named person, not silently into the new system or out of it.
- Prove parity by running old and new on the same input and reconciling the results, by count and by value, for a stated period that includes the rare cycles.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#provenance
