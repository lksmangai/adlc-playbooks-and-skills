# Reserved acts: what the agent prepares and never performs

An approval is a person saying yes to something the system then does. A reserved act is different in kind: a law, a licence, a professional rule or a contract reserves it to a named kind of person, and no approval screen changes that. Advice only a licensed person may give; committing the organisation to a contract; signing a filing; saying something to a third party about liability.

| | An approved action | A reserved act |
| --- | --- | --- |
| Who performs it | The system, after a person says yes | The person, with their own credentials, where the act is recorded |
| What the agent produces | The action, held until approved | The pack: checks run, the draft, the evidence, what is missing |
| What is recorded | Who approved, and what they saw | Who performed it, under what authority, against which pack |
| Can a higher rung remove it | Yes | No. Reserved at every rung |

## In the design

1. **List them.** For each: the act, the rule that reserves it, the kind of person, and how their authority is checked (a licence in date, a role, a written delegation). Discovery asks; the decision record holds the list.
2. **No tool performs one.** The manifest declares no tool, adapter or credential that could. Add a fitness function that fails the build if one appears (`references/fitness-functions.md`).
3. **Readiness checks are gates.** What must be true before the person acts is checked by the system and shown passed or failed, so the person's attention goes to the judgement.
4. **Record the act and diary what it starts.** A reserved act usually starts a clock: a document due, a temporary cover that expires, a filing window. Recording the act sets the follow-up.
5. **The surface says which it is.** A person must be able to tell "I am approving the system's action" from "I am doing this myself and the system is recording it" (**adlc-human-loop**).

## Reviewing

- Read every tool with a side effect against the reserved list. One match is a blocking finding.
- Ask what stops the agent drafting text that is itself the reserved act (advice, an admission). The answer is a rule in code on the outbound path, not a line in a prompt.
- You do not decide whether an act is reserved. A named person with the authority to say so does, in writing; you record who and when.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#reservedacts
