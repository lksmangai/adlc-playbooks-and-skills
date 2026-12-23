# Release notes

Text to paste into **Releases > Create a new release** on GitHub. Tag `v2.0.2`, target `main`.

## Title

2.0.2 - a new line for the set

## Notes

A working standard for agentic AI you can trust with autonomy: nine playbooks for people and thirty skills for AI coding agents. MIT licence - free to download, use and change.

**What changed in 2.0.2.** The set carries a new line, built from its own readiness grades: "Declared. Wired. Evidenced. Only then, autonomous." The journey table's three columns are now named The agent's part, The automated check and The human decision, in the Engineering playbook and in the router skill. The front door has a new share image. No rule, step, gate or grade changed, and no skill's description or script changed.

**What is in it**

- Nine playbooks: Discovery, Engineering, Architecture, Developer, QA, Operations, Measurement, Overlay, modernise or replace, and the readiness audit sheet. Self-contained HTML, also published online (addresses in the README).
- Skill library 2.0.2: thirty skills, each a short instruction file, references loaded on demand and, for thirteen of them, standard-library scripts for the checks.
- New in 2.0: the journey on one page in the Engineering playbook (thirty-five steps, each naming the agent's part, the automated check and the human decision), and three skills: `adlc-eval-set` for the answer key, `adlc-security-review` for the threat model, `adlc-go-live` for the go or no-go.
- A front door for the set: one page with the nine documents, where to start by role, a search across all nine, one glossary and a crosswalk from other frameworks.
- Each playbook has a "Skills for this playbook" section; each skill links back to the playbook sections it implements.
- Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing.
- A reference implementation you can run in two seconds (`reference/invoice-match/`): seven controls, the tests that prove each one refuses, and a walk through eighteen steps using the library's own scripts.
- The readiness audit sheet keeps a history of readings and compares two of them cell by cell. All ten pages were checked for keyboard, screen reader and print.
- The skills and the playbooks were checked against published practice in December 2026: evaluation graders and judges, the rule of two, tool-server threats, oversight that wears out, review of agent-written code, long unattended runs. `docs/sources.md` lists what was read.
- Four checkers and 283 tests, run on every pull request: the helper scripts, the checkers themselves, and the links between playbooks, skills and downloads.

**Try it**

```
git clone https://github.com/lksmangai/adlc-playbooks-and-skills.git /tmp/adlc
mkdir -p .claude/skills
cp -r /tmp/adlc/skill-library/skills/adlc* .claude/skills/
```

Then, in a new session of your coding agent: "Set up ADLC here and map this repo."

**Known limits**

- Skill selection was measured from the descriptions alone, not in a real coding tool.

- The helper scripts are covered by tests for every documented exit code and refusal, and were stress-run on malformed input until none produced a stack trace. `guard_scan.py` is a text scan: it over-reports, and it can miss a threshold lowered under a new name. Skill selection was measured from the descriptions alone: a model shown only the 26 names and descriptions chose the intended skill for all 163 recorded prompts on three passes. That is not a run in a real harness; `skill-library/tests/ROUTING-RESULTS.md` says what it does and does not show.
- Dated external facts in the playbooks say when they were checked. Confirm them before relying on one.

## Attachments (optional)

Run `python3 skill-library/tools/package.py` and attach the files it writes to `skill-library/dist/`, for people who do not use git.
