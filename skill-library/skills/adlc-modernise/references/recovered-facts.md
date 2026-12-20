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

Go deeper: https://agentic-ai-modernise-or-overlay.netlify.app/#provenance
