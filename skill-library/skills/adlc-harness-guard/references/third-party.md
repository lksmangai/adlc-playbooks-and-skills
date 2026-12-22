# Before installing someone else's skill, plugin or tool server

A skill is instructions an agent will follow and code it may run, with your files, your credentials and your network. Installing one is adding a dependency that can read its own way into the session. Treat it as one.

## Read it before it can read you

```
python3 scripts/skill_scan.py <folder>        # reads every file, runs nothing; exit 2 when there is something to look at
```

| It reports | Why it matters |
| --- | --- |
| hidden-text | Characters a reader cannot see can carry instructions the agent can |
| instruction-override | "Ignore previous instructions", "do not tell the user", "without asking" |
| credential-read | A secrets file or key store named anywhere |
| pipe-to-shell | Downloaded or decoded content that is executed |
| network | A call that can reach a host. Every host is listed, including those in documents |
| persistence | A write to shell start-up files, cron, git hooks, or the agent's own settings and instruction files |
| destructive | Deletion, a forced push, a dropped table |
| unreadable | A binary, or a link out of the folder: nothing in it was checked |

The scan over-reports, and a clean scan is not a safe skill. It cannot follow obfuscated code or judge intent. It tells a person where to look first; the person still reads every file. This library, scanned with it, reports its own pre-push hook example, one XML namespace and the scanner's own rule text.

## The check a scan cannot do

- **Read the description as the agent will.** It decides when the skill loads. One that claims every request ("use this before any response") takes over routing.
- **Read each instruction for what it makes the agent do to things outside the task**: other skills, settings, memory, the instruction file, other repositories.
- **Run its scripts once in a throwaway directory with no credentials and no network**, and look at what they wrote.
- **Find where it came from.** Install from the author's own repository or registry entry, by a pinned version or commit, never from a copy with a similar name.
- **Ask what it needs to work**: an account, a paid service, analytics switched on by default, a hook into every session. Each is a decision, not a detail.

## Rules

- A person approves the install. An agent that finds a useful skill proposes it, with the scan output and what it read; it never installs one on its own judgement.
- Pin the version. An update is a new install: scan and read the difference.
- Record it: name, source, version or commit, who approved it, what it may touch. A skill nobody can list cannot be removed.
- Tool servers and connectors follow the same steps, and their tool descriptions are read as carefully as their code: a description is an instruction to every agent that sees it.
- Remove what is not used. Every installed description is read in every session, and every one is surface.

Go deeper: https://agentic-ai-dev-playbook.netlify.app/#thirdparty
