# Resuming

1. `run_state.py status`
   - exit 4, no record or one that cannot be read: the last session crashed. A damaged record is never read as "complete". Inspect `git status` and `.adlc/progress.md`; do not assume the last task finished. Re-verify it.
   - `needs_person`: show the question. Proceed only when the person has answered in this session, then record the answer in `.adlc/decisions.md` with their name.
   - `failed`: show the error. Do not retry until the cause has changed; say what to fix.
   - `phase_done`: check the phase gate with **adlc-gate-record** (`gate.py check phase-<n>`), then start the next phase.
   - `complete`: say so; do nothing.
2. `run_state.py stop running --reason "phase <n>, task <id>"`.
3. Work one task. Leave a checkpoint and an updated `.adlc/progress.md`. The checkpoint is a commit only where the profile says commits are allowed; otherwise it is a working tree with the task complete, its tests run, and the changed files listed in the progress file.
4. Write the next stop record.

`.adlc/progress.md` holds: current phase, tasks done, the task in hand, what was verified and how, what is next. It is written by the coordinating session only.

Go deeper: https://agentic-ai-dev-playbook.netlify.app/#unattendedrun
