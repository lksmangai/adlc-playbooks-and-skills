# What the model reads: designing the context

Use when designing or reviewing what reaches the model on each step: the order of the window, its budget, what happens when it fills, what is remembered, and what is cached. Also when "the agent forgot its rules", "answers got worse as the session went on" or "the cache hit rate fell".

What reaches the window is a design, not a side effect. Review it as one.

## Seven sources, one rule each

| Source | The rule |
| --- | --- |
| Intent: the task, the role's instructions, the output schema | Fixed and versioned. First in the window; the run records the version |
| What the model already knows | Never the source of a fact a rule reads. No approved source means "unknown" |
| Business definitions and the knowledge release | Read from the approved, versioned release only |
| Records from systems of record | Fetched by a read tool under the run's principal, with the value and its as-of time |
| Where this run is now | Taken from the durable run, never rebuilt from the conversation |
| Earlier turns and tool results | Trimmed and summarised to what the step needs. A summary keeps the untrusted mark of what it summarised |
| What experts know but have not written | Written down and reviewed first. It does not enter the window as itself |

## Six design rules

1. **Stable first, changing last.** Instructions and definitions at the start; the case and the user's text at the end. This is what lets a provider's prefix cache work. A refactor that reorders the prompt can destroy the cache hit rate without changing one output, so a prompt reorder is a cost change and is reviewed as one.
2. **Untrusted content is fenced.** Retrieved passages and tool results sit in a marked block apart from the instructions, so the model and the checks can tell data from direction.
3. **Select, do not pack.** More context is not more grounding: answers get worse when the relevant passage is buried in the middle. Each step has a token budget, and the budget is deliberately not filled.
4. **The window has a manifest.** The run records which pieces went in, at which versions and with how many tokens, so a replay rebuilds the same window.
5. **Assemble in code, behind a contract.** A context builder has declared inputs, a budget, an order, a manifest and tests. String concatenation inside a prompt template has none of them.
6. **Give each agent the tools its manifest declares and no more.** Every tool definition is paid for on every call, used or not, and a long tool list lowers tool choice as well as raising cost. Record definition tokens per call on their own line.

## When the window fills

A reset is a correctness event, not only a cost event. Compaction rewrites the run's working memory as a summary, and a summary keeps what the summariser thought mattered.

- **Rules do not live in the history.** The policy, the task and the constraints are re-read from their versioned source after every compaction, never carried inside the summary. Agents have been shown to break a tool policy more often once their history has been compacted.
- **A compaction keeps what still constrains the work:** what was tried and failed, what was created, which assumptions were disproved, which approvals stand, and what is still unknown.
- **Progress lives in the durable run or in files,** not in the window. Working memory is never the only record of progress.
- **A large tool result goes to a file.** The window gets a pointer and the part the step needs. The file keeps the untrusted mark.
- **Count resets per session.** A rising count is the earliest sign a capability has outgrown its context strategy.
- **Test it.** Run a long case past the point of compaction and assert that the policy still refuses what it refused at the start.

## What is remembered

Four kinds of memory, four write rules. They do not share a retention period, a trust level or a write path.

| Kind | Write rule |
| --- | --- |
| Working: the window and scratch state | Discarded at the end of the task |
| Episodic: history, run summaries, a saved reflection | Scoped to tenant and user, with a retention class. One built from tainted input is never kept |
| Semantic: facts and organisational knowledge | Enters through the knowledge release, with review and a version. An agent does not write it directly |
| Procedural: prompts, code, weights | Changes through the release lane for that kind of change |

## Findings to raise

- A prompt built by concatenation, with no manifest of what went in.
- Policy text that exists only in the conversation and would not survive a compaction.
- Retrieved or tool text placed among the instructions.
- A budget that is filled because it is there.
- A memory an agent can write that a later run treats as fact.
- A cached prefix that changes on every call.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#contexteng
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#memtypes
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#morecontext
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#windowfull
