# The capability's card, and the list of what it is made of

## The card

One page, for the people who use the capability and the people affected by it. Plain words.

```markdown
# <capability>                                   Version <v> · <date> · Owner <person>

**What it does.** One or two sentences.
**What it does not do.** The decisions it never makes. The cases it hands to a person.
**Who checks its work.** The review step, and who is accountable.
**What it was tested on.** The kinds of case, how many, when. What it was not tested on.
**Known limits.** Where it is weaker: document types, languages, edge cases.
**The data it uses.** Kinds of data, where it is processed, how long anything is kept.
**If it is wrong.** How to report it, who answers, by when.
**How you know AI was involved.** What is shown or said to the people who receive the output.
```

- Write it from the evidence: the requirements, the answer key's results, the threat model. Do not write a limit you have not seen, or leave out one you have.
- Update it on every change that alters a line. An out-of-date card is worse than none.

## The list of what it is made of

Often called an AI bill of materials. One row for each component.

| Column | What it holds |
|---|---|
| Component | Model, prompt, tool, tool server, skill, index, dataset, adapter, library |
| Version or digest | Exact. "Latest" is not a version |
| Where it came from | Supplier, repository or internal owner |
| What we may do with it | Licence, contract terms, data rights |
| What it can touch | Data and systems it reads or writes |
| Owner | A named person |
| Last checked | Date |

Rules:

- Generate what you can from the manifest, the lock files and the registry. Typed lists go stale.
- Include prompts and indexes. They change behaviour as much as a model does, and no package manager sees them.
- Where the organisation already produces a software bill of materials, extend it in the same format. Open formats now cover models and datasets.
- When a supplier announces a fault, a withdrawal or a change of terms, this list answers "does it concern us" in an hour. Test that once.
- A component that is not on the list is not allowed to load. **adlc-harness-guard** covers vetting a third-party one.

Go deeper: https://agentic-ai-operations-playbook.netlify.app/#fleet
