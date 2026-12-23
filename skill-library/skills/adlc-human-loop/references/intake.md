# How work arrives

An agent has doors. If the only one is a "run" button, nobody will use it twice. Design the doors work already comes through: a message to a shared address, a task raised in the system of record, an event from another system, a schedule.

## Rules for every door

| Rule | Why |
| --- | --- |
| **Store before you route** | Every arrival is written down first, then matched. What nothing wanted is then as auditable as what started a run |
| **Every arrival ends in one of three states, with a reason in plain words** | *Routed* (to which capability), *ignored* (no rule matched, or the sender is not allowed), *failed* (and why). No fourth, silent state |
| **The rule that starts a run can be read by the person who owns the work** | "Subject contains *certificate*, from an address at the client" - not a score, not a pattern only an engineer can read. They must be able to say what it will and will not pick up |
| **A rule can be tried before it is trusted** | Fire a realistic example at it and see which capability would start, without starting it. "Will this pick up my message?" is answered by running it |
| **A door says what it listens for, and all doors are visible in one list** | One place shows everything that can start a run, and for which tenant |
| **An address or endpoint belongs to one tenant** | It cannot be claimed twice. An unguessable address is a credential: rotate it like one, and never log it whole |
| **Only declared senders are accepted, where the channel allows** | An open door is an injection path. What arrives is untrusted content and is marked so |
| **An unknown kind of task is refused with a reason** | Not guessed at, and not dropped |
| **Pushed and polled both work** | Some systems call out when a task is created; others must be asked. Support the one the source can do |
| **The same arrival twice is one run** | Derive the idempotency key from the arrival's own identity |

## One configuration, however it starts

A capability asked for in conversation and the same capability run on a schedule use the same configuration. There is one scheduler and one place the settings live; a second surface edits that, never a copy of it. The screen says where the next run will execute and what happens if that place is not available.

## Checks

1. Send something no rule matches. It is stored, shown as ignored, with the reason.
2. Send from a sender that is not allowed. It is refused and recorded.
3. Send the same thing twice. One run.
4. Ask the owner of the work to read a rule aloud and predict three examples. Run them.
5. Count arrivals against runs for a day. Every difference is explained by an ignored or failed row.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/#intake
