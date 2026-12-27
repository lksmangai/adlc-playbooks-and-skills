# ADLC playbooks and skills

[![check](https://github.com/lksmangai/adlc-playbooks-and-skills/actions/workflows/check.yml/badge.svg)](https://github.com/lksmangai/adlc-playbooks-and-skills/actions/workflows/check.yml) [![licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

[![Build agents that run, not agents that exist](playbooks/engineering-playbook/og-card.png)](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/)

**A working standard for agentic AI you can trust with autonomy - free to download, use and change.**

Most teams building AI agents can show you their safety controls in code. Fewer can show which of those controls is actually called when a real request runs. This repository is how to close that gap, in two forms:

- **Nine playbooks** that explain the standard, lesson by lesson, for people.
- **Thirty-one skills** that carry the same standard out inside a repository, for an AI coding agent to follow.

A playbook explains a practice once and says why. A skill does it every time: what to read first, which template to fill, which command produces the number, and when to stop and ask a person. Each playbook names the skills that carry it out, and each skill links back to the section it implements.

## Try it in ten minutes

1. **Read** the [Engineering playbook](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/): the summary and lessons 00 to 03 give you the vocabulary.
2. **Install** the skills where your coding agent loads them. They are plain `SKILL.md` folders, so the same ones work in Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex and any other agent that reads the open Agent Skills format; only the folder differs. For Claude Code, in the repository you want to work in:

   ```
   git clone https://github.com/lksmangai/adlc-playbooks-and-skills.git /tmp/adlc
   mkdir -p .claude/skills
   cp -r /tmp/adlc/skill-library/skills/adlc* .claude/skills/
   ```

   | Coding agent | Copy into (one repository) |
   | --- | --- |
   | Claude Code | `.claude/skills/` |
   | GitHub Copilot | `.github/skills/` |
   | Cursor | `.cursor/skills/` |
   | Google Antigravity | `.agents/skills/` |
   | OpenAI Codex | `.agents/skills/` |

3. **Ask**, in a new session: *"Set up ADLC here and map this repo."* It reads the code and writes a profile, a code map and an inventory. It changes nothing else.
4. **Then ask** the question this standard starts from: *"Which controls actually run?"*

No git? Use **Code > Download ZIP** on this page, or take a single skill as a `.skill` file from [`skill-library/dist/`](skill-library/dist/).

Python 3.9 or later for the helper scripts; no packages, no service, no cost. Or let one command do the copying: `python3 skill-library/tools/install.py --agent claude` (or `copilot`, `cursor`, `antigravity`, `codex`). Add `--user` to install for all your repositories: that works for Claude Code, Copilot, Antigravity and Codex, and for Cursor the script asks you to name the folder with `--dest`. The folders for each agent, for one repository or for all of yours, and the fuller set-up are in [Getting started](docs/getting-started.md).

## Three ideas worth taking

- **A control is graded by evidence, not existence.** Absent, declared, wired, evidenced, self-verifying. "We have a policy" is declared. "The build fails when it is removed, and we watched it fail" is evidenced.
- **Autonomy is capped by the weakest rail.** Seven rails are graded; an agent's permitted autonomy is set by the lowest, not the average.
- **A requirement is a sentence that can be failed.** Every prohibition gets its own must-not-happen test, and that test alone can block a release.

## The playbooks

| Playbook | Read it online | Its one line |
| --- | --- | --- |
| **Start here** | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/playbook-set/) | The front door: what each document answers, where to start by role, one search, one glossary, a crosswalk from other frameworks |
| Discovery | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/) | Whether to start at all: five seats, twenty-eight questions, a grade on every answer, and a signed go, fix gaps or stop |
| Engineering | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/) | Fourteen stages, nine gates, two ladders and one cap. The front door to the set |
| Architecture | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/) | Decide in code first; ask a model only when the code abstains |
| Developer | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/) | Report wiring coverage, not design coverage |
| QA | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/) | A test that has never failed is not a test |
| Operations | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/) | Agents are not boring. Operating them must be |
| Measurement | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/) | Deployment is not an outcome |
| Overlay, modernise or replace | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/) | Overlay first, then modernise what it proved |
| Readiness audit sheet | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/) | Seven stages by seven rails, graded 0 to 4. Autonomy never above the weakest rail |

The same pages are in [`playbooks/`](playbooks/) as self-contained HTML; open any `index.html` in a browser.

## The skills

Thirty-one, grouped by when you reach for them: start, frame and design, build, prove, decide and run, documents. You do not need the names - ask in plain words, or begin with `/adlc`, and the router picks. See the [skill catalogue](docs/skills.md) and [what to say for each](skill-library/README.md).

Every skill reads the repository's own profile first and uses its tools and its commit policy. At every gate a person decides; the skills prepare the evidence and record the outcome.

## What is here

| Folder | Contents |
| --- | --- |
| [`playbooks/`](playbooks/) | Ten self-contained HTML pages: the front door, eight playbooks and the audit sheet. Open any `index.html` in a browser; nothing to install |
| [`skill-library/`](skill-library/) | The skills, their index, routing test cases and four tools (check, package, install, identify). Version in `skill-library/VERSION` |
| [`docs/`](docs/) | Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing, release notes, [what is shown and what comes next](docs/roadmap.md), and the [sources](docs/sources.md) the skills were last checked against |
| [`reference/`](reference/) | A small capability you can run: manifest, one choke point, seven controls, control tests, proof of failure and an answer key. `python3 walk.py` takes it through eighteen steps with the skill library's own scripts |
| [`tools/`](tools/) | `check_playbooks.py`, `check_links.py`, `check_live.py` and `archive.py`, with their own tests |
| `.github/` | The automated check, and templates for issues and pull requests |

## Start here

| You are | Read | Then |
| --- | --- | --- |
| New to the standard | [Getting started](docs/getting-started.md) | The Engineering playbook, lessons 00 to 03 |
| A developer setting up a repository | [Getting started, part 2](docs/getting-started.md#2-put-the-skills-in-a-repository) | [`skill-library/README.md`](skill-library/README.md) |
| Wanting to see it as code | [`reference/`](reference/) | `python3 reference/invoice-match/walk.py` |
| Looking for a particular skill | [Skill catalogue](docs/skills.md) | - |
| Looking for a particular topic | [The playbooks](docs/playbooks.md) | [How playbooks and skills fit](docs/how-they-fit.md) |
| Changing a playbook or a skill | [Maintaining](docs/maintaining.md) | [`skill-library/CONTRIBUTING.md`](skill-library/CONTRIBUTING.md) |
| Setting this repository up on GitHub | [Publishing](docs/publishing.md) | - |

## Checks

```
python3 tools/check_playbooks.py                      # figures, indexes, links, lesson numbers, headings, reading time, licence
python3 skill-library/tools/check_library.py          # skill structure, routing cases, links
python3 tools/check_links.py                          # playbooks, skills and downloads agree
python3 tools/release_check.py                        # all of these in one report: PASS, FAIL or NOT RUN for each (--quick leaves the tests out)
python3 tools/impact.py                               # what an uncommitted change touches: removed ids, pages to publish, packages to rebuild
python3 -m unittest discover -s skill-library/tests   # the helper scripts and the checker
python3 -m unittest discover -s tools/tests           # the repository checkers and the reference implementation
```

All need Python 3.9 or later and no packages, and all run on every pull request. The checkers read only. Each checker is itself tested by planting one defect at a time in a copy and expecting it to be named.

Whether an agent picks the right skill has been measured from the descriptions alone: a model shown only the thirty-one names and descriptions chose the intended skill for 250 of 251 recorded prompts on every one of three passes; nine of the prompts are requests that should load no skill at all, and none did. The one miss is an older prompt about an OCR upgrade that made extraction worse, which one pass in three sent to the debugging skill. Earlier runs missed one prompt of 200 and four of 221, and the results say which and what changed. That is not a run in a real harness, where each request arrives alone and other skills compete. [`skill-library/tests/ROUTING-RESULTS.md`](skill-library/tests/ROUTING-RESULTS.md) records the runs, the method and its limits, and how to measure it in yours. It also records what happens when a coding agent shortens the descriptions to fit its listing budget: 211 of 229 with the first 150 characters, 199 with names only (measured on 2.2.0). Whether an agent's output is better with a skill than without one has been measured twice, both times small. On twelve tasks that hide their trap, three models and 216 answers, no model did the bad thing with or without the library; with it, more answers held what a good answer needs (27, 29 and 32 of 36 without; 35, 34 and 36 with). [`skill-library/tests/BEHAVIOUR-RESULTS.md`](skill-library/tests/BEHAVIOUR-RESULTS.md) has the table and its limits. [`docs/roadmap.md`](docs/roadmap.md) says what is shown, what is not, and what comes next.

## What is deliberately not here

Repository profiles. A profile (`.adlc/profile.md`) describes one codebase - its locations, its own tools, its hazards - and lives in that codebase. This repository holds only the blank house-style template.

## Contributing

Corrections and proposals are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md), the [code of conduct](CODE_OF_CONDUCT.md) and [`SECURITY.md`](SECURITY.md). Changes are listed in [`CHANGELOG.md`](CHANGELOG.md).

## A note on use

The playbooks describe a working standard, not legal or regulatory advice. Dated facts about regulations, standards and tools say when they were checked; confirm them before relying on one. The skills advise an AI coding agent and do not replace your own review or your organisation's approvals.

## If it helps

Star the repository so other people can find it, and open an issue when a practice does not survive contact with your codebase - that is how the next version gets better. Issues marked `good first issue` are a good place to start contributing.

## Acknowledgements

Some practices here were sharpened by studying how other open agent-skill projects are organised, among them exasol-agent-skills, vibe-skill and antigravity-skill-engine. The build-a-change skill draws on ideas that several widely used skill collections share: interviewing before building (popularised by Matt Pocock's grill-me), test first (Superpowers and others), the smallest change and reuse before writing (the Karpathy-inspired guidelines and ponytail), short replies (caveman), tracing how code connects (graphify, Understand-Anything) and care over the surface a person decides from (impeccable). The text, figures and code in this repository are original. Version 1.7.0 took further ideas from published skill projects, each rewritten for this standard: questioning a plan until its gaps show (Matt Pocock's skills), a development method with an explicit human decision before building (Superpowers), a lifecycle with a verification step at each stage (Addy Osmani's agent-skills), a fresh verifier that tries to disprove each finding (Cloudflare's security-audit-skill), reviewers who read only the document (Google's Elephant-Goldfish Model), checking a "done" claim against the running application (Reticle), and scanning a skill before installing it (NVIDIA's SkillSpector). No text or code from any of them is included.

## Licence

MIT. Copyright (c) 2026 S. Lakshmanaraj. You may copy, change and share the playbooks, the skills, the scripts and these guides, provided the copyright notice and the licence text stay with them. See [`LICENSE`](LICENSE).
