# The intake screen

Six questions, answered in the first week. The screen does not replace a lawyer. It makes sure the question was asked before anything was built.

## The six questions

| `id` | Question | If yes |
|---|---|---|
| `SC1` | Is this a use the law forbids where it will run? | `prohibited`. The only verdict is stop |
| `SC2` | Does it make or shape a decision about a person's job, credit, insurance, education, benefits, health care or legal position? | `duty`, usually a heavy one |
| `SC3` | Will people talk to it, or receive what it produces, without knowing a machine was involved? | `duty` to tell them, and often to label the output |
| `SC4` | Does it read or produce personal data, or data about health, belief, origin or other protected matters? | `duty`: a privacy assessment, new or updated |
| `SC5` | Is the work in a regulated sector, or does a regulator expect to be told? | `duty`: the named rule and who knows it |
| `SC6` | Does a customer contract, a supplier's terms or your own policy restrict AI, or where data may be processed? | `duty`: a condition on the design, or a contract to change first |

## Who is affected

The six questions ask what the rules require. Ask also who the work touches, because that list is longer than the list of users.

- Name the people affected who will never use it: the person the decision is about, the staff whose work changes, the people in the data.
- For each group, write the benefit and the harm that can reasonably be foreseen, including from misuse and from a wrong result that looks right.
- Record what would make the harm worse: scale, a result that cannot be reversed, people with no way to object.
- This is the start of an impact assessment. Where the organisation follows a standard for one, such as ISO/IEC 42005, this is its input. Where a `duty` in the screen calls for a formal assessment, its owner is the owner of that duty.
- Revisit it when the use, the people, the data or the level of autonomy changes. An assessment done once describes the system that was planned.

## Recording it

- `screen.rule_set`: which rules were read, by name.
- `screen.read_on`: the date they were read. Rules change. An answer without a date cannot be re-checked.
- Each item: `answer` is `no`, `duty` or `prohibited`. A `duty` needs its text in `duty` and a named `owner`.

An unanswered item is a gap. "Probably not" is an assumption: leave the item blank, and open key question R1 with an owner and a date.

## What you may and may not do

- You may list which rule sets usually apply to this kind of work in this place, and say what each asks for in general terms.
- Do not state that a use is lawful. Say what was read, when, and who on the client side owns the answer.
- If the person who owns the answer has not been reached, that is an empty `can_block` seat. Record it there too.

## After the screen

Each duty becomes a requirement with an owner in the frame brief, and a cost in every option that uses AI. Ask the screen again when the use, the data, the rules or the level of autonomy changes.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#screen
