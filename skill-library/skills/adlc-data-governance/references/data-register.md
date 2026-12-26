# The data register and the store map

One file says what the capability reads and where every copy lives: `.adlc/data-register.json`, or the place the profile names. It opens with `"version": 1`, the version of this format. `data_register.py check` reads it, and `data_register.py schema` prints the same format as a JSON Schema.

## Datasets: what is read

| Field | What goes in it |
| --- | --- |
| `id`, `what` | A short name, and one line a non-specialist can read |
| `owner` | The named person who can say whether this use is allowed |
| `class` | The class under the organisation's own scheme, from the profile |
| `personal` | `true` or `false`. Pseudonymised data is personal. Unknown is not an answer |
| `purpose` | Why this capability reads it. One purpose; a second use is a second decision |
| `basis` | For personal data: the consent, contract term or rule that allows this use, as the owner stated it |
| `basis_evidence` | For personal data: where that basis is written. A file in the repository, a link, or a record id. A file path must exist |
| `processed_in` | Where it is stored and processed, and whether any of it crosses a residency boundary |

## Stores: where the copies are

An agent makes copies. One run commonly leaves data in six places, and each has its own clock.

| Store | What ends up in it |
| --- | --- |
| The source system | The records themselves |
| Model calls | Whatever was retrieved or pasted into the prompt. Name the endpoint and its retention terms |
| Retrieval index and memory | Passages, embeddings, facts the agent kept |
| Run records, audit trail, approval records | Inputs, decisions, who approved what |
| Traces and replay corpus, evaluation cases | Real inputs with their outputs |
| Caches, exports, backups | Anything |

The `.adlc/` folder is a store too. Its records name approvers and owners and can quote inputs, so it has its own row: what it holds, the period your retention rule gives evidence, and what removes it.

For each store the register records `holds` (which datasets), `keeps_for` (a period, or the rule that sets it), `removed_by` (what actually removes the data), and where it holds personal data `on_erasure`, `erasure_tested` (the date an erasure was last tried there) and `erasure_evidence` (where the result of that trial is kept).

## Four labels, set at the door

Class, purpose, retention class and the source's entitlement are attached when a record arrives and travel with it. The filter that decides who may see a passage reads a label that was set at ingestion; it does not work the answer out at query time from the text.

- Raw data lands as it arrived: append-only, restricted, classified on arrival.
- A cleansed stage enforces the schema and applies masking from the labels.
- Agents read only the serving stage, where each term has one definition and an owner.
- A source past its freshness or quality limit makes the run abstain. It does not guess.

## Questions to settle before the brief is signed

1. Where is each dataset stored and processed, and does any of it cross a residency boundary? Residency decides the architecture, not the other way round.
2. Which model endpoints see it, and on what retention and no-training terms? That is a contract term, never an assumption.
3. Is any of it used to train or improve a model outside the organisation's control?
4. Who owns what is built from it: the evaluation set, the index, the decision records?

## Findings to raise

- A dataset with no owner, or an owner who is a team.
- Personal data with no stated basis, or a purpose wider than the one the owner agreed.
- A store the register does not list. Search the code for where prompts, traces and caches are written.
- A fallback route or a second model endpoint that takes the data across a class or residency boundary.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#dataregister
