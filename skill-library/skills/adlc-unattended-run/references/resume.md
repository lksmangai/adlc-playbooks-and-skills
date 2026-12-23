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

## State lives in files, not in the conversation

A long run passes through many sessions, and each one starts knowing nothing. What makes that workable is the same every time.

**Start of every session, in this order:**

1. Confirm where you are: the directory and the branch.
2. Read `.adlc/progress.md` and the task list.
3. Read the last commits or, where commits are not allowed, the changed files listed in the progress file.
4. Run the checks. If they fail before you have changed anything, that is the first task.
5. Only then take the next unfinished task.

**During:**

- One task per session. A session that tries to finish everything leaves several things half done.
- The task list says what "done" means for each task. You may mark a task as passing or failing. You may not delete a task, reword its criteria or mark it passing without its check having run: that is a change to the specification, and it needs a person.

**End of every session:**

- Leave the tree in a state another session could continue from: the task complete or cleanly reverted, checks run, nothing half written.
- Write the hand-over note in `.adlc/progress.md`: what was done, what was verified and how, what is next, what is blocking.
- A fresh session reading a good note usually does better than a long session that has summarised itself several times. Prefer the hand-over to carrying on.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#unattendedrun
