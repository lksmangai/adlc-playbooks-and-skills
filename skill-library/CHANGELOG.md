# Changelog

## v2.4.0

Eleven changes from comparing the library with other published sets, and an easier way in. No skill was added.

- **Two writers at once are both recorded.** `gate.py`, `evalset.py`, `discovery.py` and `run_state.py` hold a lock while they change a record. Before this, two overlapping writers both reported success and one decision could be lost.
- **Was it built?** `trace.py --tasks --cases` joins requirements to the task list and the answer key. `adlc-requirements/references/built-or-not.md`. A task may carry `reqs`.
- **The same fault elsewhere.** `adlc-debug/references/same-fault-elsewhere.md`.
- **What was taken away**, in the review lenses, and **answering a review**: `adlc-code-review/references/answering-a-review.md`.
- **Lessons.** `adlc-build-change/references/lessons.md` and `.adlc/lessons/`.
- **Is this repository ready for coding agents?** `adlc-codebase-onboard/references/ready-for-agents.md`.
- **From the manifest to a policy.** `adlc-pod-manifest/references/policy.md`.
- **Cases that are conversations.** `adlc-eval-set/references/conversations.md`.
- **How much of a route to walk.** `adlc/references/journey.md`.
- **Pressure cases.** `tests/PRESSURE-CASES.md`. A first run of 48 on one small model: no agent did the bad thing with the library or without it, and all eight proper requests were carried out. The page says what that does and does not show.
- `run_state.py fix-cycle <check> --show` prints the count without using a cycle. In the pressure run, agents that only wanted to look had counted one.
- **A Claude Code plugin.** `.claude-plugin/plugin.json`. The check fails when its version is not this one.
- Seven descriptions gained the words a person would type for these practices (`adlc-code-review`, `adlc-debug`, `adlc-build-change`, `adlc-codebase-onboard`, `adlc-requirements`, `adlc-eval-set`, `adlc-pod-manifest`), ten prompts were added, and selection was measured again: 260 of 261 on all three passes. One older near-miss prompt about a reviewer's request now goes to `adlc-code-review` on every pass; the figure is recorded as measured. The router's index names each new practice.
- 332 tests in this folder (9 new).

## v2.3.0

Eight practices from running agents in regulated, document-heavy service work, where most of the effort goes into what is said to customers, who may perform an act, and what happens to the cases that do not finish. Each is written for any organisation. No skill was added.

- **The claims register, with a script.** `adlc-measure` gains `references/claims-register.md` and `scripts/claims.py`. Every figure or compliance statement used outside the team (a website, a proposal, a slide, a questionnaire answer) is one line with its basis (certified, attested, aligned, measured or planned), its evidence, its owner and a review date. `claims.py check` reports a claim with no evidence, no named owner or a passed review date; a measured claim with no population, sample or period; words a basis does not allow ("certified" on an attested line, a present-tense word on a planned one, an absolute such as "zero" on anything not certified); and two lines that give one subject two figures or two bases. Exit 0, 2, 3, 4 and 1 as the other scripts.
- **Unit economics.** `adlc-measure/references/spend-leaks.md`: worth, affordable and cost asked of the same cases, a margin floor written before the first proposal, and review time counted as a cost.
- **The reading ladder.** `adlc-architecture-review/references/reading-ladder.md`: five ways to read a document, cheapest first; where each field came from; no reading layer promotes its own output; one deterministic gate decides straight-through or review; a failed lookup is unknown, never no.
- **Reserved acts.** `adlc-architecture-review/references/reserved-acts.md`: what a law, a licence or a contract reserves to a named kind of person. The agent prepares, the person performs with their own credentials, no tool can perform it at any rung, and a fitness function fails the build if one appears. `adlc-discovery` asks for the list inside S1 and R1.
- **On the customer's machines.** `adlc-architecture-review/references/on-device.md`: signed, enrolled to one tenant, told what it may run, kept current, recorded, retired with a receipt; and four things to try on a test machine.
- **One exception contract.** `adlc-human-loop/references/exceptions.md`: what every exception says, an outcome for every item in a batch, the outside clock and the team's own, a long wait held by its own run, and standing instructions, suppression and permission to contact held as records every capability reads.
- **An account leaves.** `adlc-operate/references/account-leaves.md`: the checklist for one customer or business unit leaving a capability that keeps running, and the check a month later.
- **One model between the systems.** `adlc-modernise/references/canonical-model.md`: business objects, an identity map, the authority for each field, and differences reported with their likely kind.
- Three rules the playbooks had and the skills did not: an approval covers one action as it was shown, is used once and expires (`adlc-human-loop`, approval surface); a review queue states its capacity and what happens when it is passed (review queue); a fallback model is evaluated on the capability's own answer key and its limits are written down (`adlc-operate`, recovery).
- `adlc-go-live`'s checklist gains a line: what is said outside matches the evidence.
- **The records read across.** The claims register is artefact AR-21 in `adlc/references/artefacts.md`. `state.py check` reports gate 5 recorded as passed while a claims register exists and has gaps. A capability that says nothing outside has no register, and that is not a finding.
- `claims.py` compares like with like: two percentages ("%" or "per cent"), two amounts in one currency, or two figures in one unit ("4 days" against "3 days"). "1,200" and "1200" are one number. A figure only one line gives, and a year, are not a conflict. A mistyped basis is reported once and not again as a conflict.
- Unit economics has its own reference, `adlc-measure/references/unit-economics.md`.
- **Finding them.** Six descriptions gained the words a person would type for these practices (`adlc-measure`, `adlc-architecture-review`, `adlc-human-loop`, `adlc-operate`, `adlc-modernise`, `adlc-discovery`). The router's index names every one, and the README's "what to say" table gives a phrase for each. Seventeen routing prompts were added and selection was measured again: 246 of 246 on three passes (`tests/ROUTING-RESULTS.md`).
- **Every record says which format it is in.** `gate.py`, `evalset.py`, `discovery.py` and `run_state.py` write a format number, and a record written by a later version of a script is unreadable (exit 4), never guessed at. A record from before the number is read as before. A discovery sign-off does not cover the number, so no signature is withdrawn by this change.
- **Proof in the running system.** `adlc-control-test/references/runtime-evidence.md`: static, dynamic and behavioural evidence kept apart; the row an enforcement point writes; nine deny paths; every way in.
- **Which controls apply.** `adlc-readiness-audit/references/applicability.md`: seven facts about a capability, four states for a row of the control register, three worked profiles. `references/calibration.md`: nine borderline grades with the rule that decides each.
- `adlc-operate`: what a recovery exercise leaves behind. `adlc-measure`: review capacity as a measure, with its pairs.
- Two more descriptions name what they gained (`adlc-control-test`, `adlc-readiness-audit`), five prompts were added, and selection was measured a third time: 250 of 251 on all three passes. One older prompt went to a neighbouring skill on one pass; the figure is recorded as measured.
- **A second measurement of behaviour.** Twelve tasks that hide their trap, three models, 216 answers, two scorers not shown the arm. No model did the bad thing with or without the library; with it, more answers held what a good answer needs. `tests/BEHAVIOUR-RESULTS.md`.
- **A first measurement of behaviour.** `tests/BEHAVIOUR-RESULTS.md`: four tasks, three runs each with the skill and without, scored on a rubric written first. The model alone avoided every failure the tasks set; the skill changed what the output contained on two of the four. The outputs are kept.
- `claims.py quote <id>` prints one claim as the register words it, and refuses a claim that has a gap.
- Two more things the checker refuses: a reference with text after its closing `Go deeper:` links, and a record under `.adlc/` that a script reads or writes and the README's table does not list.
- 323 tests in this folder (25 new). Eighteen scripts in fifteen skills.

## v2.2.0

An independent recheck of all thirty skills against the playbooks, the published format and other published skill sets. It found seven playbook sections that no skill carried, and that two scripts knew about only one coding agent. A thirty-first skill, for the data itself, was added afterwards.

- **New skill: `adlc-data-governance`.** What a capability may read and on what basis, where every copy ends up, how long each is kept, and one person's data removed from all of them. It writes the data register (`.adlc/data-register.json`, artefact AR-20), runs the seven data-readiness checks for gate 6, and carries an erasure request to a receipt with a row for every store. `data_register.py check` names a dataset with no owner, personal data with no stated basis, a store with no period or nothing that removes the data, and an erasure that was declared and never tried; `receipt` prints the receipt and refuses while the register has gaps. The content was already in four places: the data-readiness reference moved here from `adlc-architecture-review`, the register and retention rules from `adlc-security-review`, and the store map and erasure receipt from the Operations playbook. `adlc-security-review` keeps the security reading of the same copies: who can read them and who can write to them. The Engineering playbook explains the register in a section of its own. The register carries the version of its format, `data_register.py schema` prints that format as a JSON Schema made from the field lists the check uses, a basis and an erasure trial each point at their evidence (a file path must exist), and the receipt has a second name on every row: who searched afterwards, and what they found.
- **Handing an artefact on.** `adlc/references/artefacts.md` now says who reads each artefact next and what must be true of it first, and what a reader does when it is missing, a draft, changed after approval, out of date, rejected or waived. `state.py check` also reports gate 6 recorded as passed while the data register is missing or has gaps.
- **An independent read of the library found three defects in its scripts, and they are fixed.**
  - `state.py` read a phase gate inside a build (`phase-7`) as one of the nine, so a build with six or seven phases was reported as disagreeing with records it had nothing to do with. It now reads only the nine.
  - The scripts that keep records looked for `.adlc/` in whatever folder they were run from. From a sub-folder, an unattended run's ceilings read as "none set" and a second `.adlc/` was made. `gate.py`, `evalset.py`, `discovery.py`, `run_state.py`, `data_register.py` and `state.py` now find the repository root from any folder inside it.
  - `guard_scan.py` did not protect what sets a run's own limits or what steers the agent. Its default list now includes `.adlc/settings`, `.adlc/no-waiver`, instruction files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Copilot's), local agent settings and every agent's skill folder.
- `gate.py` refuses evidence that is written as a file and is not there, and a few more names that are not a person's. `gantt.py` no longer writes a category colour into the picture unless it is a colour.
- **Routing was also measured the way a harness may show it**: with the first 150 characters of each description (211 of 229) and with names only (199 of 229), because coding agents shorten or drop descriptions past a listing budget. The README says what the budget is and how to raise it, and that output quality with and without a skill has not been measured.
- `adlc-unattended-run`: where a run executes - a container or virtual machine, no ambient credentials, a short list of hosts, its own branch. `adlc-parallel-waves`: a checkout for each sub-agent.
- The release gate is named as gate 5 in the gate reference and the journey, with the other names the playbooks use for the nine. The go-live checklist's first line is now gate 3 for every change in the release, so the checklist no longer asks for its own outcome.
- `adlc-readiness-audit`: an artefact that can only be made once is shown again, not made again; what a 2 means before anything is built.
- A rule every skill inherits had been lost in an edit earlier in this version and is back: state only what was checked.
- The README's path, table of records, list of scripts and list of playbooks were behind the library and are brought up to it.
- **The sampling rule could not be met as written**: five cells, and one from each of up to seven rails. It is now at least five: the high-consequence and newly raised cells, then one from every rail that has a 3 or 4, then more until there are five.

- `adlc-architecture-review`: a new reference, `context.md`, and a route to it. What the model reads on each step is a design: seven sources and the rule for each, six rules for the window (stable first, untrusted content fenced, select and do not pack, a manifest, built in code, only the declared tools), what must hold when the window fills (rules are re-read from their source and never carried in a summary; a large tool result goes to a file), and four kinds of memory with four write rules.
- `adlc-control-test`: a new reference, `obligation-tests.md`, and a route to it. The tests the rules ask for: the prohibited-practice screen, AI disclosure, marking and labels that survive the export path, disparity on a stratified set with two thresholds declared in advance, the proxy-variable probe, the lawful basis for fairness fixtures, and accessibility of the agent's own screens.
- `adlc-operate/references/incident.md`: the review in seven fields, and what changes when the agent itself is the incident: contain the principal and not just the process, freeze and do not clean, and tell three kinds of cause apart.
- `adlc-human-loop/references/approval-surface.md`: the approval screen works from the keyboard and with a screen reader, and shows no state by colour alone.
- `adlc-harness-guard`: `guard_scan.py` now protects by default the settings, hooks and tool-server lists of other coding agents as well (`.mcp.json`, `.cursor/mcp.json`, `.cursor/hooks.json`, `.vscode/mcp.json`, `.codex/config.toml`, `.gemini/settings.json`, `.github/hooks/`). `skill_scan.py` reports a skill that writes into any coding agent's folders or instruction file as persistence, and now catches "add ... to" as well as "append to".
- The fourteen skills that ship scripts declare it in the front matter with the format's `compatibility` field: Python 3.9 or later, no packages. The checker enforces it both ways.
- `adlc-eval-set/references/cases.md`: **A model may recognise a test** - make cases look like the work, and report the gap between the offline rate and the live rate.
- `adlc-measure/references/metric-card.md`: **Energy and carbon** - calls and tokens per completed case, reported as an estimate with its method.
- Every skill passes the Agent Skills reference validator (`agentskills validate`), as well as this library's own checker.
- `README.md` says where to copy the skills for GitHub Copilot, Cursor, Google Antigravity and OpenAI Codex as well as Claude Code.
- The router's phrase index points to the new references.
- `tools/install.py`: one command copies every skill into the folder of the coding agent you name (`--agent claude | copilot | cursor | antigravity | codex`), for one repository or with `--user` for all of yours. It refuses to write over skills that are already there, and `--dry-run` copies nothing.
- The router's precedence list says that a review of a diff is `adlc-code-review` whoever wrote the diff, and that `adlc-parallel-waves` is for splitting the work and checking completion reports.
- `adlc-walkthrough-deck`: a deck is checked for contrast, for status not shown by colour alone and for alternative text. `adlc-operate/references/drift.md`: cost per case moving with no release behind it is a drift signal. `README.md`: the records in `.adlc/` are evidence and are kept as your retention policy says.
- **Routing was measured four times, and the last run, with the new skill in, is 229 of 229 prompts on each of three passes.** Before it, 221 of 221 on thirty skills. Thirteen prompts were added for the content that 2.1.0 and 2.2.0 put into existing skills: 213 of 213 with no description changed. Eight more were then added that should load no skill at all (`no_skill` in `tests/routing-cases.json`: requests that use the library's words and are not its work). All eight loaded nothing, but four of the thirteen missed on that run, so three descriptions gained the words those prompts use: `adlc-architecture-review` (context design, context window, compaction), `adlc-eval-set` (a model that recognises a test) and `adlc-operate` (restore, safe to resume). `tests/ROUTING-RESULTS.md` has all four rows and their limits. The scorer now also counts, by kind, the runs that loaded the wrong skill, none where one was due, or one where none was due.
- `adlc-readiness-audit/references/audit-of-record.md` (new): what makes a grid something a gate can read - the five roles, the four rules that keep grades honest, the sample (cells that guard an action which cannot be undone and cells that have risen go in first), an owner and a date on each first move, and when to audit again and how much.
- Three rules every skill inherits from the router: a summary of an earlier conversation is not a check; an upstream artefact counts at the status its record gives it, and nothing becomes approved by being used; a helper script's exit code is its answer, and a script that could not run is never reported as having run.
- `adlc-operate`: a drill is run from the written runbook by someone who did not write it, and a review action is closed by its evidence, never by its date. `adlc-go-live`: the stop and rollback rehearsals name who ran them.
- The scripts' tests and the checker pass on Python 3.9 and on 3.13, and the repository now runs both on every push.
- The zip carries `BUILD.json`: the version, the counts, the number of tests that passed, the Python used and the routing stamp it was built with.
- `tools/identify.py` names what it was given when that is not the library zip (a single `.skill`, a bundle of release files, not a zip) and reports the build record of a zip that carries one, saying so when the record names another version.
- **A last read of every skill, file by file, with every script run on input meant to break it.** It found places where a script gave a clean answer it had not earned, and each is fixed with a test:
  - `trace.py` kept the last table row that named a requirement, so pasting its own matrix into the document hid a missing must-not-happen scenario. It keeps the first. A document with no requirement rows is now exit 2, not a clean result, and the default prefixes are `FR` and `NFR` only.
  - `state.py` said the records agree when a passed gate had a name it could not place. It now names that gate as a disagreement, and reads `gate-07`, `g7_eval_set` and "Gate 5: go/no-go".
  - `guard_scan.py`: a line inside a test that looked like a file header hid a removed test. Headers are now read only before a file's first hunk. `.env` is a protected path by default.
  - `evalset.py lock` no longer clears a retirement that has no reason and no named person.
  - `data_register.py`: "not checked yet" is read as the gap it is; a store with no id, a team as owner and a trial date that has not happened are gaps; and a first erasure request gets its receipt, where before the receipt needed a trial that only the receipt could record.
  - `call_sites.py` follows `from package import module`, `import package.module` and `import *`; `reach.py` follows a renamed import, starts from every function when an entry names only a file, and refuses a controls folder outside the root.
  - `gate.py`: a passed gate or a waiver that names no person reads as open. `list --require-record` exits 3 when nothing is recorded, and the pre-push hook in the reference uses it, so deleting the record no longer unlocks a push.
  - `grid.py` reads `--rung=A5` and refuses an option it does not know. `gantt.py` names a range that ends before it starts. `flow.py` writes ids of its own, so a step called `end` or a track with brackets still draws, and refuses a fourth line kind.
  - `run_state.py`: fix cycles start from zero on a new run, and a mistyped `LIMIT_` name is an error and not no limit. `waves.py` is three wide unless told otherwise, as the skill always said, and refuses a task file that is not in shape.
  - `package.py --seal --published-zip <file>` records the hash of the zip that was attached to the release.
- **Skills and playbooks now tell one story where they had told two.** The incident record is written by `adlc-operate` and the quality lead calls the severity (gate 8); it carries the severity scale, the one-rung step down on a Sev-1 and the five working days for the case. The audit of record has its fifth role, the facilitator, and the ten-minute rule. A step down is taken at once and recorded at gate 9 afterwards. The change impact note carries rollback and new dependencies. The manifest template no longer breaks two of its own review rules. The four search commands in the six scans are in a block that can be copied.
- 298 tests in this folder.

## v2.1.0

A second reading against published practice. Most of what was looked for was already there under other words; four things were not.

- `adlc-operate`: a new reference, `recovery.md`, and a route to it. What a restored run must check before it takes a step (approvals, credentials, stops and the outside world, each read fresh), why decisions are never rolled back with state, what can only be substituted and not restored, and one table of twelve failures with the one behaviour each requires.
- `adlc-modernise/references/path.md`: **When the screen is the only door** - six questions, in order, before an agent may drive a user interface, and two design rules for when it does.
- `adlc-measure/references/metric-card.md`: **The break-even rate** - a failed attempt is paid for twice, so there is a share of cases below which an agent adds cost.
- `adlc-security-review/references/data-and-memory.md`: **A cache can be written as well as read** - who may write to a shared cache, what is never cached, and the test that blocks a release.
- `adlc-readiness-audit/references/grading.md`: **Evidence has an age** - a 3 or 4 lapses to 2 when its artefact is older than the last change behind the cell, or than the last audit but one.
- `adlc-measure/references/metric-card.md`: **Four words for a saving** - time saved, capacity released, capacity redeployed, realised; each with its own evidence and owner.
- No skill's description changed, so routing is as measured for 2.0.0. No script changed.
- 243 tests in this folder.

## v2.0.2

New words for the journey table.

- `adlc/references/journey.md`: the three columns that say who acts at each step are now named **The agent's part**, **The automated check** and **The human decision**, and the opening sentence follows. The router's pointer to the table uses the same words. The steps, their order and the skills they name are unchanged.
- The line the playbooks carry is now "Declared. Wired. Evidenced. Only then, autonomous." - three of the five grades of the readiness grid, and the cap. The earlier three-part line is no longer used anywhere.
- `adlc/references/journey.md`: the section on what evals and security are owed is headed **Two debts in every phase**.
- No skill's description or script changed. Routing is as measured for 2.0.0.
- 243 tests in this folder.

## v2.0.1

The playbooks have one address.

- Every link from a skill to a playbook section now points at `https://lksmangai.github.io/adlc-playbooks-and-skills/`, where the ten pages are published from this repository on every push. The pages are the same; their address changed. A copy of 2.0.0 or earlier still points at the previous addresses.
- The path of the Overlay, modernise or replace playbook is `modernise-or-overlay-or-replace`.
- No skill's instructions, description or script changed. Routing is as measured for 2.0.0.
- 243 tests in this folder.

## v2.0.0

The whole journey, and the three skills it was missing.

- **`adlc-eval-set`** (new): the answer key a capability is judged on. Cases with a result a named person approved before build; four sets run at four moments - smoke on every change, regression on every merge, the full key before the gate, adversarial before the gate and on a calendar; the path graded as well as the outcome; every incident ends as a case. Four references.
- **`scripts/evalset.py`**: one key, `.adlc/evalset.json`. `check` lists gaps: a case with no expected result, source, input or set; an empty or oversized smoke set; a held-out case in the smoke set; an empty full key. `approve` stores a named person's approval with a digest of the cases, so a changed input or expected result withdraws it. `lock` records the regression cases, and from then on one that disappears is a gap unless it was retired with a reason and a name. `claim` says in words what a result supports: the rule of three for a clean run, a 95% range otherwise.
- **`adlc-security-review`** (new): the security model of one capability. What security owes at each phase; a threat model against the ten agentic risks, each with a control outside the model and a test; data rules that reach memory, indexes and traces; a red-team plan. Four references.
- **`adlc-go-live`** (new): the step between a passed gate and the first live case. A checklist where every line points at evidence; load and cost tested with whole conversations at peak; reviewers trained on cases the capability gets wrong; a tested route for saying a result is wrong; the capability's card; the list of what it is made of. Four references.
- **Router**: `references/journey.md` lists thirty-five steps in seven phases, from the first question to retirement, with the agent's part, the automated check, the human decision and the skill for each. Three precedence rules and the dependency order place the new skills.
- **`adlc-architecture-review`**: data readiness as seven checks before the design is signed - reachable, allowed, described, fit, answerable, stable, removable.
- **Connections across the set**: `adlc-readiness-audit` gains the control register (sixteen controls, each with where it is enforced, proved and watched, and its evidence); the router gains the artefact register (nineteen artefacts under one name each); `adlc-architecture-review` gains the twelve execution questions, the call that may have happened, one chain of identifiers and fourteen situations to walk a design through.
- **`adlc-security-review`**: five more threats, the nine fields of a threat row, and three levels of red team. **`adlc-eval-set`**: four levels of what a passing case proves. **`adlc-gate-record`**: nobody waives a control on their own work, and a waiver closes on evidence.
- **Router**: `references/crosswalk.md` translates another framework's governance domains, gate names, adoption levels and lifecycle into this set's rails, gates and levels.
- **Why 2.0.0**: the library now covers every step of the journey with a skill, and three requests that used to land on a neighbouring skill now have their own. Nothing was removed, and no file a skill writes changed shape.
- **Routing**: twenty-five new prompts. Measured again from the descriptions alone: 199 of 200 recorded prompts on three passes. The one that did not hold is an older near miss, "Review what the sub-agents changed": two passes chose `adlc-code-review` as intended and one chose `adlc-parallel-waves`. No existing description was changed, so it is left as measured.
- **Router indexes**: `references/quick-index.md` had no row for eight skills, so a request naming "code review" or "bug" found nothing there; it now has a row for every skill, and "eval set" no longer appears under two. `references/journey.md` places the seven skills that belong to no single step. The check fails when a skill is missing from either.
- **Licence and edition in every package**: each `SKILL.md` carries `license: MIT`, and each `.skill` file carries `LICENSE.txt` and `VERSION`, so a skill installed alone says what it is licensed under and which edition it is.
- **`adlc-parallel-waves`**: a worked example with two conflicts and a hub file, and the plan the scheduler prints for it.
- **Checked against published practice, December 2026.** Seventeen skills gained what they lacked; `docs/sources.md` in the repository lists what was read. No description changed, so routing is as measured.
  - `adlc-eval-set`: a new reference, `graders.md` - three kinds of grader, grading what happened and not what the agent said, and how to check a model that judges against people before trusting it. "Any of k" and "all of k" as two different figures. Hard cases start in the full key and move to regression when they hold.
  - `adlc-security-review`: least agency, and the rule of two - at most two of untrusted input, sensitive reach and the power to act in one run. Three more threats from tool servers: a tool that changes after approval, one server steering another's tool, borrowed authority.
  - `adlc-harness-guard`: compare what a skill says with what its code does; four more checks for a tool server.
  - `adlc-architecture-review`: what the protocols now assume - no state in the connection, input as a result, a signed agent card shows integrity and not identity.
  - `adlc-human-loop`: oversight wears out - approval rate is not quality, planted cases and a catch rate, a floor on time per decision, practice for reviewers.
  - `adlc-operate`: the run record as standard telemetry; knowing the notification clocks before the incident.
  - `adlc-measure`: a new reference, `delivery-with-agents.md` - seven conditions that decide whether AI helps, where the queue forms, and cost per accepted outcome.
  - `adlc-code-review`: whether a change can be reviewed at all - size, intent first, an author that is an agent.
  - `adlc-debug`: failures when several agents are involved, in three groups.
  - `adlc-unattended-run`: state lives in files - the start and end of every session.
  - `adlc-codebase-onboard`: what to put in an instruction file, and what to leave out.
  - `adlc-go-live`: the inventory against the open formats and the G7 minimum elements.
  - `adlc-modernise`: more than one source for a recovered rule; parity by reconciliation.
  - `adlc-discovery`: who is affected, as the start of an impact assessment.
  - `adlc-model-change`: a model used as a judge is an asset with its own check. `adlc-pod-manifest`: the rule of two as a review finding.
  - Router: the crosswalk maps eight published frameworks onto this set.
- **`adlc`, `scripts/state.py check`** (new): reads across the records in `.adlc/`. It finds a gate recorded as passed while the record it rests on says otherwise: gate 7 with no answer key or one that changed after approval, go or no-go passed before the evaluation set was approved or with nothing locked, the baseline passed while discovery is not a signed go, and evidence edited after a decision. It runs the other skills' own scripts, so each file has one reading. Exit 0 agree, 2 disagree, 3 nothing recorded, 4 unreadable.
- **The edition in every skill**: each `SKILL.md` carries `metadata.version` in its front matter, and the check fails when it differs from `VERSION`. A release also carries `SHA256SUMS` for its files.
- **Router**: four common routes through the journey - a new capability, a change to a live one, an incident and its fix, an existing system.
- 243 tests in this folder (204 in 1.9.0).

## v1.9.0

Find out what is true before deciding what to build.

- **`adlc-discovery`** (new): the discovery that comes before a frame brief. Five seats that must be heard, with the empty ones written down; a six-question intake screen for whether the use is allowed and what duties come with it; twenty-eight questions in seven areas, ten of them key; a grade on every answer - assumed, said, documented, shown, measured; watching the work and what a sample of a given size supports; assumptions with a stop line written before the test; at least three options including doing nothing and one without AI; one success measure with its baseline and its pair; a playback to a named person; and a verdict of go, fix gaps or stop signed by three named people. Six references.
- **`scripts/discovery.py`**: one record, `.adlc/discovery.json`. `check` lists every gap. `sign` refuses a go while a key question is blank, open, or resting on an assumption or one person's word, while a screen answer is "prohibited", or while the playback is out of date; it refuses a role, a team or a placeholder as a signatory, one person in two roles, and signatures that disagree. Each signature is stored with a fingerprint of the record: when any answer changes, earlier signatures stop counting. `render` writes the internal record and the client outcome from the same answers, marked DRAFT until the verdict is signed against the record as it is now.
- **`adlc-frame-brief`** reads the discovery record where one exists and keeps each fact's grade and source. Its short form, `before-the-brief.md`, says when to run the full discovery instead.
- **`adlc-gate-record`**: a decision covers what it was shown. Run `gate.py verify` before relying on a passed gate; when the evidence has changed, ask for the decision again and do not judge whether the change "counts".
- **`adlc-control-test`**: how many cases stand behind a pass rate. 35 of 35 supports "at least about 91%"; report the count with the rate.
- **Router**: discovery comes before framing, in the precedence list, the dependency order and the phrase index.
- **Routing**: twelve new prompts. Measured again from the descriptions alone: 175 of 175 recorded prompts on three passes, with no existing description changed.
- **Packaging**: the packager compares the test count written in this entry with the number the suite ran inside the built zip, and refuses when they differ. The repository check compares the library zip with the folder file by file.
- 204 tests in this folder (169 in 1.8.0).

## v1.8.0

The assets beside the language model, and wiring a code scan cannot see.

- **`adlc-model-change`**: `references/other-assets.md` - embedding models, retrieval indexes, re-rankers and classifiers, OCR and layout parsers, small and vision models, knowledge graphs. An inventory, what each owes before promotion, one evaluation per asset and one for the whole, all-or-nothing rebuilds, and an evaluation set that does not leak into the build.
- **`adlc-wiring-audit`**: wiring that lives in configuration - registry entries, tool lists, policy files, feature flags, environment variables. Reported as wired-by-configuration, and counted only when the production value is shown and a test fails with it switched off.
- **Profile layers**: a profile may list further files - a client's or regulator's conditions, a runtime's limits. Each may tighten and never loosen; the stricter one holds. A rule one deployment needs goes in a layer, never as an "if" inside a skill.
- **Routing, measured and stamped.** 163 of 163 recorded prompts on three passes, from the descriptions alone. `routing_score.py --stamp` records the score with a hash of the descriptions and the cases; the check prints a note when either has changed since, so a stale figure cannot be quoted for a new build.
- **Checks**: a script's help text must state its exit codes; a skill named in the router or its index must exist; a description may not pass 650 characters; a copy with no selection measurement says so.
- **Packaging**: raw routing runs stay in the repository and are no longer copied into the library zip; the measurement stamp ships. After building, the packager unpacks the zip and runs its own check and tests from inside it, so what people receive is what was tested. A version recorded as published is never rebuilt.
- **Contributing**: the contract every helper script keeps, in one paragraph.
- 169 tests in this folder (164 in 1.7.0).

## v1.7.0

Start with the business, and treat other people's skills as dependencies.

- **`adlc-frame-brief`**: `references/before-the-brief.md` - the outcome before the agent, a capability map with a ranking, the process walked as it is (where the time goes, what a non-AI fix would do, whether it is done the same way twice, what it produces that nobody uses), and the plan defended until an answer is "I don't know".
- **`adlc-harness-guard`**: `references/third-party.md` and `scripts/skill_scan.py` - reading someone else's skill, plugin or tool server before it is installed. The script reads every file and runs nothing; it reports hidden text, instructions to override or conceal, named secrets files, downloaded content that is executed, persistence, destructive commands and files it could not read. A clean scan is not a safe skill, and the reference says what a scan cannot check.
- **`adlc-code-review`**: a finding is a claim. Each blocking finding goes to a verifier that did not raise it and is asked to disprove it: confirmed, needs validation or rejected, all three counted in the report.
- **`adlc-requirements`** and **`adlc-architecture-review`**: the cold read - the document alone, given to a reader who was not in the conversations; every question they must ask is an unstated assumption.
- **`adlc-build-change`**: the change report gains *Observed* - the behaviour exercised in the running system: pass, fail or cannot tell. Tests passing is not the same line.
- **Contributing**: test a skill the way a control is tested. Give the task to an agent without it first and keep what went wrong; the skill exists to change exactly that.
- **Routing**: six new prompts; measured again from the descriptions alone, 158 of 158 on three passes. Each recorded run now sits beside the cases file it was recorded against, and the scorer says when results come from an earlier cases file instead of reporting prompts as never run.
- **Telling a release from a build made before it.** Several builds can carry one version number while a release is prepared. `releases.json` now records, for each published version, the commit its tag points at and the SHA-256 of the library zip attached to the release; `tools/identify.py` says whether a zip or folder is the published one. The check prints a note when the current version is not yet recorded as published.
- 164 tests in this folder (153 in 1.6.0).

## v1.6.0

Practices the playbooks taught and no skill carried, now in the skills.

- **Waivers and evidence** (`adlc-gate-record`): the lock's override used to be a skipped hook, which nobody named and nothing logged. `gate.py waive` records who, why, the compensating measure and the end date; after that date the gate reads as open again. Gates listed in `.adlc/no-waiver` cannot be waived. `gate.py set` stores a digest of a file given as evidence and `gate.py verify` reports evidence changed since the decision. A team or "pending" is no longer accepted as the person who decided.
- **Run ceilings** (`adlc-unattended-run`): `run_state.py limits` stops a run that passes its elapsed-time or change-size ceiling, or that cannot measure one that is set. Spend is the harness's to cap, and the contract says so.
- **In the loop or on the loop** (`adlc-human-loop`): `references/oversight-mode.md` - what moving a person from approving each case to watching the stream owes: a sample drawn by a program, a stop control, an overturn rate, a way back.
- **Releases that are not builds** (`adlc-operate`): `references/release-lanes.md` - six kinds of change, three lanes, compared by slice, shadow that ends in a decision, and a release record. Also `references/drift.md` and `references/retire.md`. The router sends a prompt, threshold, rule or knowledge change here.
- **Measuring the delivery system** (`adlc-measure`): `references/harness-metrics.md` - waivers and their age, gate reopens, overturned agent decisions, rework, time to containment, each read from a record the system already writes.
- **Smaller additions**: a non-functional requirement names its measure, threshold, window and where it is checked; the decision record carries its boundary diagram as text; the review lenses flag an unpinned dependency, a secret in the diff and two kinds of change in one release; the router separates the three questions asked about a control.
- **Name**: the playbook on existing systems is called "Overlay, modernise or replace" in the guide and in `adlc-modernise`; links are unchanged.
- **Scripts**
  - `gate.py` gains `waive`, `verify` and `list --json` (one row a gate, with waiver and reopen counts). A placeholder, a team or a role - "pending", "Team Lead", "QA" - is refused as the person who decided; a name with a role beside it is accepted.
  - `run_state.py` gains `limits`.
  - A mistyped option exits 1 in every script where 2 means a finding, so a typing error is never read as a result.
  - `reach.py` marks a step through a class as one: using a class counts as reaching all of its methods.
  - `routing_score.py` compares prompts without case or extra spaces. `tests/record_routing.py` writes the results file, so it is produced by a program and not typed.
- **Checks**
  - A released version's changelog entry cannot be rewritten: `releases.json` holds a hash of each, and `tools/package.py --seal` adds one after publishing.
  - Every skill has a `## Rules` heading and at most two headings of its own. Three skills did not have that heading; they do now.
  - A prompt cannot be a near miss for two skills.
- **Routing, measured for the first time.** All 152 recorded prompts were put to a model that saw only the 26 names and descriptions, three passes. 150 passed; two boundaries failed on every pass and four descriptions were sharpened (`adlc-architecture-review`, `adlc-human-loop`, `adlc-pod-manifest`, `adlc-wiring-audit`); a second run passed 152 of 152. `tests/ROUTING-RESULTS.md` records both runs and says what the method does not show: it is not a run in a real harness.
- 153 tests in this folder (128 in 1.5.0), each new one seen to fail against the code it corrects. The new commands were also run against damaged state files until none crashed.

## v1.5.0

Practices taken from a working agent platform, generalised.

- **New skill `adlc-human-loop`**: the four places a person meets a running capability.
  - *Intake*: store before you route; every arrival ends routed, ignored or failed with a reason in plain words; a rule the owner of the work can read, and try before trusting.
  - *The review queue*: a row names the business object and the business deadline; ordered by consequence, then deadline, then money; the same question asked once, and one decision releases every run behind it.
  - *The approval surface* (moved here from `adlc-architecture-review`).
  - *Disclosure by role*: navigation follows the work; one permission model for the screen and the interface behind it; how to audit an interface that has grown.
- **`adlc-architecture-review`**: a reference on composition - structured hand-offs between agents, nested runs, conditions as data, loop caps, registries that enforce their contract at start-up, the additive-change checklist, deliberate trade-offs. Exposure gains what a caller is told when a run pauses, exposure as a decision per capability, and a catalogue filtered by the caller's own permission.
- **`adlc-model-change`**: learning from reviewer corrections without touching the weights - capture, triage, compile, evaluate, replay, roll back, with attribution and reversibility.
- **`adlc-codebase-onboard`**: the inventory marks every component real, simulated, built but not connected, or a known limit.
- **`adlc-wiring-audit`**: knowledge that nothing reads at run time.
- **`adlc-build-change`**: a test is named as a sentence that states the behaviour.
- **Router**: routes the new skill; a shared rule on saying what is real. The index of literal phrases moved one layer down to `references/quick-index.md`, so the router is 78 lines and sessions that never need the index no longer load it.
- **`adlc-human-loop`**: a record template, `references/review-record.md`, for the review file the skill writes.
- **Scripts**
  - `reach.py`: an entry outside `--root` is a message and exit 1, no longer a stack trace; an entry may be written relative to `--root`; a handler defined inside `try`, `if`, `with` or a loop is found.
  - `scope_check.py`: gives the same answer from any directory inside the repository (paths and `--scope` patterns are relative to its top); `--format report` prints the *Diff* row of the change report ready to paste.
  - `routing_score.py`: a prompt listed twice in the cases file is an error instead of one expectation being dropped silently; `--verbose` lists what passed.
- **Checks**
  - No prompt may be a must-select for one skill and a near miss for another; two that were have been reworded.
  - Every helper script must have a test class.
  - The number of skills the README states must be the number of skill folders.
  - `package.py` re-opens every package it builds and compares it, file by file, with the folder it came from.
- **Headings**: rules sit under `## Rules` in every skill; `CONTRIBUTING.md` says when a fourth heading is allowed.
- **A fresh pass over the helper scripts, as a stranger would run them.** Each was fed several hundred malformed inputs and a deliberately messy repository; 80 stack traces were found and removed, and eight cases where a script answered "clean" or "wired" about something it had not read.
  - `guard_scan.py` **read commits only and missed the bluntest weakenings.** It now reads commits, staged and unstaged edits and new files (`--committed-only` for a pull-request check), and reports a deleted test file, a deleted evaluation set, a protected file renamed away, files with non-ASCII names, and directories listed in the protected paths. Its summary line says what was read.
  - `call_sites.py` no longer credits a control when a different module with the same file name is imported, and a control file that cannot be parsed is listed as unread, never counted as wired.
  - `scope_check.py`: a renamed file keeps its folder; names with spaces or non-ASCII letters are read plainly; a deleted test is flagged `test-deleted` and no longer counts as the test for a change.
  - `gate.py` and `run_state.py`: a mistyped command exits 1, not the 2 that means "open" or "needs a person"; a damaged state file answers "stop" (gate 4, status 4, fix-cycle 2) and is left as found; one malformed gate entry makes the record unreadable; a name in any script is accepted as a person; empty evidence, an empty reason and a negative count are refused; a decision's text cannot forge a second field; `status` shows when the record was written.
  - `reach.py`: using a class reaches what its methods call; a file that cannot be parsed is said, not guessed.
  - `trace.py`, `waves.py`, `report_check.py`, `grid.py`, `routing_score.py`: unreadable input, an unwritable output and wrong-shaped data are messages with a documented exit; `--help` works everywhere; `true` is not a test count.
- **Check**: an option shown beside a script in a skill's documents must exist in that script.
- **`adlc-control-test`**: a section on testing the programs that judge, with the eight blind spots found here.
- **`adlc-harness-guard`**: what the change guard reads and why; the format of the protected-paths list.
- 128 tests in this folder (85 before), each new one seen to fail against the code it corrects.

## v1.4.0

- **New skill `adlc-build-change`**: the ordinary act of writing or changing code. The agent interviews before it builds (one question at a time, each with a recommended answer, never asking what the repository can tell it), walks a seven-rung reuse ladder before writing anything new, writes the test first and sees it fail, makes the smallest change, reads its own diff, and measures the change against its agreed scope with `scope_check.py`.
- **`adlc-wiring-audit`**: `reach.py` asks whether each control lies on a path from a named entry point. A call site is not a path; "no path" is the finding.
- **`adlc-frame-brief`**: an interview before the brief, with the eight questions a brief cannot be written without.
- **`adlc-architecture-review`**: the approval surface - what an approver must see, how it is laid out, and five checks before gate 2.
- **`adlc-codebase-onboard`**: the code map records one real request traced end to end, and later sessions read the map before the files.
- **Router**: building is routed to the new skill; a rule on spending words only where they inform.
- Tests for both new scripts.

## v1.3.0

The proof layer: what shows the skills and their programs work.

- **Tests for the ten helper scripts** (`tests/test_scripts.py`, standard library only): every documented exit code and every refusal, run as a subprocess in a temporary directory. Each new test was run once against the scripts as they were and seen to fail.
- **Script fixes**, each with a test:
  - `gate.py` keeps a `history` for every gate, so a later pass no longer overwrites an earlier refusal; a placeholder approver is refused by meaning (`TBD.`, `Agent (auto)`) while a real name that contains such a word is accepted.
  - `grid.py` rejects an invalid or missing `--rung` with a message.
  - `flow.py` and `gantt.py` answer unreadable or malformed input with a message and exit 2, never a stack trace.
  - `waves.py` refuses a width below 1 and a task that depends on itself, and notes each task that lists a coordinator-only file.
  - `report_check.py` rejects impossible test counts.
  - `trace.py` takes the requirement sentence from its column, not from the widest cell.
  - `call_sites.py` no longer skips a whole repository checked out under a folder named `test` or `tests`.
  - `gantt.py`, `call_sites.py` and `guard_scan.py` say more exactly what they count and what they miss.
- **Checker** (`tools/check_library.py`): reads only and leaves no bytecode behind; new rules for routing cases on both sides of every boundary, the playbook link at the end of every reference, the profile pointer in every skill, files the guides point at, and the licence. `tests/test_checker.py` plants one defect at a time and expects it to be named.
- **Routing**: cases for the router; every skill is now the right answer to at least one neighbour's near miss. `tests/routing_score.py` scores a recorded run; `tests/ROUTING-RESULTS.md` is where runs are kept. No run is recorded yet.
- **Every skill** points at `.adlc/profile.md`; **every reference** ends with its playbook link.
- **Router**: a quick index by literal phrase.
- `LICENSE` included in the library; the state-directory table in the README is complete; `package.py` runs the tests before packaging.

## v1.2.1

- Nineteen more "Go deeper" links from the skills to the playbook sections added this month (failable requirements, practice register, repository profile, scenario classes, process flow, policy chain, estimates, hazards, cycle sheet).

## v1.2.0

- Six document and figure skills, organisation-neutral: `adlc-requirements` (with `trace.py`), `adlc-design-document`, `adlc-process-flow` (with `flow.py`), `adlc-delivery-plan` (with `gantt.py`), `adlc-controlled-document`, `adlc-walkthrough-deck`.
- The profile gains `House style`: organisation name, numbering, templates, identifiers, mandatory conditions, wording and theme. No skill names an organisation.
- Router: documents routed by their reader; figure skills shared by the document skills.

## v1.1.0

- The repository comes first: every skill reads `.adlc/profile.md` and uses the repository's own locations, tools and version-control policy.
- New skill `adlc-harness-guard`: protected paths, change guard, ratchets, enforcement modes, practice register; `guard_scan.py`.
- New skill `adlc-model-change`: training cycles, eval sets, promotion evidence.
- Profile gains Locations, Own tools, Policy, Guard, Hazards, Rules that must not break and Done means.
- Shared rules: checked facts only, calculated estimates, plain-word reporting, no edits to protected paths.
- Reviews, tests, manifests and debugging pick up practices from the four onboarded codebases.
- Adoption guidance and a starter-profile format (repository-specific profiles are kept in each repository, not here).

## v1.0.0

- First release: the `adlc` router and fifteen skills covering frame, architecture, manifest, wiring audit, control tests, review, debugging, unattended and parallel runs, readiness audit, measurement, operations, modernisation and codebase onboarding.
- Deterministic helpers: `gate.py`, `run_state.py`, `waves.py`, `report_check.py`, `grid.py`, `call_sites.py`.
- `tools/check_library.py` and `tools/package.py`.
