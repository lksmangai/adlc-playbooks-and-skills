# The interview before the brief

A brief written from the first description records the first description. Before filling the template, interview the person who wants the capability until the decisions that shape it have been made out loud.

## How to run it

| Rule | Why |
| --- | --- |
| One question at a time | Each answer changes the next question |
| Give your recommended answer with every question, and why | A one-word "yes" is a decision; a wrong recommendation shows where the misunderstanding is |
| Never ask what you can look up | Read the code map, the documents and the numbers first. Ask whether what you found is still true |
| Ask for decisions, not descriptions | "Who is told when the agent declines a case?" not "Tell me about the process" |
| Walk the tree | Every decision opens the ones that depend on it. Stop when each branch ends in something a test or a number could check |
| No cap on the number of questions | If it does not converge, the scope is too large: split the capability and settle one part |

## The questions a brief cannot be written without

1. Whose time, money or risk changes if this works, and by how much? What is that number today, and where does it come from?
2. Which cases are in, which are out, and who decided?
3. What must this never do? Each answer becomes a prohibition with its own test.
4. What does a person still decide, and what would make that decision safe to hand over?
5. What is the cheapest thing that would do the job - a rule, a form, one model call? Why is that not enough?
6. What happens to a case the agent declines, and who owns that queue?
7. How will we know it has stopped working? Who looks?
8. What would make us stop the project? Write the stop criteria before the build.

## What to do with the answers

- An answer becomes a line in the brief. A question nobody could answer becomes `[unknown]` with its owner, never a plausible guess.
- Keep the questions and answers with the brief. They are the record of why the scope is what it is.
- A person who answers "you decide" has not decided. Offer the recommendation again as a choice, and record who accepted it.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#baseline3
