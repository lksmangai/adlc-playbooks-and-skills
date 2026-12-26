# Declaring the path

## Two questions first

0. **Does an existing executor already do this work?** No: this is greenfield; these gates do not apply.
0b. **Is the incumbent being retired and replaced by something not required to reproduce its behaviour?** Yes, with a signed deliberately-dropped list: **Path R**. Be slow to answer yes.

## Then four, in order - stop at the first that fails

| # | Question | If no |
| --- | --- | --- |
| 1 | Is the system supported and still receiving security patches? | Path M if you own the code; Path R or a vendor exit if you do not |
| 2 | Is there an interface to sit in front of - an API, an event, a file drop - so that a seam can be placed? | Path M |
| 3 | Can credentials be scoped below everything the system can do? | Path M: an overlay with the system's full authority is not governed |
| 4 | Is there no forcing date - end of contract, end of support, regulation? | Path M or R, on the date's terms |

All four clear: **Path O**, overlay.

| Path | You own the executor? | What you owe |
| --- | --- | --- |
| O Overlay | No | A seam that is the only way in; inherited constraints registered; shadow before live |
| M Modernise | Yes, and the successor must agree with it | Parity: a parity set, a dual run, every difference explained |
| R Replace | Yes, and it need not agree | A migration: field mapping, a signed deliberately-dropped list, tranches |

## The declaration

```
Capability            : [name]
Path, with the reason : O | M | R - [which check decided it]
Executor              : [system, owner, support status, patch status]
Seam                  : [where the governed layer sits; entry points covered n of m]
Crossing height/order : [what is transformed, and which component first]
Target autonomy       : [rung, and the readiness level that allows it]
Parity or scope       : M: parity set and dual-run period | R: deliberately-dropped list, signed by [name]
Rollback              : [what it means on this path, and when it was last run]
Exit                  : [which exit: switch it off | take it elsewhere | hand it over; and the date each was rehearsed]
Hard rails            : [the rails that decide this path]
```

## The seam register

List every entry point to the executor: interactive screens, APIs, batch jobs, file drops, direct database access. For each: covered by the governed layer or not, and the evidence. The seam is a choke point only if it is exclusive - report coverage as n of m.

## When the screen is the only door

An agent that drives a screen takes everything on it as possible instruction: a page, a preview, a pop-up, hidden text. Telling the model to ignore these has not held up in tests. Treat the screen as untrusted input and ask, in order; stop at the first no.

| # | Ask | If no |
| --- | --- | --- |
| 1 | Is this the only way in? No API, queue, file exchange or vendor integration does the job, and none can be obtained | Use the other way |
| 2 | Does the contract for that system allow automated access? | Stop |
| 3 | Can the session be confined: its own low-privilege account, one application, allowed addresses only, no saved credentials for anything else? | Not acceptable |
| 4 | Is every action reversible, or held for a person who approves it somewhere other than the automated screen? | Reads only |
| 5 | Can the end state be read back another way after each action? | Reads only |
| 6 | Is there an owner and an exit date in the seam register? | Not yet |

Six times yes allows it at a low rung and no higher. Fix the steps from the task before the screen is read, and have the part that reads the screen return values in a fixed shape, never free text that becomes the next instruction. Screenshots kept as evidence follow the retention rule of the run record.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#chooser

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#hazards
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#handoverpack
