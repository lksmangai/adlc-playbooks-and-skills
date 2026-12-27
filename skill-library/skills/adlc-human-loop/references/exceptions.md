# Exceptions: one contract, and where each one lands

A capability is defined by what it does with the cases it cannot finish. Give every step one contract to raise into, so an exception is the same kind of object wherever it started.

## The contract

| An exception says | Because |
| --- | --- |
| What happened, as a class from a short fixed list | Free text cannot be counted or routed |
| Which business object, by its identifier in the system of record | People work on accounts and cases, not run ids |
| What is being asked: one specific thing | "Please review" is not a task |
| Who can do it: a role, resolved to a named person | Owned by a team is owned by nobody |
| By when, and what happens then if nothing is done | A deadline nobody set is found by missing it |
| Where it lands: the place that person already works | A second inbox is the one that is not read |

```
class        : [from the fixed list]
object       : [identifier in the system of record]
ask          : [one action, in the reader's words]
for          : [role] -> [named person]
outside_clock: [date, and what sets it: law | contract | notice]   (blank if none)
due          : [date, earlier than the outside clock]
if_not_done  : [escalate to ... | hold | cancel]
lands_in     : [task in the system of record | queue | email | webhook]
evidence     : [what the person needs to see, with sources]
```

## Rules

- **Every item in a batch gets an outcome.** When a run over many items ends, each is in exactly one stated state and the counts add up to what went in. Report the count in no stated state; it should be zero.
- **Two clocks.** The outside clock is set by a law, a contract or a notice and cannot be moved. The team's deadline is derived from it, earlier. Both are on the exception. Neither lives only in an email.
- **The response follows the ground.** For each class decide beforehand who can cure it: the customer (ask, and chase), nobody (escalate at once), or it is a commercial choice (hand it to its owner with the clock attached).
- **A long wait is its own run.** Work that waits days for someone outside is handed to a small run that holds the wait and wakes on the reply or the deadline.
- **Closing is evidence**: what was done and by whom. "Closed without action" is a class, and it is counted.
- **Word it the reader's way.** The class list is fixed; the sentence the person reads uses their own terms for the work, set in configuration.

## Standing instructions, suppressions and permissions

Promises made in conversation ("always copy this address", "never contact this person", "nothing automated for this account") are records the platform reads, not memory.

| Kind | Held as | Checked |
| --- | --- | --- |
| Standing instruction | A record with an owner, a start, a review date and the authority it was given under | By every run it applies to |
| Suppression | One list, read by every capability | In one place, before any outbound step. The default when nothing is listed is written down |
| Permission to contact | Person, channel, purpose, date | Before the contact. Expired or unknown means do not contact |

## Reviewing

1. Take one finished batch. Do the outcomes add up to the input?
2. Read five open exceptions. Does each name a person, an action and a date?
3. Find an exception with an outside clock and ask where that date is recorded.
4. Ask how a "never contact" instruction given today reaches a capability built next month.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#exceptioncontract
