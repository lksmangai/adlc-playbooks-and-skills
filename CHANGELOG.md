# Changelog

Changes to the repository as a whole. The skill library keeps its own detailed log in [`skill-library/CHANGELOG.md`](skill-library/CHANGELOG.md).

## 1.2.1 - 2026-12-20

- Every playbook gains a "Skills for this playbook" section: a figure, a table of the skills that carry that playbook out, the section to read first, and a link to this repository. The audit sheet gains the same as a short panel.
- Every playbook footer links to this repository.
- The skills link to the newer playbook sections.
- README reworked around a ten-minute start; release notes added in `docs/release-notes.md`.
- Packaged skills committed in `skill-library/dist/`: one `.skill` file per skill and one ZIP of the library. The playbooks link to them, with a download link under every skill name and a link to download everything.

## 1.2.0 - 2026-12-20

First public release.

- Eight playbooks: Engineering, Architecture, Developer, QA, Operations, Measurement, Modernise or overlay, and the readiness audit sheet.
- Skill library 1.2.0: twenty-four skills, their index, routing cases and two tools.
- Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing.
- `tools/check_playbooks.py` and an automated check on every pull request.
- MIT licence.
