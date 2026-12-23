# The handover pack

One set of facts - requirement baseline, decision log, registers, test results - generated into two packs. Neither is written free-hand. Where a section has no source, say so; never fill it.

| Reader | Needs | Written as | Never contains |
| --- | --- | --- | --- |
| Runs and accepts it: business owner, operations, sponsor | What was delivered; how to check each acceptance criterion themselves; what is known to be wrong; what was left out; who to call | Plain language. No ticket ids, file paths or framework names | A claim they cannot verify from their own seat |
| Changes it: the receiving engineering team | The code map; each decision with its reason; the registers; the runbooks; how to run the tests and what green means | Precisely: paths, ids, versions | Reassurance where a reference should be |

## Sign-off: four checks, each done by the receiver

- **Verifiable.** Each acceptance criterion in its original wording, with the steps to confirm it without help.
- **Acknowledged.** Each known issue: what it affects, the workaround, what happens next. One by one. A pack with no known issues has not been looked at closely.
- **Confirmed.** Everything deferred or cut, with its reason, matching what was agreed.
- **Tested.** Credentials as a list of what exists - values are entered by a person and never written into the pack. The receiver has logged in and run the first procedure before the meeting.

## The exit test

Could a team that has never seen this system take it over using only the artefacts, in a stated number of weeks? Rehearse it once with someone outside the build, using the second pack only. What they have to ask is the gap. Date the rehearsal.

Write packs to `.adlc/handover/<date>/run/` and `.adlc/handover/<date>/change/`.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#handoverpack
