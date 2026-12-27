---
name: adlc-discovery
description: "Run or review the discovery that comes before a frame brief: find out, from the people who own and do the work, whether it should be given to an agent at all, and end in a signed go, fix gaps or stop. Covers discovery, client discovery, discovery workshop, intake screen, 'are we allowed to use AI for this', stakeholder seats, question set, key questions, evidence grade assumed/said/documented/shown/measured, case walk, 'watch the work', data probe, assumption map, stop line, kill threshold, options including do nothing, playback, reserved acts, discovery.py check/sign/status/render, .adlc/discovery.json, 'sign-off withdrawn'."
license: MIT
compatibility: Requires Python 3.9 or later to run the helper scripts in scripts/; no packages to install. The instructions can be followed without the scripts.
metadata:
  version: "2.3.0"
---

# Discovery

Covers the weeks before a capability has a brief: who to hear from, what to ask, how well each answer is known, and how the decision is signed. It does not write the brief (use **adlc-frame-brief** once the verdict is go), rank an organisation's whole capability map (also **adlc-frame-brief**), or write requirements (use **adlc-requirements**). A change to something already baselined or live does not need a new discovery: use the change impact note in **adlc-frame-brief**, and reopen only the questions the change touches.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **A request arrives: "can we put an agent on this?", a new client, a new business unit**
   - Run: `python3 scripts/discovery.py init --name "<the work>"`
   - Load: `references/mandate-and-people.md`, then `references/question-set.md`
2. **Is this use allowed at all, and what duties come with it?**
   - Load: `references/intake-screen.md`
3. **Answers are coming in: interviews, documents, watched cases, a data sample**
   - Load: `references/evidence.md`
4. **What could be wrong, what else could be done, how will success be known**
   - Load: `references/assumptions-and-options.md`
5. **The decision is due, or the record changed after it was signed**
   - Run: `python3 scripts/discovery.py check`, then `status`
   - Load: `references/decision-and-outputs.md`

## Procedure

1. Keep one record, `.adlc/discovery.json`. Every finding goes into it. Do not keep findings in chat, in a separate document or in a slide.
2. Write the mandate before the first interview: the decision, the named decider, the date, the access asked for, and what happens to the client's material.
3. For each question, record one of two states. **Answered**: the answer, one grade (`assumed`, `said`, `documented`, `shown`, `measured`) and each source with its date. **Open**: one named owner, a date, and what will close it. Never leave a question blank, and never write an answer you were not given.
4. Grade what you were told as it was told. A summary you wrote is not a source. If a tool transcribed or summarised an interview, check every key answer against the original words.
5. Run `python3 scripts/discovery.py check` after each working session. Report its gaps as they are printed.
6. Before the decision, read the findings back to a named person on the client side and record it: `discovery.py playback --with "<person>" --correction "<what they changed>"`.
7. A person signs, never the agent: `discovery.py sign --role sponsor|delivery|risk --by "<person>" --verdict go|fix|stop`. Run it only when that person has said so in this session or in a record you can cite.
8. Write the outputs with `discovery.py render`. Hand them over as they are. If they say DRAFT, say so.
9. On a go, pass the record to **adlc-frame-brief**. On a stop, carry out what `stop.material` says and report it done.

## Rules

- A key question is never closed on an assumption or on one person's word. If `check` refuses, raise the grade by going to look. Do not reword the answer.
- Exit codes are the answer: `check` 0 means nothing stands in the way of a go, 2 means gaps. `status` 0 means a go signed against the record as it is now. Any other exit means stop and report.
- Never edit `signoffs` or `playback.key_answers` by hand. If an answer changes after signing, the sign-offs no longer count, and that is the intended result.
- An owner is a person. "The client", "TBC" or a team is refused.
- A test that was not run is recorded as `not_run`. It is not a pass.
- Names, quotes and client documents in the record are the client's material. Follow the mandate for where they are kept, and do not paste them into other files.
- The checker counts sources and reads grades. It cannot tell whether an answer is true. Say that when you report a clean check.
