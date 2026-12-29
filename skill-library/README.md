# ADLC skill library - team guide

Thirty-one skills that make an AI coding agent work the way our nine playbooks say to work. The playbooks explain the standard. The skills are the standard in a form an agent follows: what to read first, which template to fill, which command produces the number, and when to stop and ask.

You do not need to know the skill names. Ask for what you want in plain words, or start with `/adlc`.

In the full repository the playbooks are in `../playbooks/` and the wider guides in `../docs/`. A packaged copy of this library does not include them; the playbook addresses under "The playbooks behind the skills" are then the reference.

## Set-up (ten minutes, once per repository)

1. **In Claude Code, install the plugin** and skip to step 2: `/plugin marketplace add lksmangai/adlc-playbooks-and-skills`, then `/plugin install adlc-skills@adlc`. The skills then carry the plugin's name, so the router is `/adlc-skills:adlc`. For any other agent, or to commit the skills to a repository:
   **Install the whole library.** Skills hand work to each other, so install all thirty-one folders from `skills/` (not `_template`). One command does it: `python3 tools/install.py --agent claude` (or `copilot`, `cursor`, `antigravity`, `codex`), run from the repository you want them in; add `--user` to install for yourself everywhere (Claude Code, Copilot, Antigravity and Codex; for Cursor it tells you to name the folder with `--dest`), or `--dry-run` to see what it would do. It refuses to write over skills that are already there. To copy by hand instead:
   The skills are plain `SKILL.md` folders in the open Agent Skills format, so the same folders work in every agent that reads it. Only the destination differs:

   | Coding agent | For one repository (commit it) | For yourself, everywhere |
   | --- | --- | --- |
   | Claude Code | `.claude/skills/` | `~/.claude/skills/` |
   | GitHub Copilot | `.github/skills/`, `.claude/skills/` or `.agents/skills/` | `~/.copilot/skills/` or `~/.agents/skills/` |
   | Cursor | `.cursor/skills/` or `.agents/skills/` | see Cursor's documentation |
   | Google Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |
   | OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
   | Another agent | wherever it loads `SKILL.md` folders from | |

   Folder names were checked against each vendor's documentation in December 2026; they change. The scripts need a mode in which the agent may run commands. **A harness may not show every description.** Claude Code gives the listing of skills 1% of the model's context window and, past that, keeps only the names of the skills used least; other agents have budgets of their own. These 31 descriptions come to about 14,200 characters, more than that budget on a 200,000-token model. Measured the same way as the routing figure: 229 of 229 prompts with full descriptions, 211 with the first 150 characters, 199 with names only (`tests/ROUTING-RESULTS.md`). In Claude Code raise it with `skillListingBudgetFraction` (for example `0.02`) or `SLASH_COMMAND_TOOL_CHAR_BUDGET`; `/doctor` shows what the listing costs. Starting a request with `/adlc` always reaches the router. **Not measured at all:** whether an agent's work is better with a skill than without it. The scripts are tested, the structure is checked and selection is measured; output quality is not. The published guidance on skills asks for it: the same task run with the skill and without, and the two results compared. The routing figure in this library was measured with one model; `tests/` holds the prompts and a scorer to measure it in yours.
   - The Claude app: `python3 tools/package.py` builds one `.skill` file per skill into `dist/`. You can add those there if your organisation allows uploaded skills.
2. **Start a new session** so the skills are picked up.
3. **Onboard the repository.** Say: *"Set up ADLC here and map this repo."* This runs `adlc-codebase-onboard`, which reads the code and writes `.adlc/profile.md`, `.adlc/code-map.md` and `.adlc/inventory.md`. It changes nothing else.
   The profile is the important one. It tells every skill where this repository keeps things, which of its own scripts to run, its commit policy, its dangerous commands and its rules that must not break. The repository's own conventions win over the library's defaults.
4. **Read what it wrote.** It marks every fact as extracted, inferred or ambiguous, and lists the three things most worth your confirmation. Correct them. Everything later builds on this map.
5. **Commit `.adlc/`.** It is shared state: the map, decisions, gate records, audits and reviews.

Requirements: Python 3.9 or later for the helper scripts. No packages to install.

## What to say, and what happens

| You want to | Say something like | Skill | You get |
| --- | --- | --- | --- |
| Start in an existing repo | "Map this repo" | `adlc-codebase-onboard` | Profile, code map, inventory |
| Decide how agents meet a legacy system | "Should we wrap or rebuild the policy system?" / "Three systems, three customer ids: design one model between them" | `adlc-modernise` | A path declaration (O, M or R), seam register, handover pack |
| Decide whether to start | "A new client wants an agent on claims intake - run the discovery" / "Does the sign-off still stand?" | `adlc-discovery` | A graded record in `.adlc/discovery.json`, a checker that refuses, and a signed go, fix gaps or stop |
| Start a capability | "Which process should we automate first?" / "Write a frame brief for renewal triage" | `adlc-frame-brief` | A ranked capability map and the as-is bottleneck; one page for gate 1; or a change impact note |
| Write the requirements | "Write the BRD for this" | `adlc-requirements` | A requirements document whose every row can be failed, with stories, scenarios and a generated traceability matrix |
| Design it | "Draft the ADR for this" / "Design how the forms are read" / "Only a licensed person may sign this" | `adlc-architecture-review` | ADR answering the eight questions; fitness functions |
| Design where people meet it | "How does work reach it?" / "Design the review queue" / "Who sees what?" / "Write the exception contract" | `adlc-human-loop` | A review of each door, queue, approval screen and role view, with checks run by a person |
| Draw the process | "Draw the to-be flow" | `adlc-process-flow` | A checked flow: every step owned, every failure routed |
| Plan the delivery | "Build the Gantt chart" | `adlc-delivery-plan` | The plan figure and the table of what the customer sees |
| Write it up for a customer | "Write the design document" | `adlc-design-document` | The technical exhibit to an agreement |
| Declare an agent | "Write the manifest for this agent" | `adlc-pod-manifest` | The manifest in this repository's schema, and a review against the blocking list |
| Change a model | "Plan the next fine-tuning cycle" / "Can we promote this?" | `adlc-model-change` | Cycle sheet, calculated estimate, promotion evidence |
| Know what an agent may edit or install | "Can I change the workflow file?" / "Check this branch before the PR" / "Is this skill safe to install?" | `adlc-harness-guard` | Protected-path verdict, change-guard findings, a scan of a third-party skill |
| Let it run on its own | "Run this unattended" / "Why did it stop?" | `adlc-unattended-run` | Settings resolved, ceilings checked, assumptions logged, a stop record |
| Use several agents at once | "Split these tasks across agents" | `adlc-parallel-waves` | A computed wave plan and validated reports |
| Build the answer key | "Turn the acceptance criteria into cases" / "What does 40 of 40 let us claim?" | `adlc-eval-set` | A checked, approved key in `.adlc/evalset.json`, cut into four sets, and a statement of what a result supports |
| Govern the data | "Is the data ready for gate 6?" / "A customer asked us to delete their data" | `adlc-data-governance` | A data register that passes its check, the seven readiness checks with evidence, an erasure receipt with a row for every store |
| Review security | "Write the threat model against the agentic top 10" / "Plan a red-team exercise" | `adlc-security-review` | A threat model, attack cases for the adversarial set, a red-team plan |
| Prove a control | "Write a test for the approval gate" | `adlc-control-test` | A test seen red, then green, with the record |
| Review a change | "Review this PR" / "Review phase 2" | `adlc-code-review` | Findings with `file:line` and severity |
| Make a change | "Implement this" / "Add the field" / "Refactor that" | `adlc-build-change` | Questions before code, a reuse check, a test seen to fail, the smallest diff, a scope report |
| Fix a fault | "The run is stuck" / "This is broken" | `adlc-debug` | A hypothesis ledger, the smallest fix, a regression test |
| Find what is not connected | "Which controls actually run?" | `adlc-wiring-audit` | Six scans, wiring coverage, a fix order |
| Record a gate | "Record gate 2 as approved by ..." / "Can we go ahead anyway?" | `adlc-gate-record` | A decision record, machine-readable state, a named waiver with an end date |
| Know where you stand | "What level are we? Can we go to A3?" | `adlc-readiness-audit` | Rail levels, the capping rail, the ceiling |
| Defend a number, or a statement made outside | "Is this metric safe to report?" / "Can we put that figure on our website?" | `adlc-measure` | A metric card, its pair, the break events; a checked claims register |
| Get ready for the first live case | "Put together the go/no-go checklist" / "Plan a load test for month-end" | `adlc-go-live` | A checklist where every line points at evidence, a load and cost result, the capability's card and the list of what it is made of |
| Run it in production | "Plan the model swap" / "We are changing the prompt" / "Is this drift?" / "Write up the incident" / "A client is leaving: what do we switch off?" | `adlc-operate` | Release lane and record, watch card, drift signals, incident record, retirement list |
| Write a policy or register | "Put this policy in our format" | `adlc-controlled-document` | A controlled document, checked as an auditor would |
| Present it | "Build the gate review deck" | `adlc-walkthrough-deck` | Slides with one claim each, in the house theme |

`adlc` itself is the router. It picks among the others and holds the rules they all share.

## A typical path through a piece of work

```
onboard -> (modernise: declare the path) -> discovery: go, fix gaps or stop
        -> frame brief -> requirements -> gate 1 -> answer key approved (gate 7)
        -> data register and readiness (gate 6) -> architecture review, security review, human loop -> gate 2
        -> pod manifest -> build (unattended / parallel if you choose) -> control tests -> code review -> gate 3
        -> wiring audit -> readiness audit -> go-live checklist -> gate 5 -> operate + measure
```

Each arrow that says *gate* is a person's decision. The skills prepare the evidence and record the outcome; they never decide.

## Documents, and your house style

The six document skills carry method, not branding. None names an organisation, a colour or a template. Those live in one place: the `House style` block of `.adlc/profile.md` (a blank one is in `profiles/house-style.template.md`). Fill it once and every document skill uses it.

If you already have a skill that lays documents out on your template, keep it. Use these skills for what goes in the document and whether it holds together, and the template skill for how it looks.

```
frame brief -> requirements document -> gate 1
            -> decision records -> process flows + delivery plan -> design document -> gate 2
policy, standard, register: whenever one is needed        deck: for every gate review
```

## What the skills will not do - by design

- **Approve anything on your behalf.** A binding gate needs a named person. `gate.py` refuses a blank name and the placeholders it knows (it cannot tell an invented name from a real one), and refuses `passed` while blocking findings are open.
- **Weaken a check to pass it.** No skipped tests, loosened assertions or lowered thresholds. If a check looks wrong the agent says so and asks.
- **Read credential files, or run destructive commands without showing you the exact target.**
- **Invent a number, an owner or a baseline.** Unknown fields are left marked unknown and listed as questions.
- **Rank people.** Every measure is about the system or the team.
- **Edit a protected path.** CI workflows, code owners, hooks, baselines, thresholds and golden sets: the agent stops and asks.
- **Commit or push against the repository's policy.** Where the profile says `Commits: never`, changes stay in the working tree.
- **Offer a likely cause as an answer.** Until it is checked it says "not checked yet" and names the check.

If an agent using these skills does any of the above, that is a defect in the library. Raise it.

## Where things are kept

Everything lives in `.adlc/` at the repository root; the scripts find that root from any folder inside the repository. Gate records, decisions, audits, reviews and incident records there are evidence: keep them for as long as your retention policy says such records are kept, and do not prune them to tidy the repository.

| Path | What | Written by |
| --- | --- | --- |
| `profile.md`, `code-map.md`, `inventory.md` | The map of the repository | onboard |
| `profile.<layer>.md`, listed under the profile's *Layers* | What differs for one client, regulator or runtime. A layer may tighten the profile and never loosen it; the stricter rule holds | you |
| `discovery.json`, `discovery/` | The discovery record, its sign-off and the two documents rendered from it | discovery |
| `frame/`, `adr/` | Frame briefs and decision records | frame-brief, architecture-review |
| `evalset.json` | The answer key: cases, sets, approval, locked regression cases | eval-set |
| `data-register.json`, `erasure/` | What is read, where every copy is kept, and the receipts of erasure requests | data-governance |
| `claims.json` | The claims register: every figure or compliance statement used outside the team, with its basis, evidence, owner and review date | measure |
| `security/`, `go-live/` | The threat model and red-team plan; the go-live checklist and its evidence | security-review, go-live |
| `gates.json`, `gates/`, `no-waiver` | Gate state and decision records; the gates that may never be waived, one a line | gate-record, by a person |
| `settings`, `run_state.json`, `progress.md` | Unattended-run settings, why it stopped, where it is | unattended-run |
| `fix_cycles.json` | How many fix cycles each check has used, against the bound of two | unattended-run |
| `decisions.md` | Decisions, including every one marked `approved_by: agent` | unattended-run |
| `tasks.json` | The task list for parallel work | parallel-waves |
| `lessons/` | What earlier changes taught that a test cannot hold, one file each | build-change, debug |
| `*.lock` | Present only while a script is writing a record. One left behind means a writer was stopped | the scripts |
| `reviews/`, `bugs/`, `audit/` | Review reports, fault ledgers, audits | code-review, debug, audits |
| `handover/` | The two handover packs | modernise |
| `protected-paths` | The paths an agent may not edit, one pattern a line; the guard scan reads it | harness-guard, by a person |
| `bin/` | The pre-push gate hook, when you ask for gates to be a hard lock | gate-record |

Before you approve a pull request built by an agent, filter `decisions.md` for `approved_by: agent`. That list is everything nobody decided.

## The helper scripts

The agent runs these; you can too. Where a repository has its own gate, coverage or guard script, the skills run that one and these are the fallback. They exist so that schedules, gate state and levels are computed, not reasoned about.

```
python3 skills/adlc-gate-record/scripts/gate.py list
python3 skills/adlc/scripts/state.py check                                # do the gates, the answer key, the data register and the discovery record agree?
python3 skills/adlc-gate-record/scripts/gate.py check g3-merge          # exit 0 only when passed, or waived by a named person until a date
python3 skills/adlc-discovery/scripts/discovery.py check                  # exit 0 only when nothing stands in the way of a go
python3 skills/adlc-eval-set/scripts/evalset.py check                     # the answer key is sound, approved and unchanged since
python3 skills/adlc-data-governance/scripts/data_register.py check        # every dataset owned, every store with a period, erasure tried
python3 skills/adlc-measure/scripts/claims.py check                       # everything said outside has evidence, an owner and a date
python3 skills/adlc-unattended-run/scripts/run_state.py mode
python3 skills/adlc-unattended-run/scripts/run_state.py status
python3 skills/adlc-parallel-waves/scripts/waves.py plan .adlc/tasks.json --max-width 3
python3 skills/adlc-parallel-waves/scripts/report_check.py report.json    # a sub-agent's completion report: done, partial, failed or invalid
python3 skills/adlc-readiness-audit/scripts/grid.py ADLC1-<49 characters> --rung A3
python3 skills/adlc-wiring-audit/scripts/call_sites.py src/controls --root src
python3 skills/adlc-wiring-audit/scripts/reach.py src/controls --root src --entry src/app/handler.py
python3 skills/adlc-build-change/scripts/scope_check.py --base main --scope 'src/intake/*'
python3 skills/adlc-harness-guard/scripts/guard_scan.py --base origin/main
python3 skills/adlc-harness-guard/scripts/skill_scan.py path/to/someone-elses-skill   # reads, runs nothing
python3 tools/identify.py path/to/adlc-skills-2.4.0.zip    # the published release, or a build made before it?
python3 skills/adlc-requirements/scripts/trace.py requirements.md          # exit 1 on any gap
python3 skills/adlc-process-flow/scripts/flow.py flow.json -o flow.mmd
python3 skills/adlc-delivery-plan/scripts/gantt.py plan.json -o plan.svg
```

To make gates a hard lock, ask the agent to "install the pre-push gate hook". It copies `gate.py` into `.adlc/bin/` and blocks a push while any recorded gate is open.

## Running unattended - read this before you do

Three settings, in `.adlc/settings` or as environment variables:

```
EXECUTION=attended     # attended | unattended
SIGNOFF=person         # person | agent   - who accepts the agent's own working drafts
CONTINUE=stop          # stop | continue  - after a passed phase check
```

Start with the defaults. Change one at a time. `SIGNOFF=agent` never covers a binding gate. When a run stops, `run_state.py status` tells you why and, if it needs you, the exact question.

## The playbooks behind the skills

| Playbook | Question it answers |
| --- | --- |
| [Discovery](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/) | Whether to start at all: evidence, then go, fix gaps or stop |
| [Engineering](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/) | What is the standard: stages, gates, rungs, rails |
| [Architecture](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/) | Where each control lives |
| [Dev](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/) | How to wire the controls |
| [QA](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/) | How to prove the controls refuse |
| [Measurement](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/) | How to show it was worth it |
| [Operations](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/) | How to keep it running |
| [Overlay, modernise or replace](https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/) | How agents meet an existing system |
| [Audit sheet](https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/) | Grade seven stages against seven rails |

Each reference file ends with a link to the section it is drawn from. When a skill and a playbook disagree, the playbook is right and the skill has a defect.

## When something goes wrong

| Symptom | Likely cause | Do |
| --- | --- | --- |
| The agent ignores the skills | Not installed where the harness looks, or the session is old | Check the folder; start a new session |
| The wrong skill is used | Two descriptions overlap | Say what outcome you want; then report it so the router's precedence can be fixed |
| "No code map" | Onboarding not run | "Map this repo" |
| The map is wrong | The repository changed, or an inference was wrong | Correct `.adlc/code-map.md` in the same change; re-run onboarding for that area |
| A script path is not found | Skills installed separately | Install the whole library |
| It stopped and you do not know why | - | `run_state.py status` |

## Checking this copy

```
python3 tools/check_library.py                  # structure, links, routing cases, versions
python3 -m unittest discover -s tests           # every helper script and the checker itself
python3 tools/identify.py                       # which published edition this copy is, if any
```

All three read only. In the repository the check and the tests run on every push. Each `.skill` file in a release is built from the same folders these tests ran against, and the release carries a `SHA256SUMS` file to check a download with. Whether an agent picks the right skill is measured separately: `tests/ROUTING-RESULTS.md` gives the figure, the date and the method. What an agent does with the library installed is measured in `tests/BEHAVIOUR-RESULTS.md`: twelve tasks on three models, with and without it, and an earlier four.

## Changing the library

See `CONTRIBUTING.md`. In short: copy `skills/_template/`, write the description first, run `python3 tools/check_library.py`, add routing cases to `tests/routing-cases.json`, bump the version in `VERSION`, the changelog, `index.json` and each skill's `metadata.version` (the check names any that differ), then `python3 tools/package.py`.
