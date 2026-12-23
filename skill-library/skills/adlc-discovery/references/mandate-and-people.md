# The mandate and the people

## The mandate

Write six lines on day one. The person who will make the decision reads and accepts them.

| Field in `mandate` | What it holds |
|---|---|
| `decision` | The question discovery answers, in a form that can be answered no. Rewrite "an agent to do X" as "should X be given to an agent, in whole or in part?" |
| `decider` | One named person |
| `decide_on` | The decision date, `YYYY-MM-DD` |
| `time_box` | Working days and people. Two to four weeks is usual |
| `access` | Who may be interviewed, which work may be watched, which data and systems may be touched |
| `material` | What client material is collected, where it is kept, who may see it, and what happens to it on a stop |

Hold the date. If key questions are still open on it, the verdict is fix gaps, with owners and dates. Do not extend the discovery without saying so.

A refusal of access is a finding. Record who refused and why, then tell the decider.

## Five seats

Each seat needs a named person who was actually heard. `seats` holds one entry for each.

| `seat` | Who | What only they can tell you |
|---|---|---|
| `decides` | The one person who signs go or stop | What result they would sign for, and what would make them stop |
| `pays` | The budget owner for the build and for running it. Often two people | Whether the running cost has an owner after the project ends |
| `does_the_work` | People who handle the cases today, the newest and the most experienced | The real steps, the exceptions, the workarounds |
| `affected` | Whoever receives the output or is described by it | What a wrong result does to them, and whether they would know |
| `can_block` | Risk, legal, security, privacy, a staff council, the owner of a system | The condition under which they say no |

For each seat set `heard` to `true` with `who`, or `false` with `why_not`: who was not heard, why, and who spoke for them.

- `decides` and `does_the_work` cannot be left empty. The checker refuses.
- An empty `affected` seat is common and can be reasonable. Say who spoke for them and how good that stand-in is.
- Hear two people who do the work before their manager. Note where the accounts differ. The differences are findings.

## What not to do

- Do not accept a sponsor's account of the work as the work.
- Do not fill a seat with a role or a team. A seat is a person.
- Do not start a brief, a design or a prototype. Discovery ends in a decision.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#people
