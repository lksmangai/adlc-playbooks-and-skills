# Getting started

Three steps: read enough to share the vocabulary, put the skills in one repository, and run one piece of work through them.

## 1. Read the minimum

Open `playbooks/engineering-playbook/index.html` in a browser. Read the summary and lessons 00 to 03. That gives you the fourteen stages, the nine gates, the two ladders (readiness level L1 to L5, autonomy rung A1 to A5) and the cap that ties them: autonomy never above the weakest rail.

Each playbook has a "Quick start" and a half-day course marked with stars in its facilitator table. The full set is long; nobody is expected to read it in one sitting. Use [the playbook guide](playbooks.md) to find the part your role needs.

## 2. Put the skills in a repository

Requirements: Python 3.9 or later for the helper scripts. No packages.

### Getting the files

| You want | Do this |
| --- | --- |
| Everything, no git | On the repository page: **Code > Download ZIP**. The skills are in `skill-library/skills/` |
| Everything, with updates | `git clone --depth 1 https://github.com/lksmangai/adlc-playbooks-and-skills.git` (the latest copy only: a few megabytes, where the full history is over 100), then `git pull` later |
| One skill | Download its `.skill` file from [`skill-library/dist/`](../skill-library/dist/) (open the file, then **Download raw file**). It is a ZIP of that skill's folder; rename it to `.zip` to unpack it, or add it in the Claude app as it is |
| A fixed version | The **Releases** page: the source ZIP for that version, and the packaged files if they are attached |

The playbooks link to the same files: each "Skills for this playbook" table has a download link under every skill name.

1. Copy every folder under `skill-library/skills/` except `_template` to where your coding agent loads skills from.
   The skills are plain `SKILL.md` folders in the open Agent Skills format, so the same folders work in every agent that reads it. Only the destination differs:

   | Coding agent | For one repository | For yourself, everywhere |
   | --- | --- | --- |
   | Claude Code | `.claude/skills/` | `~/.claude/skills/` |
   | GitHub Copilot (CLI, cloud agent, agent mode in VS Code) | `.github/skills/`, `.claude/skills/` or `.agents/skills/` | `~/.copilot/skills/` or `~/.agents/skills/` |
   | Cursor | `.cursor/skills/` or `.agents/skills/`; it also reads `.claude/skills/` | see Cursor's documentation |
   | Google Antigravity (app, CLI, IDE) | `.agents/skills/` | `~/.gemini/config/skills/` |
   | OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
   | Another agent | wherever it reads `SKILL.md` folders | |

   - Commit the folder when you install for one repository, so the whole team gets the same skills.
   - A team on more than one of these agents can use `.agents/skills/`, which Copilot, Cursor, Antigravity and Codex all read; Claude Code needs `.claude/skills/`.
   - Folder names were checked against each vendor's documentation in December 2026. They change; if a skill does not load, check that agent's documentation first.
   - What this project has run itself, as distinct from what a vendor documents: the scripts and their tests on Linux and Windows on every change, and on macOS twice in December 2026; the demo by hand on Windows; skill selection from the descriptions alone. Nobody here has yet installed the skills into Copilot, Cursor, Antigravity or Codex and watched them load. If you do, a [field report](https://github.com/lksmangai/adlc-playbooks-and-skills/issues/new?template=field-report.md) saying which agent and version is welcome.
   - Fifteen skills call small Python scripts (eighteen scripts in all). They need a mode in which the agent may run commands (agent mode). In a chat-only mode the instructions still load, but the numbers the scripts produce will not.
   - The routing figure in this repository (260 of 261 prompts on all three passes) was measured with one model. Another agent may choose differently; `skill-library/tests/` holds the prompts (`routing-cases.json`), a recorder and a scorer to measure it there.
   - The Claude app: run `python3 skill-library/tools/package.py`. It writes one `.skill` file per skill to `skill-library/dist/`, which you can add in the app if your organisation allows uploaded skills.
2. Start a new session so the skills are picked up.
3. Say: "Set up ADLC here and map this repo." `adlc-codebase-onboard` reads the code and writes `.adlc/profile.md`, `.adlc/code-map.md` and `.adlc/inventory.md`. It changes nothing else.
4. Read what it wrote. Every fact is marked extracted, inferred or ambiguous. Correct the ones it flags for confirmation.
5. Commit `.adlc/`.

Install all thirty-one. The skills hand work to each other, and a missing one shows up as a dead end in the middle of a task.

## 3. Run one piece of work

Pick something small and real. A typical path:

```
onboard -> frame brief -> requirements -> gate 1
        -> architecture review -> gate 2 -> pod manifest
        -> build -> control tests -> code review -> gate 3
        -> wiring audit -> readiness audit -> go-live -> operate + measure
```

You do not have to name a skill. "Write a frame brief for renewal triage", "which controls actually run?" and "can we go to A3?" each route to the right one. The table of what to say is in [`skill-library/README.md`](../skill-library/README.md).

Every arrow that crosses a gate is a person's decision. The skills prepare the evidence and record the outcome. They never decide.

## Starting smaller than the set

Thirty-one skills and nine playbooks are the whole shelf, not the first week. A first capability owes less:

- **Three gates are on every change:** the requirement baseline, the architecture and the merge. The other six bind only when their trigger holds (a change request, a release, data in scope, AI behaviour in scope, an exception, a rung change). The Engineering playbook's gate lesson has the table.
- **Start at the lowest rung.** At A1 a person does the work and the agent assists, and the cap asks for no more than level 1. Each rung above is earned by evidence, so the controls arrive when the autonomy does.
- **The control register says which rows apply.** Its "Applies to" column drops what a small, low-consequence capability does not owe. Nothing in a profile or a starting point loosens a control that does apply.
- **A first pass in five requests:** map the repository, write the frame brief, agree the answer key, make one change test-first, record the gate. The other skills load when the work reaches them.

A shared platform, several teams or a regulated use adds rows; it does not change the method. The front door's "by role" table and each playbook's quick start say where to read next.

## What to expect from the skills

- They report what was checked and what was not. "Not checked yet", with the check that would settle it, is a normal answer.
- They run your repository's own tools before their own, and follow its commit policy.
- They stop and ask before anything that destroys data, spends money or cannot be undone.
- They have not been tested against every phrasing. If a request routes to the wrong skill, add the phrase to `skill-library/tests/routing-cases.json` and to that skill's description (see CONTRIBUTING).
