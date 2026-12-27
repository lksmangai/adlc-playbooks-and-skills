# Release notes

Text to paste into **Releases > Create a new release** on GitHub. Tag `v2.3.0`, target `main`.

## Title

2.3.0 - the New Year release

## Notes

A working standard for agentic AI you can trust with autonomy: nine playbooks for people and thirty-one skills for AI coding agents. MIT licence - free to download, use and change.

**What changed in 2.3.0.** Eight practices from running agents in regulated, document-heavy service work, in the playbooks and in the skills. The Measurement playbook and `adlc-measure` gain the claims register: every figure or compliance statement used outside the team, with its basis, evidence, owner and review date, checked by a new script, `claims.py`; and unit economics (worth, affordable, cost, and a margin floor). The Architecture playbook and `adlc-architecture-review` gain the reading ladder for documents (cheapest method first, one gate that promotes, unknown is never no), reserved acts (what only a licensed or accountable person may perform, at any rung) and running on the customer's machines. The Operations playbook, `adlc-human-loop` and `adlc-operate` gain one exception contract, standing instructions and suppression held as records, and the checklist for an account that leaves. The Overlay playbook and `adlc-modernise` gain one model between the systems. No skill was added. Six descriptions gained the words a person would type for these practices, and two more for what came after; twenty-two prompts were added, and skill selection was measured again: 250 of 251 on all three passes. `state.py check` now reads the claims register too, and the claims register is artefact AR-21.

**To check a download.** Each file's SHA-256 is in `SHA256SUMS`. On Linux or macOS: `sha256sum -c SHA256SUMS` (macOS: `shasum -a 256 -c SHA256SUMS`). On Windows: `certutil -hashfile adlc-skills-2.3.0.zip SHA256` and compare with the line for that file. `python3 tools/identify.py adlc-skills-2.3.0.zip`, from an unpacked copy, says whether a zip is a published release. Install the `.skill` files or the folders inside the zip; the zip is the complete source, with its tests.

**What is in it**

- Nine playbooks: Discovery, Engineering, Architecture, Developer, QA, Operations, Measurement, Overlay, modernise or replace, and the readiness audit sheet. Self-contained HTML, also published online (addresses in the README).
- Playbook edition 2.3.0.
- Skill library 2.3.0: thirty-one skills, each a short instruction file, references loaded on demand and, for fifteen of them, standard-library scripts for the checks.
- New in 2.0: the journey on one page in the Engineering playbook (thirty-five steps, each naming the agent's part, the automated check and the human decision), and three skills: `adlc-eval-set` for the answer key, `adlc-security-review` for the threat model, `adlc-go-live` for the go or no-go.
- A front door for the set: one page with the nine documents, where to start by role, a search across all nine, one glossary and a crosswalk from other frameworks.
- Each playbook has a "Skills for this playbook" section; each skill links back to the playbook sections it implements.
- Guides: getting started, the playbooks, the skill catalogue, how the two fit, maintaining, publishing.
- New in 2.3: the reference implementation also goes wrong on purpose (`walk_failures.py`: nine failures, each caught by a record or a control) and proves its controls at runtime (`prove_runtime.py`: twenty forbidden cases through three ways in, each refused, with evidence).
- A reference implementation you can run in two seconds (`reference/invoice-match/`): seven controls, the tests that prove each one refuses, and a walk through eighteen steps using the library's own scripts.
- The readiness audit sheet keeps a history of readings and compares two of them cell by cell. All ten pages were checked for keyboard, screen reader and print.
- The skills and the playbooks were checked against published practice in December 2026: evaluation graders and judges, the rule of two, tool-server threats, oversight that wears out, review of agent-written code, long unattended runs. `docs/sources.md` lists what was read.
- Four checkers and 381 tests, run on every pull request: the helper scripts, the checkers themselves, and the links between playbooks, skills and downloads.

**Try it**

```
git clone https://github.com/lksmangai/adlc-playbooks-and-skills.git /tmp/adlc
mkdir -p .claude/skills
cp -r /tmp/adlc/skill-library/skills/adlc* .claude/skills/
```

Then, in a new session of your coding agent: "Set up ADLC here and map this repo."

**Known limits**

- Skill selection was measured from the descriptions alone, not in a real coding tool. What an agent does with the library installed was measured on twelve tasks that hide their trap, three models of one family and 216 answers, scored by two scorers who were not shown which answers had it. No model did the bad thing with or without the library; with it, more answers held what a good answer needs, most of all on the smallest model. `skill-library/tests/BEHAVIOUR-RESULTS.md` gives the table and seven limits. A second model family, a second coding agent and human scorers are not shown.
- The helper scripts are covered by tests for every documented exit code and refusal, and were stress-run on malformed input until none produced a stack trace. `guard_scan.py` is a text scan: it over-reports, and it can miss a threshold lowered under a new name. Skill selection was measured from the descriptions alone: a model shown only the thirty-one names and descriptions chose the intended skill for 250 of 251 recorded prompts on all three passes (one prompt went to a neighbouring skill on one pass). That is not a run in a real harness; `skill-library/tests/ROUTING-RESULTS.md` says what it does and does not show.
- What is shown, what is not, and what comes next is in [docs/roadmap.md](roadmap.md). Runtime proof is shown in the reference implementation, not in a deployed system.
- Dated external facts in the playbooks say when they were checked. Confirm them before relying on one.

## Attachments

Run `python3 skill-library/tools/package.py` and attach the files it writes to `skill-library/dist/`, for people who do not use git.
