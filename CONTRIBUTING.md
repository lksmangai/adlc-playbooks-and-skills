# Contributing

Corrections, new practices and new skills are welcome. This page is the short version; the detail is in [`docs/maintaining.md`](docs/maintaining.md) and [`skill-library/CONTRIBUTING.md`](skill-library/CONTRIBUTING.md).

## Ways to help

- **Tell us what a scan found on real code.** Counts are enough. Use the field report template; a finding that was wrong is the most useful kind.
- **Report something wrong.** A dated fact that has moved, a number that does not add up, a link that goes nowhere, a skill that picked the wrong route. Open an issue with the playbook section or the skill name and what you expected.
- **Propose a practice.** Say what failure it prevents and how you would check it is followed. A practice nobody can check tends not to be merged.
- **Send a change.** Fork, branch, change, run the checks, open a pull request.

New here? Issues labelled `good first issue` are small and self-contained: a dated fact to re-check, a routing case to add, a figure caption to tighten. The largest open question is whether the rules hold under pressure: `skill-library/tests/PRESSURE-CASES.md` has eight cases with a first run that told no arm apart; a run on another model, without the rule written in the repository, would say more.

## Before you open a pull request

```
python3 tools/check_playbooks.py
python3 skill-library/tools/check_library.py
python3 tools/check_links.py
python3 -m unittest discover -s skill-library/tests
python3 -m unittest discover -s tools/tests
```

All must pass. They need Python 3.9 or later and nothing else.

- A playbook change that adds or removes a figure renumbers the figures after it and updates that playbook's figure index.
- A skill change updates `skill-library/index.json`, the routing cases and the changelog.
- Nothing names an organisation, a customer or a private system. Examples are generic.
- British spelling; a spaced hyphen, not a long dash.

## What happens next

A maintainer reviews it. Small corrections are usually merged as they are. Changes to a shared number or name - stages, gates, rails, grades, levels, rungs - touch all nine playbooks and the skills, so expect discussion first; opening an issue before the work saves time.

By contributing you agree that your contribution is released under this repository's MIT licence.

Please follow the [code of conduct](CODE_OF_CONDUCT.md).
