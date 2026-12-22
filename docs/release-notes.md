# Release notes

Text to paste into **Releases > Create a new release** on GitHub. Tag `v1.9.0`, target `main`.

## Title

1.9.0 - discovery: find out what is true, then decide what to build

## Notes

A working standard for agentic AI you can trust with autonomy: nine playbooks for people and twenty-seven skills for AI coding agents. MIT licence - free to download, use and change.

**What is in it**

- Nine playbooks: Discovery (new), Engineering, Architecture, Developer, QA, Operations, Measurement, Overlay, modernise or replace, and the readiness audit sheet. Self-contained HTML, also published online (addresses in the README).
- Skill library 1.9.0: twenty-seven skills, each a short instruction file, references loaded on demand and, for eleven of them, standard-library scripts for the checks.
- Each playbook has a "Skills for this playbook" section; each skill links back to the playbook sections it implements.
- Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing.
- Three checkers and 222 tests, run on every pull request: the helper scripts, the checkers themselves, and the links between playbooks, skills and downloads.

**Try it**

```
git clone https://github.com/lksmangai/adlc-playbooks-and-skills.git /tmp/adlc
mkdir -p .claude/skills
cp -r /tmp/adlc/skill-library/skills/adlc* .claude/skills/
```

Then, in a new session of your coding agent: "Set up ADLC here and map this repo."

**Known limits**

- Links to the Discovery playbook work once its site is deployed. Deploy it before, or with, this release.

- The helper scripts are covered by tests for every documented exit code and refusal, and were stress-run on malformed input until none produced a stack trace. `guard_scan.py` is a text scan: it over-reports, and it can miss a threshold lowered under a new name. Skill selection was measured from the descriptions alone: a model shown only the 26 names and descriptions chose the intended skill for all 163 recorded prompts on three passes. That is not a run in a real harness; `skill-library/tests/ROUTING-RESULTS.md` says what it does and does not show.
- Dated external facts in the playbooks say when they were checked. Confirm them before relying on one.

## Attachments (optional)

Run `python3 skill-library/tools/package.py` and attach the files it writes to `skill-library/dist/`, for people who do not use git.
