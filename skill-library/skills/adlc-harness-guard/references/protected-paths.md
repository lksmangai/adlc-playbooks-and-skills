# Protected paths

Take the list from the profile (`Guard: protected paths`) or `.adlc/protected-paths` (one pattern per line: a glob such as `*baseline*`, a file, or a directory such as `evals/`, which covers everything under it; `#` starts a comment). Where neither exists, treat these as protected and propose the file.

| Class | Typical paths | Why |
| --- | --- | --- |
| Pipeline | `.github/workflows/**`, CI configuration | It decides what every future change is checked against |
| Ownership | `CODEOWNERS` | It decides who can clear a finding |
| Agent configuration | The settings, hooks and tool-server lists of every coding agent the repository uses (for example `.claude/settings.json`, `.mcp.json`, `.cursor/mcp.json`, `.cursor/hooks.json`, `.vscode/mcp.json`, `.codex/config.toml`, `.gemini/settings.json`, `.github/hooks/`), skill and sub-agent folders, instruction files | It runs or steers inside the agent |
| Gates and ratchets | gate scripts, ratchet scripts, `*baseline*`, floors, allow-lists | The agent is graded by them |
| The answer key | golden sets, frozen eval sets, parity fixtures, acceptance tests, `min_accuracy` and other thresholds | An agent that can edit its test will |
| Secrets | `.env`, `.env.*` (not `*.example`), private keys, credential stores | Never read, never written |

## When a change needs one

1. Stop. Say which path and why the change needs it.
2. Propose the exact edit as a diff in the reply. Do not apply it.
3. The operator makes or approves it. Their approval is of that commit; a new push needs a new one.

## What a hook must cover

Every tool that can reach a file: read, search, edit, write, notebook edit and the shell - including redirection, `sed -i` and `tee`. Matching on command text is best effort; a restriction that must hold also needs permission rules or a sandbox behind it.

Exit code 2 (or a structured deny) blocks. Exit code 1 does not. A hook that crashes, cannot start or times out lets the action through unless it is written so that anything it does not positively recognise ends in a block.

## The test

One test per guard, on every pull request: a known-bad input is blocked, a known-good input passes. A hook that stopped firing looks exactly like a clean run.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#harness
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#agentconfig
