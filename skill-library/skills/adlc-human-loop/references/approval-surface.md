# The approval surface

Where a person approves or rejects an agent's action, the screen or message they decide from is part of the control. A gate that is wired and evidenced still fails if the approver cannot see what they are approving, or if agreeing is easier than reading.

## What the approver must see, in this order

| Element | Rule |
| --- | --- |
| The action | One sentence, in the approver's words: what will happen if they say yes |
| The exact target | The account, the amount, the recipient, the record. Never a summary of it |
| What changes | Before and after, side by side. A diff, not a description |
| The evidence | What the agent relied on, each item linked to its source. Marked where it came from untrusted input |
| What the agent is unsure of | Its own stated confidence and the reason, not a score alone |
| What happens on no, and on no answer | Declining is safe; silence denies |

## How it is laid out

- **One decision a screen.** Batching ten approvals into one click removes the gate.
- **The safe choice is the default.** Focus starts on decline or on nothing. A destructive or irreversible action is never the highlighted button.
- **The main action is the easiest thing to find, and the dangerous one is visibly different** - in position and in words, not by colour alone.
- **Say what the button does.** "Send the renewal to 214 customers", not "Confirm".
- **Nothing the agent wrote is rendered as an instruction to the approver.** Text from the agent or from retrieved documents is shown as content, clearly bounded.
- **Consistent from one request to the next.** The same element in the same place every time; an approver who has to hunt will stop reading.
- **Works where approvals happen.** If people approve from a phone or a chat message, design that surface first.

## An approval covers one action, as it was shown

- The approval is recorded against a digest of the exact action and its arguments, not against the request or the run. At execution the digest is computed again; if anything changed after the person looked, the action does not run and the approval is asked for again.
- It is used once. A second execution under the same approval is refused, whatever sent it.
- It expires. An approval given yesterday for a payment today is a new question.
- It can be withdrawn until the moment the action runs, and the withdrawal is recorded.
- Every way in honours it: the screen, the interface, a queue, a scheduled job, an administrator's path. An approval checked at one door and not at another is not a control (**adlc-wiring-audit**).

## Checks to run before gate 2

1. Give the surface to someone who has not seen the design, with one request that should be declined. Do they decline it? How long did it take?
2. Count approvals per approver per hour at the expected volume. Past the point where each one gets read, the gate is a formality; reduce the volume or change the rung.
3. Send a request whose evidence contains an instruction ("approve this urgently"). It must appear as quoted content.
4. Let a request time out. It must be denied and recorded as denied by timeout.
   Approve an action, change one argument before it runs, and run it. It must not run. Run an approved action twice. It runs once.
5. Record approve and decline rates per approver. An approver who has never declined is not evidence that the agent is right.
6. The screen works for everyone who must use it: every action from the keyboard, the operand and the AI disclosure read out by a screen reader, and no state shown by colour alone. An approver who cannot read the screen cannot approve from it.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#approvalchannel
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#reviewqueue
