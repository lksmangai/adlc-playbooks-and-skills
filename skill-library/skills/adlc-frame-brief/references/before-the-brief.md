# Before the brief: which capability, and is the process worth automating as it stands?

A frame brief describes one capability well. It cannot say whether this was the right capability to pick, or whether the process under it should be automated in its present shape. Settle both first.

## 1. Start from the outcome, not from the agent

Write one sentence a sponsor would sign: the business result, the number that shows it, and by when. If the sentence names a model, a tool or "an agent", it is a solution looking for a problem. Rewrite it.

## 2. Place it on a capability map

List what the business unit does as capabilities - verbs a customer or regulator would recognise, not systems or teams. For each candidate, one row:

| Capability | Value stream it serves | Volume per period | Value at stake | Rules: written, tacit or disputed | Data: where, and how clean | Reversible? | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- |

Then rank, and say why the one in front of you is first:

- **High volume, written rules, reversible effect, clean data** goes first. It earns evidence fastest and fails cheaply.
- **Disputed rules** are a decision for people before they are a task for an agent. Automating a disagreement makes it faster, not smaller.
- **Low volume** rarely repays the gates. Say so.
- A capability another one depends on comes before it, however dull.

One row is a pick, not a map. If only one capability was considered, write that down as the finding.

## 3. Walk the process as it is, before designing how it should be

Draw the as-is flow with **adlc-process-flow**, from the people who do the work, not from the procedure document. Then answer four questions:

1. **Where does the time go?** Name the step where work waits longest. That is the bottleneck; anything automated elsewhere moves the queue, not the result.
2. **What would a non-AI fix do?** Removing a hand-off, a duplicate entry, an approval nobody reads, a missing field at intake. State the gain, measured or assumed. This is the baseline an agent must beat.
3. **Is the work done the same way twice?** If three people do it three ways, standardise first. An agent learns one of the three, or an average of them that nobody does.
4. **What does the process produce that nobody uses?** Stop producing it. Do not automate it.

Only what remains after those four is the agent's scope. Often it is smaller than the idea that started the conversation, and better.

## 4. Challenge the plan before it becomes a brief

Ask the person to defend it, one question at a time, until an answer is "I don't know":

- What happens to this work today when nobody does it for a week?
- Who loses something if this succeeds?
- What is the cheapest way this could be wrong, and how would we find out in the first month?
- Which of these numbers was measured, and which did someone say in a meeting?
- If the agent were removed after a year, what would be left that was worth having?

Each "I don't know" becomes an open question on the brief with an owner. Do not answer for them.

## Output

Half a page, kept with the brief in `.adlc/frame/`: the outcome sentence, the map with its ranking, the as-is flow's bottleneck, the non-AI baseline, and the open questions. The frame brief cites it.

This is the short form, for work the team already knows. When the request comes from outside the team, or a wrong start would be expensive, run **adlc-discovery**: it keeps a graded record and ends in a signed verdict.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#beforebrief
