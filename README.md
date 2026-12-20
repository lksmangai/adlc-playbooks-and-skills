# ADLC playbooks and skills

[![check](https://github.com/lksmangai/adlc-playbooks-and-skills/actions/workflows/check.yml/badge.svg)](https://github.com/lksmangai/adlc-playbooks-and-skills/actions/workflows/check.yml) [![licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

The working standard for building, testing, measuring and running agentic AI, in two forms:

- **Eight playbooks** that explain the standard, lesson by lesson, for people.
- **Twenty-four skills** that carry the same standard in a form an AI coding agent follows.

Each playbook has a "Skills for this playbook" section that names the skills which carry it out, and each skill links back to the playbook sections it implements. The playbooks are also published as web pages; the addresses are in [the playbook guide](docs/playbooks.md).

The playbooks say what good looks like and why. The skills say what to read first, which template to fill, which command produces the number, and when to stop and ask a person.

## What is here

| Folder | Contents |
| --- | --- |
| [`playbooks/`](playbooks/) | Eight self-contained HTML pages. Open any `index.html` in a browser; nothing to install |
| [`skill-library/`](skill-library/) | The skills, their index, routing test cases and two tools. Version in `skill-library/VERSION` |
| [`docs/`](docs/) | Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing |
| [`tools/`](tools/) | `check_playbooks.py`, which checks figure numbering, figure indexes and links between playbooks |
| `.github/` | The automated check, and templates for issues and pull requests |

## Start here

| You are | Read | Then |
| --- | --- | --- |
| New to the standard | [Getting started](docs/getting-started.md) | The Engineering playbook, lessons 00 to 03 |
| A developer setting up a repository | [Getting started, part 2](docs/getting-started.md#2-put-the-skills-in-a-repository) | [`skill-library/README.md`](skill-library/README.md) |
| Looking for a particular skill | [Skill catalogue](docs/skills.md) | - |
| Looking for a particular topic | [The playbooks](docs/playbooks.md) | [How playbooks and skills fit](docs/how-they-fit.md) |
| Changing a playbook or a skill | [Maintaining](docs/maintaining.md) | [`skill-library/CONTRIBUTING.md`](skill-library/CONTRIBUTING.md) |
| Setting this repository up on GitHub | [Publishing](docs/publishing.md) | - |

## The playbooks

| Playbook | Folder | Its one line |
| --- | --- | --- |
| Engineering | `playbooks/engineeringplaybook` | Fourteen stages, nine gates, two ladders and one cap. The front door to the set |
| Architecture | `playbooks/archplaybook` | Decide in code first; ask a model only when the code abstains |
| Developer | `playbooks/devplaybook` | Report wiring coverage, not design coverage |
| QA | `playbooks/qaplybook` | A test that has never failed is not a test |
| Operations | `playbooks/opsplaybook` | Agents are not boring. Operating them must be |
| Measurement | `playbooks/measurementbook` | Deployment is not an outcome |
| Modernise or overlay | `playbooks/modernize` | Overlay first, then modernise what it proved |
| Readiness audit sheet | `playbooks/adlcchecklist` | Seven stages by seven rails, graded 0 to 4. Autonomy never above the weakest rail |

## Checks

```
python3 tools/check_playbooks.py
python3 skill-library/tools/check_library.py
```

Both need Python 3.9 or later and no packages. Both run on every pull request.

## What is deliberately not here

Repository profiles. A profile (`.adlc/profile.md`) describes one codebase - its locations, its own tools, its hazards - and lives in that codebase. This repository holds only the blank house-style template.

## Contributing

Corrections and proposals are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md), the [code of conduct](CODE_OF_CONDUCT.md) and [`SECURITY.md`](SECURITY.md). Changes are listed in [`CHANGELOG.md`](CHANGELOG.md).

## A note on use

The playbooks describe a working standard, not legal or regulatory advice. Dated facts about regulations, standards and tools say when they were checked; confirm them before relying on one. The skills advise an AI coding agent and do not replace your own review or your organisation's approvals.

## Acknowledgements

Some practices here were sharpened by studying how other open agent-skill projects are organised, among them exasol-agent-skills, vibe-skill and antigravity-skill-engine. The text, figures and code in this repository are original.

## Licence

MIT. Copyright (c) 2026 S. Lakshmanaraj. You may copy, change and share everything here - the playbooks, the skills, the scripts and these guides - provided the copyright notice and the licence text stay with it. See [`LICENSE`](LICENSE).
