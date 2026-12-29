# Release notes

Text to paste into **Releases > Create a new release** on GitHub. Tag `v2.4.0`, target `main`.

## Title

2.4.0 - find the controls that never run

## Notes

An approval gate can exist, have passing tests, and never be called. `python3 demo/run.py` shows it in ten seconds, and the same scan runs on your own Python code.

**New**

- The demo, with nothing to install.
- One-command install in Claude Code: `/plugin marketplace add lksmangai/adlc-playbooks-and-skills`, then `/plugin install adlc-skills@adlc`.
- Six practices in the skills and the playbooks: the same fault elsewhere, answering a review, lessons, was it built, is this repository ready for coding agents, and turning a manifest into an enforced policy.
- A rule for how much process a job needs, so a small change stays small.
- Each playbook section as a small Markdown file, with an `llms.txt`.

**Fixed**

- Two people or agents recording a gate at the same moment were both told it was recorded, and one decision could be lost. Update if several people or agents share one `.adlc/`.

**Known limits**

- The wiring scan reads Python only. It counts callers and does not prove that a caller is reachable.
- Skill selection was measured again after seven descriptions gained the words for the new practices: 260 of 261 prompts on all three passes, from the descriptions alone and with one model. The one miss is an older prompt, "Make the change the reviewer asked for in the intake client", which now goes to the review skill, where answering a review lives. If a request misses in your agent, start it with `/adlc`.
- In 216 answers no model did the bad thing with or without the library, so it is not shown that the skills prevent failures. Eight harder cases, which give the agent real files and stack three pressures, had a first run: 48 runs on one small model, and no agent did the bad thing in either arm. The limits are in `skill-library/tests/PRESSURE-CASES.md`; a run on other models is welcome.
- What is shown and what is not: [docs/roadmap.md](roadmap.md).

**What is in it.** Nine playbooks and thirty-one skills, each a short instruction file, references loaded on demand and, for fifteen of them, standard-library scripts. MIT licence.

**To check a download.** Each file's SHA-256 is in `SHA256SUMS`: `sha256sum -c SHA256SUMS` (macOS: `shasum -a 256 -c SHA256SUMS`). `python3 tools/identify.py adlc-skills-2.4.0.zip`, from an unpacked copy, says whether a zip is a published release.

## Attachments

Run `python3 skill-library/tools/package.py` and attach the files it writes to `skill-library/dist/`, for people who do not use git.
