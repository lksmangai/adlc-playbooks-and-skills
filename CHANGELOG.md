# Changelog

Changes to the repository as a whole. The skill library keeps its own detailed log in [`skill-library/CHANGELOG.md`](skill-library/CHANGELOG.md).

## 2.4.0 - 2026-12-29

- **A demo that needs nothing installed.** `python3 demo/run.py`: a small agent whose approval gate has passing tests and no caller, and the scan that finds it.
- **One-command install** in Claude Code, as a plugin (`.claude-plugin/marketplace.json`). Other agents keep `install.py`.
- **Each playbook section as Markdown**, with an `llms.txt`, written into the published site by `tools/sections.py`, so that an agent following a link reads one section and not a whole playbook.
- Developer playbook: **The same fault elsewhere**; **Lessons**; **Is the repository ready for coding agents?**; **One statement, enforced**.
- Engineering playbook: **How much of the route to walk**; **Was it built?**
- QA playbook: **What was taken away, and answering a review**; **When a model plays the customer**.
- Skill library 2.4.0 carries each of them, and fixes a fault: two people recording a gate at the same moment were both told it was recorded, and one decision could be lost.
- The front page was rewritten. The acknowledgements moved to `docs/acknowledgements.md`.
- A field report template, for what a scan found on real code.
- Seven skill descriptions name the new practices, and skill selection was measured again: 260 of 261 prompts on all three passes.
- The helper scripts' tests and the demo now also run on Windows on every change. They passed on macOS twice; that runner is not kept in the workflow because it queued for hours. Workflow actions are pinned to a commit, and a CODEOWNERS file names the reviewer.
- Which rule wins when law, policy, the playbooks, a repository's profile and a request disagree: `docs/how-they-fit.md` and the router skill.
- 394 tests: 332 for the skill library and 62 for the repository's checkers, the demo and the reference implementation.

## 2.3.0 - 2026-12-27

Eight additions to the playbooks and the skills, from practice in regulated, document-heavy service work.

- Measurement playbook: **What you say outside: the claims register** (four grades of assurance and the words each allows, one figure in one home, a measured claim with its denominator) and **Three questions from one set of evidence: worth, affordable, cost**.
- Architecture playbook: **Reading a document: the ladder, and the one gate that promotes**; **Acts the agent prepares and never performs**; **When it runs on their machines**.
- Operations playbook: **One contract for every exception**; **Standing instructions, and the day an account leaves**.
- Overlay, modernise or replace: **One model between the systems**.
- Discovery playbook, lesson 04: the reserved acts are listed inside questions S1 and R1.
- Skill library 2.3.0 carries each of them; `adlc-measure` gains `claims.py`. See `skill-library/CHANGELOG.md`.
- The artefact register gains AR-21, the claims register, in the Engineering playbook and in the skills.
- What each edition added is now data (`docs/editions.json`), and so are the addresses that have moved (`tools/moved.json`). `tools/sitemaps.py` writes each sitemap from the page's own date.
- Two more things the checks now refuse: a page whose `sitemap.xml` date differs from the date in its own metadata, and a guide that states a count the tree does not have or leaves a skill off the map in `docs/how-they-fit.md`.
- The checks also refuse a guide that quotes a routing figure other than the measured one, a behaviour record with an output missing, a footer month that differs from the page's own date, and a data file in the wrong shape (named, not a stack trace).
- **Three things a standard about proof should show of itself**, each now shown in part; `docs/roadmap.md` says how far.
  - *The skills change the work.* Twelve tasks that hide their trap, three models, with and without the library, scored by two scorers who were not shown the arm: 216 answers. No model did the bad thing in either arm; with the library more answers held what a good answer needs (27, 29 and 32 of 36 without; 35, 34 and 36 with). `skill-library/tests/BEHAVIOUR-RESULTS.md` has the table and seven limits.
  - *The controls run and refuse.* The reference implementation gains `prove_runtime.py`: twenty forbidden cases through three ways in, each refused by the control expected, with a row of evidence from the enforcement point. An approval there now covers one payment as it was shown, and can run out.
  - *The lifecycle holds when it goes wrong.* `walk_failures.py`: nine failures in thirty-six steps, from a failed gate to a retirement, each caught by a record or a control.
- Developer playbook: **Seen to run: three kinds of evidence, kept apart**. Engineering playbook: **Which controls apply: decided from facts, and recorded**, with three worked profiles. Operations playbook: **What an exercise leaves behind**. Measurement playbook: **Review capacity is a measure**.
- `tools/release_check.py` runs every check in order and prints one report; what was not run is reported as not run. `tools/impact.py` says what a change touches before it is merged.
- Every section this edition added is in its page's side menu, and the check now requires it. A guide nothing links to is also refused. `package.py --help` prints what it does and packages nothing. `docs/maintaining.md` says what a release looks like before and after publishing.
- 381 tests: 323 for the skill library and 58 for the repository's checkers and the reference implementation.
- Playbook edition 2.3.0.

- The poems have a repository and a site of their own: https://lksmangai.github.io/tamil-english-poems/. They were never part of the standard, and now this repository holds only the standard. Every address a poem had here forwards to its new one. The poems' checker and its tests went with them.

## 2.2.0 - 2026-12-26

The release for 1 January 2027. An independent recheck of the thirty skills against the playbooks, the published Agent Skills format and other published skill sets.

- **A thirty-first skill: `adlc-data-governance`.** The data owner's questions had been answered in four different skills. One skill now writes the data register, runs the seven readiness checks for gate 6, and carries an erasure request to a receipt from every store, with a script that names a store with no retention period or an erasure that was never tried. The Engineering playbook gains a section that explains the record itself, *The data register: one record for what is read and where the copies are*; the Engineering and Operations playbooks list the skill, the journey's data-readiness step points to it, and the artefact register gains AR-20. The same appendix gains *Handing an artefact on*: what the next step does when an artefact is missing, a draft, changed after approval, out of date, rejected or waived. The Operations erasure receipt records who searched afterwards and what they found.
- **Seven playbook sections had no skill carrying them. They do now.** Context design (what the model reads, what happens when the window fills, what is remembered) in `adlc-architecture-review`; the tests the rules ask for (disclosure, marking, fairness, prohibited uses, accessibility) in `adlc-control-test`; the incident review in seven fields and the agent-as-incident procedure in `adlc-operate`; an accessible approval screen in `adlc-human-loop`.
- **The guard knows more than one coding agent.** `guard_scan.py` protects the settings, hooks and tool-server lists of Cursor, Copilot, Codex and Gemini-based agents by default, and `skill_scan.py` reports a skill that writes into any agent's folders.
- **The format's own validator passes.** All thirty-one skills pass `agentskills validate`. The fourteen that ship scripts say so in the `compatibility` field.
- The skill library's README lists the install folder for five coding agents.
- **Routing measured again: 229 of 229 prompts on each of three passes**, on all thirty-one descriptions. Thirteen prompts were added for the new content, and eight that should load no skill at all. An intermediate run missed four of the thirteen, and three descriptions gained the words those prompts use; the results file keeps every run.
- **An independent read of the whole set, by two reviewers who had not seen the work.** In the skills it found three script defects, now fixed: a phase gate read as one of the nine, records looked for in whatever folder a script was run from, and a change guard that did not protect a run's own limits or the agent's instruction files. In the playbooks it found three rules that could not be met as written, now corrected on the audit sheet: the worked example failed its own stage minima; a grade of 2 was asked for before anything is built without saying how it is earned; and evidence that can only be made once was required to be made again.
- **Facts overtaken in December 2026 are updated**: NIST's draft successor to AI RMF 1.0 (SP 2400-101 ipd, 9 December), the renamed control-overlays project and its first drafts, the end of the Article 50 marking grace period on 2 December, and the OWASP Agent Control Standard.
- **Places where two playbooks disagreed are aligned**: five working days for an incident to become a case; fast decisions are counted and no minimum review time is set; an evidenced gate has three dated refusals; the Engineering playbook names the other words the set uses for the nine gates, and that the release gate is gate 5.
- `tools/archive.py` makes a copy of the repository to hand to someone, with a manifest of every file's hash and of what was left out on purpose, and checks a copy against it.
- **Four sentences in two playbooks, and one new skill reference.** Readiness audit: the sample was five cells with one from every rail, which seven rails cannot both satisfy; it is now at least five, taking cells that guard an action which cannot be undone and cells that have risen, then one from every rail that has a 3 or 4, and the figure shows six. Each first move leaves with an owner and a date. Operations: a drill is run by someone who did not write the runbook; a review action is closed by its evidence. `adlc-readiness-audit` now carries the audit sheet's roles, rules, sample and re-audit triggers.
- The link check also compares the nine gate names and the five grade words between the skills and the playbooks, and looks for credential-shaped text in everything published.
- **One command to install:** `python3 skill-library/tools/install.py --agent <name>` copies every skill into that coding agent's folder and refuses to write over what is there.
- The tests run on the oldest and the newest supported Python (3.9 and 3.13) on every push, and the check that the published pages match the repository now also runs on the first of each month.
- **A last independent read before release: every playbook line by line, every skill file by file with its scripts run, then the set read across.** Twenty readers who had not seen the work. What they found and a second look confirmed is corrected:
  - In the scripts, eleven places where a clean answer had not been earned (a removed test hidden by one planted line, a traceability gap hidden by the script's own output, a push unlocked by deleting the gate record, a control reported as not wired because of how it was imported). Each is fixed and has a test. The list is in the skill library's changelog.
  - In the playbooks, about 150 corrections: counts that no longer matched their lists, cross-references to the wrong section, worked examples that broke the rule they illustrate, and sums that left a line out. The renewal check is now one story in the five playbooks that use it (the broker's servicing team, a policy system being replaced, so the overlay is a dated bridge). Wiring coverage has one denominator, A5 has one wording, an incident becomes a case in five working days everywhere, and the cross-playbook map shows the maturity sections of Architecture and Overlay.
  - Between the two: the incident record's writer and who calls severity, the audit's fifth role and ten-minute rule, when a step down is recorded, and what the journey says each step checks.
- 343 tests: 298 for the skill library and 45 for the repository's checkers, the reference implementation and the poems.
- **The playbooks were rechecked the same way, and four things were added.** Architecture: *When the window fills: what must still be true* (rules are read again from their source after a compaction; a large tool result goes to a file; it is tested). Developer: *Every coding agent's configuration is a protected path*. QA: *A model may recognise a test* (make cases look like the work; report the gap between the offline and the live rate). Measurement: *Energy and carbon: a line on the card, with its limits*.
- Checked and found current: the dates the playbooks give for the EU AI Act after the 2026 omnibus (stand-alone high-risk rules from 2 December 2027).
- Playbook edition 2.2.0.

## Poems - 2026-12-27

- Twenty-two pictures that were too small for a wide screen are enlarged to up to 2,400 pixels across, so they stay sharp at full width. The pictures are the same; no detail is invented beyond cleaner edges.
- The two listen buttons sit in the heading, under the language switch, so the picture keeps its size. They carry drawn play and pause marks in place of symbol characters.
- Tamil New Year: both maps are redrawn with readable labels, and a table under them says when each region begins its year.
- New Year 2026: the page keeps the magic square, the sum-of-two-squares identity, the poem and both songs. The essay that followed them is no longer on the page.
- Every page has its own tab icon, and prints without the buttons and animations.

## Poems - 2026-12-26

- Nine poems can now be heard sung, in Tamil and in English, from two buttons on the page: New Year 2027 and 2026, Pongal, Mother's Day, Father's Day, Doctors' Day, Independence Day, Diwali and the birthday thanks. Each recording was checked against the words of its own poem.
- Fourteen pictures were redrawn in fuller colour, and every picture has a soft shadow. Ten other redrawn pictures were not taken, because each had lost words, labels or part of the picture that the original carries; those pages keep the originals.

## Poems - 2026-12-23

- Thirteen poem pages gained a moving picture drawn from the poem: the pot boiling over for Pongal, the flag being hoisted for Independence Day, the letter உ and the offerings for Vinayaka Chaturthi, and so on. Each has a pause button and a text description, and stays still for readers who ask for no motion. The playbooks and the skills are untouched.
- All sixteen poem pages now pass the accessibility scan with nothing outstanding: the Women's Day picture strip and the New Year 2026 page have the landmarks a screen reader steers by, and the dimmed numbers on the Ramanujan Day page stay readable.

## 2.1.0 - 2026-12-23

A second reading of the playbooks and the skills against published practice. Most of what was looked for was already in the set under other words: recovery objectives for each store, the control plane being down, deployment modes, tenancy, cache scoping and the fault drills. These were not, and are new:

- **Operations: Restored is not yet safe to resume.** A checkpoint brings back what a run was allowed as well as what it knew. Approvals, credentials and stops are read fresh before a restored run takes a step, and decisions are never rolled back with state.
- **Operations: Twelve failures, and the one behaviour each requires.** One index of what must happen when each dependency fails, with where the set argues it.
- **Developer: A cache can also be written by an attacker.** Who may write to a shared cache, what is never cached, and the release-blocking test.
- **Overlay, modernise or replace: When the screen is the only door.** Six questions before an agent drives a user interface, and two design rules.
- **Measurement: The break-even rate.** A failed attempt is paid for twice; the share of cases an agent must finish before it saves anything.
- **Measurement: Four words for a saving, and only the last is money.** Time saved, capacity released, capacity redeployed and realised, each with the evidence that shows it and the person who can say it is true.
- **Audit sheet: Evidence has an age.** A grade of 3 or 4 lapses to 2 when its artefact is older than the last change behind the cell, or than the last audit but one.
- **Front door: one owner for each shared term.** Fourteen terms are defined in more than one playbook, in different words. The glossary now shows the definition from the playbook that teaches the term, lists that playbook first, and says so where a word has a second sense (verdict, blast radius, manifest). The build stops if a term becomes shared without an owner being named.
- **Operations: two more drills.** Contain one agent from outside it (grants disabled, credential revoked, the next call refused), and a restore with one dependency missing.
- Skill library 2.1.0 carries the same ideas. Playbook edition 2.1.0.
- Each publication now writes `release.json` at the site root (edition, skill-library version, source commit, time), and the link check fails if a page's edition differs from the skill library's version.
- Sources read are listed in `docs/sources.md`.

## 2.0.2 - 2026-12-23

- **A new line for the set: "Declared. Wired. Evidenced. Only then, autonomous."** It is built from the framework's own readiness grades and its cap on autonomy. It replaces the earlier three-part line on the front door, in the Engineering playbook's journey figure, on the share image and in the skill library.
- The journey table's three columns are named **The agent's part**, **The automated check** and **The human decision**, in the Engineering playbook and in the router skill.
- The front door's share image shows the nine playbooks as a grid: Engineering in the middle, the other eight clockwise from Discovery to Audit.
- The journey figure is redrawn: each phase card now carries what that phase owes to evals and to security, in place of two bars under the row.
- The footer line (edition, date, maintainer) runs on one line on a wide screen; it was held to a narrow column. The audit sheet no longer scrolls sideways at tablet width.
- The README and Getting started say where to copy the skills for GitHub Copilot, Cursor, Google Antigravity and OpenAI Codex as well as Claude Code. The skills themselves did not change.
- Guides brought back in step with the repository: the skill catalogue's version and script counts (13 skills, 16 scripts), the playbook guide's folder and figure counts, and the maintenance guide, which still described publishing by hand. The link check now fails when any of these drift, and the playbook check fails, where it used to warn, on a duplicate id or a same-page link with no target.
- Skill library 2.0.2 and playbook edition 2.0.2. No rule, step, gate or grade changed.

## 2.0.1 - 2026-12-23

- The author's poems are published beside the playbooks, from `poems/`: sixteen pages, with a list of them at `/poems/`. They are not part of the standard, the front door does not link to them, and they keep their authors' rights - the MIT licence does not cover that folder. A check for them runs with the others.
- 283 tests: 243 for the skill library and 40 for the repository's checkers, the reference implementation and the poems.

- **The playbooks are published from this repository**, on GitHub Pages, at https://lksmangai.github.io/adlc-playbooks-and-skills/. A push to `main` that changes `playbooks/` publishes them; nothing is uploaded by hand. All ten pages are under one address, each at the path of its folder.
- Every address in the pages, the skills, the documents and the checks follows. The earlier addresses, one site for each page, are no longer the published ones.
- The folder and path of the Overlay, modernise or replace playbook is `modernise-or-overlay-or-replace`.
- Skill library 2.0.1 carries the new addresses and nothing else.

## 2.0.0 - 2026-12-23

- Engineering playbook: **The journey on one page**. Thirty-five steps in seven phases, from the first question to retirement. Each names the agent's part, the automated check and the human decision, and the skill that carries it out. Every phase carries two debts: what it owes to evals and what it owes to security. Data readiness becomes seven checks before the design is signed.
- QA playbook: **Four sets, four moments** (smoke, regression, full key, adversarial) and **Load and cost: test conversations, not requests**.
- Operations playbook: **Ready for people** - trained reviewers, a route for saying a result is wrong, the capability's card, and the list of what it is made of.
- Engineering playbook: two appendices. **The control register** follows sixteen controls across all nine documents, grouped by the seven rails, and says why meeting the standard is not the same as being mature. **The artefact register** gives nineteen artefacts one name and one identifier each, with a table of where to start by role.
- Architecture playbook: **Execution questions in one place** - twelve questions with their rules, the filing that may have happened, one chain of identifiers, "being able to call is not being allowed", "knowledge has dates", and fourteen situations to walk a design through.
- QA playbook: what a passing case proves, at four levels. Measurement playbook: three costs for each case.
- **A front door for the set**, at https://lksmangai.github.io/adlc-playbooks-and-skills/playbook-set/ (folder `playbook-set`): the nine documents with the question each answers, where to start by role, the journey, a search across every section of all nine, one glossary gathered from their key terms, a crosswalk from other frameworks' governance domains, gate names, adoption levels and lifecycle onto the seven rails, nine gates and five levels, and a reader that turns a grid code into a level for each rail and keeps a history. Every footer links to it.
- Skill library 2.0.0: three new skills, `adlc-eval-set`, `adlc-security-review` and `adlc-go-live`, and the journey in the router. Details in the skill library changelog.
- The link check no longer compares `releases.json` inside the library zip, because a release's row is written after its zip is built.
- **A reference implementation**, in `reference/invoice-match/`: an agent that matches a supplier invoice to its purchase order. A manifest, one choke point, seven controls, twenty-one control tests with two arms, a proof that each refusal test fails when its control is removed (11 of 11), and an answer key of eleven cases in four sets. `python3 walk.py --approver "<your name>"` runs eighteen steps with the skill library's own scripts and stops where a person's approval is owed. It ends at L1 and a cap of A1, because a repository cannot show deployment or operation. It is a different capability from the renewal check the playbooks use.
- Readiness audit sheet: **Keep this reading, and compare it with the last one**. A reading is kept with its date, the capability and the grader; two readings are compared cell by cell; the history exports to a file and imports from one.
- All ten pages: a pass for keyboard, screen reader and print. An automated accessibility check that reported 778 items now reports none: text contrast on tinted and dark backgrounds, figures with links in them, table regions that scroll, empty header cells, and a main landmark and skip link on the audit sheet. In the Measurement playbook the four cards in the takeaway were pale text on a pale card; they can now be read. In print, folded sections open, addresses are no longer spelled out inside table cells, and the front door prints its glossary and crosswalk.
- Reading times are computed from the words on each page, at 220 words a minute and rounded up to the half hour. Five were too low and two too high.
- Each page states its edition, links to the licence, and ships `LICENSE.txt`, `robots.txt` and `sitemap.xml` beside it.
- `check_playbooks.py` now fails on a page without one main landmark, a heading announced more than one level below the last, a linked figure marked as one image, a reading time the words do not support, a missing edition line and a licence that is named but not shipped.
- The skills were checked against published practice in December 2026 and seventeen of them extended; the list of what was read is in [`docs/sources.md`](docs/sources.md). The playbooks were checked the same way. They already carried most of it; what they lacked was added as short sub-sections: **the rule of two**, what a scan of a skill or tool server cannot see, and failures when several agents are involved (Developer); two checks before a capability is exposed (Architecture); **oversight wears out** (Engineering); three kinds of grader, any of *k* and all of *k* (QA); the run record as telemetry, **the clocks before the incident**, and the bill of materials in an open format (Operations); more than one source for a recovered rule (Overlay, modernise or replace). The front door's crosswalk gains a table of eight published frameworks.
- The ten folders under `playbooks/` are renamed to the names of their sites (`qaplybook` is now `qa-playbook`, `modernize` is `modernise-or-overlay`, and so on). No address changes: a site's address is set on the site, and the pages link to each other by full address.
- Each page's edition line links to this changelog. The link check now also fails when the artefact register or the published-frameworks table differs between a playbook and the skill that carries the same list, and when `SHA256SUMS` does not match the release files.
- 277 tests: 243 for the skill library and 34 for the repository's checkers and the reference implementation. The reference implementation has 21 control tests of its own.

## 1.9.0 - 2026-12-22

- A ninth playbook: **Discovery**. Sixteen lessons on the weeks before a capability has a brief - the mandate, five seats and the empty chair, the intake screen, twenty-eight questions with ten key ones, five grades of evidence, asking well, watching the work, the data and systems probe, whether the work is agent-shaped, assumptions and the stop line, options including none, one success measure, the playback, and a signed verdict of go, fix gaps or stop. Nine figures, eight artefacts to copy, a self-check, and a list of the sources its ideas come from. Address: https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/
- The other eight documents point at it: the set figure in each playbook gains a Discovery box and its hand-off, the Engineering Playbook's front-door figure gains an eighth room, every footer lists it, and "the same topic in the other playbooks" names it. Engineering's "Before the brief" says when to use the long form.
- QA playbook: "A pass rate has a sample size".
- One place for "Skills for this playbook" in every playbook: straight after the quick start.
- The same five maturity levels in every playbook. Architecture and Overlay, modernise or replace gain a maturity model and a six-row self-check; Operations and Discovery gain the level table beside the self-check they had; Engineering, which defines the levels, links to each discipline's reading of them.
- Skill library 1.9.0: a new skill, `adlc-discovery`, with a checker that refuses. Details in the skill library changelog.
- Every page: a tab icon, a scope on every table header, and readable text on the open chip. Discovery: the six commands of `discovery.py` with their exit codes, where each scorecard number is kept, and a shorter search description.
- Checks: the library zip is compared with the folder file by file, and a playbook that states the number of skills must agree with the library.
- 222 tests.

## 1.8.0 - 2026-12-22

- Skill library 1.8.0: the models and indexes that are not the language model; wiring that lives in configuration; profile layers; a routing measurement that is stamped, so the check says when it has gone stale. Details in the skill library changelog.
- Developer playbook: a new section, "The models and indexes that are not the language model", and a note, "Wiring that lives in configuration is still wiring".
- `tools/check_live.py`, and a workflow to run it by hand: are the eight published playbook sites serving the pages in this repository, and does every linked section exist on them?
- 184 tests.

## 1.7.0 - 2026-12-22

- Skill library 1.7.0: which capability to automate first and whether the process is worth automating as it stands; vetting a third-party skill before installing it, with a read-only scanner; disproving a review finding before reporting it; the cold read of a document; the behaviour observed in the running system. Details in the skill library changelog.
- Engineering playbook: a new section, "Before the brief: which capability, and is the process worth automating as it stands?"
- Developer playbook: a new section, "Someone else's skill is a dependency that can read".
- QA playbook: "A finding is a claim: try to disprove it", and the cold read.
- A published release can be told from a build made before it: `skill-library/tools/identify.py`.
- 179 tests.

## 1.6.0 - 2026-12-22

- Skill library 1.6.0. Skills gained practices the playbooks taught and no skill carried: named, expiring waivers and an evidence digest at gates; time and change-size ceilings for unattended runs; in-the-loop versus on-the-loop oversight; release lanes for prompt, rule and knowledge changes; drift; retiring a capability; measures of the delivery system itself.
- Engineering, Developer and Operations playbooks: four short notes to match - the override is a waiver, run ceilings, in the loop or on the loop, and drift.
- The playbook on existing systems is now named "Overlay, modernise or replace" wherever it is mentioned, so the name shows all three paths it covers. Its web address is unchanged.
- Side menus: "Skills for this playbook" in the Engineering, Architecture and Operations playbooks, and "Cycle sheet and record" in the Developer playbook, now sit where their sections are on the page. The playbook check fails when any menu entry is out of page order.
- Skill selection measured for the first time, from the descriptions alone: 150 of 152 recorded prompts, then 152 of 152 after four descriptions were sharpened. Not yet measured in a real harness.
- 168 tests.

## 1.5.0 - 2026-12-21

Practices taken from a working agent platform, generalised.

- Skill library 1.5.0: a twenty-sixth skill, `adlc-human-loop`, and additions to five others. Details in the skill library changelog.
- Architecture playbook, five new sections: composition and the additive-change test (lesson 02); authority shapes what a person sees (lesson 03); how work arrives, and the review queue, each with a figure (lesson 04); a run that pauses (lesson 09).
- Engineering playbook: "Say which parts are real", with a figure.
- Developer playbook: "Corrections are assets: learning without touching the weights", with a figure.
- The playbooks' skills tables list the new skill and the new sections.
- Developer playbook: six more rules in "The programs that judge are code", on the ways a checker says "clean" about work it never saw.
- Corrections found on a final read before release. The change guard now reads uncommitted work and reports deleted and renamed files; damaged state files stop a run instead of crashing the script; the wiring counter no longer credits a same-named module; the routing cases no longer use one prompt on both sides of a boundary; the checkers catch five more kinds of drift. 142 tests.

## 1.4.0 - 2026-12-20

- Skill library 1.4.0: a twenty-fifth skill, `adlc-build-change`, and additions to four others. Details in the skill library changelog.
- Developer playbook: a new section, "Before the first edit: ask, reuse, then the smallest change", with a figure of the reuse ladder; a note that a call site is not a path; and the approval surface as part of the control.
- The Developer playbook's skills table lists the new skill.

## 1.3.0 - 2026-12-20

The proof layer: what shows that the skills, their programs and the checks themselves work.

- Tests for the ten helper scripts, the library checker and the two repository checkers: 90 in all, standard library only, run on every pull request.
- Fixes to nine helper scripts, each with a test that failed before the fix. Details in the skill library changelog.
- `tools/check_links.py`: the playbooks, the skills and the packaged downloads are checked against each other, and the grid script's names against the audit sheet.
- `tools/check_playbooks.py` also fails a link whose text names the wrong lesson or section.
- Every skill points at the repository profile; every reference ends with its playbook link; routing cases cover the router and both sides of every boundary.
- Developer playbook: a new section, "The programs that judge are code: test them like controls", with a figure.
- The automated check also confirms that the checks leave the tree as they found it.

## 1.2.1 - 2026-12-20

- Every playbook gains a "Skills for this playbook" section: a figure, a table of the skills that carry that playbook out, the section to read first, and a link to this repository. The audit sheet gains the same as a short panel.
- Every playbook footer links to this repository.
- The skills link to the newer playbook sections.
- README reworked around a ten-minute start; release notes added in `docs/release-notes.md`.
- Packaged skills committed in `skill-library/dist/`: one `.skill` file per skill and one ZIP of the library. The playbooks link to them, with a download link under every skill name and a link to download everything.

## 1.2.0 - 2026-12-20

First public release.

- Eight playbooks: Engineering, Architecture, Developer, QA, Operations, Measurement, Overlay, modernise or replace, and the readiness audit sheet.
- Skill library 1.2.0: twenty-four skills, their index, routing cases and two tools.
- Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing.
- `tools/check_playbooks.py` and an automated check on every pull request.
- MIT licence.
