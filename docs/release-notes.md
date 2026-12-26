# Release notes

Text to paste into **Releases > Create a new release** on GitHub. Tag `v2.2.0`, target `main`.

## Title

2.2.0 - the New Year release

## Notes

A working standard for agentic AI you can trust with autonomy: nine playbooks for people and thirty-one skills for AI coding agents. MIT licence - free to download, use and change.

**What changed in 2.2.0.** An independent recheck of all thirty skills found seven playbook sections that no skill carried, and two scripts that knew about only one coding agent. `adlc-architecture-review` now covers what the model reads on each step: the order and budget of the context, what must hold when the window fills, and what is remembered. `adlc-control-test` covers the tests the rules ask for: disclosure, marking, fairness, prohibited uses and accessibility. `adlc-operate` covers the incident review and what changes when the agent itself is the incident. `adlc-harness-guard` protects the configuration of Cursor, Copilot, Codex and Gemini-based agents as well as Claude Code. All thirty-one skills pass the Agent Skills reference validator, and the fourteen that ship scripts declare Python 3.9 in the `compatibility` field. The playbooks were rechecked the same way and gained four sections: what must still be true when the context window fills (Architecture), every coding agent's configuration as a protected path (Developer), a model may recognise a test (QA), and energy and carbon as a line on the metric card (Measurement). Routing was measured again with twenty-nine more prompts, eight of them requests that should load no skill: 229 of 229 on each of three passes with all thirty-one skills in, after three descriptions gained the words that four prompts had missed on. `adlc-readiness-audit` now carries what makes a grid an audit of record: two graders, a sample that reaches every rail and when to audit again. A thirty-first skill, `adlc-data-governance`, gathers what the data owner asks into one place: the register of what is read and where every copy is kept, the seven readiness checks for gate 6, and an erasure request carried to a receipt from every store. `tools/install.py` installs every skill for the coding agent you name in one command.

**To check a download.** Each file's SHA-256 is in `SHA256SUMS`. On Linux or macOS: `sha256sum -c SHA256SUMS` (macOS: `shasum -a 256 -c SHA256SUMS`). On Windows: `certutil -hashfile adlc-skills-2.2.0.zip SHA256` and compare with the line for that file. `python3 tools/identify.py adlc-skills-2.2.0.zip`, from an unpacked copy, says whether a zip is a published release. Install the `.skill` files or the folders inside the zip; the zip is the complete source, with its tests.

**What is in it**

- Nine playbooks: Discovery, Engineering, Architecture, Developer, QA, Operations, Measurement, Overlay, modernise or replace, and the readiness audit sheet. Self-contained HTML, also published online (addresses in the README).
- Skill library 2.2.0: thirty-one skills, each a short instruction file, references loaded on demand and, for fourteen of them, standard-library scripts for the checks.
- New in 2.0: the journey on one page in the Engineering playbook (thirty-five steps, each naming the agent's part, the automated check and the human decision), and three skills: `adlc-eval-set` for the answer key, `adlc-security-review` for the threat model, `adlc-go-live` for the go or no-go.
- A front door for the set: one page with the nine documents, where to start by role, a search across all nine, one glossary and a crosswalk from other frameworks.
- Each playbook has a "Skills for this playbook" section; each skill links back to the playbook sections it implements.
- Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing.
- A reference implementation you can run in two seconds (`reference/invoice-match/`): seven controls, the tests that prove each one refuses, and a walk through eighteen steps using the library's own scripts.
- The readiness audit sheet keeps a history of readings and compares two of them cell by cell. All ten pages were checked for keyboard, screen reader and print.
- The skills and the playbooks were checked against published practice in December 2026: evaluation graders and judges, the rule of two, tool-server threats, oversight that wears out, review of agent-written code, long unattended runs. `docs/sources.md` lists what was read.
- Four checkers and 313 tests, run on every pull request: the helper scripts, the checkers themselves, and the links between playbooks, skills and downloads.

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
