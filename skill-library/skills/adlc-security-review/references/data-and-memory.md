# Data rules that reach memory, indexes and traces

An agent makes copies. A rule that covers the system of record and misses the copies is not being followed.

## Start from the register

What each dataset is, its class, its owner, where it may be processed and how long each copy is kept are recorded in the data register: **adlc-data-governance** writes and checks it. This reference is the security reading of the same copies: who can reach them, and who can write to them.

## Where the copies are

| Copy | What ends up in it | The rule to check |
|---|---|---|
| Prompts and model calls | Whatever was retrieved or pasted in | May this class be sent to this model, in this place? |
| Retrieval indexes and embeddings | Passages of source documents | Is access filtered for each user at query time, not only at index time? |
| Durable memory | Facts the agent decided to keep | Who can write, who can read, how is an entry corrected or removed? |
| Traces and run records | Inputs, outputs, tool arguments | Are they masked? Who can read them? How long are they kept? |
| Evaluation cases | Real inputs with their answers | The same rules as the source data. Prefer masked copies |
| Caches and exports | Anything | Do they expire? |

## Three checks that are often missed

1. **Deletion reaches every copy.** Take one record, request its deletion, and look for it afterwards in the index, the memory, the cache and the traces. Record what you found.
2. **Access is checked when the question is asked.** A document a user may not open must not come back through retrieval. Test it with two users of different rights.
3. **Memory is attributed.** Every durable entry records who or what wrote it and when. An entry with no source cannot be trusted or cleaned up.

## Retention and erasure

A period for each copy, what removes it, and an erasure request carried to a receipt from every store are **adlc-data-governance**. A copy that register does not list is a finding here.

## A cache can be written as well as read

A shared semantic or response cache serves one caller an answer another caller caused to be stored. Entries can be planted, and a crafted question can land on someone else's entry.

- Only a run whose every input was trusted writes to a cache other callers read. A run that read untrusted content writes to its own scope or not at all.
- Never cache a decision: a tool choice, a routing verdict or an approval is worked out again each time.
- Every entry records the run, the source versions and the time, so a planted one can be found and the runs it served listed.
- Flushing one scope is rehearsed. The test that one scope never receives another's entry blocks a release.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#dataops
