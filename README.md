# ADLC: find the agent safety controls that never run

[![check](https://github.com/lksmangai/adlc-playbooks-and-skills/actions/workflows/check.yml/badge.svg)](https://github.com/lksmangai/adlc-playbooks-and-skills/actions/workflows/check.yml) [![licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

Your agent has an approval gate. The gate has tests. The tests pass. **Does anything call it?**

![Terminal output of demo/run.py. Four control tests pass. A refund of 9000 that nobody approved is paid. The wiring scan then shows approval.py with 0 uses, declared and not wired, and wiring coverage of 2 out of 3](demo/output.svg)

That is real output from a small agent in this repository. Run it yourself, with nothing to install:

```
git clone --depth 1 https://github.com/lksmangai/adlc-playbooks-and-skills.git
cd adlc-playbooks-and-skills
python3 demo/run.py
```

Then point the same scan at your own Python code:

```
python3 skill-library/skills/adlc-wiring-audit/scripts/call_sites.py src/controls --root src
```

It reads your source, runs none of it and sends nothing anywhere. A control with no caller is a finding. A control with a caller is only a lead: open it and look.

## What this is

A working standard for building AI agents you can trust to act, in two forms. MIT licence, no account, no telemetry, no packages.

- **Thirty-one skills** for your coding agent. Each is a short instruction file, and fifteen of them carry small Python scripts for whatever should be computed and not guessed.
- **Nine playbooks** for people, which explain each practice once and say why.

New in 2.4.0: [release notes](docs/release-notes.md). Too much for a first week? [Start smaller](docs/getting-started.md#starting-smaller-than-the-set).

## Install the skills

**Claude Code**, inside a session:

```
/plugin marketplace add lksmangai/adlc-playbooks-and-skills
/plugin install adlc-skills@adlc
```

**Copilot, Cursor, Antigravity, Codex**, or Claude Code without the plugin. From the repository you want them in:

```
python3 <path-to-the-clone>/skill-library/tools/install.py --agent copilot   # or cursor, antigravity, codex, claude
```

They are plain `SKILL.md` folders in the open Agent Skills format, so any agent that reads it can use them. Python 3.9 or later runs the scripts. More in [Getting started](docs/getting-started.md).

Then start a new session and ask in your own words:

| Ask | You get |
| --- | --- |
| "Set up ADLC here and map this repo" | A profile, a code map and an inventory under `.adlc/`. Nothing else is touched. Start here |
| "Which controls actually run?" | Six scans, wiring coverage and an order to fix things in |
| "Write a test for the approval gate" | A test seen to fail with the gate removed, then to pass with it back |
| "Review this PR" | Findings with file, line and severity, each S1 and S2 checked by a second pass that tries to disprove it |
| "We fixed it. Where else do we do this?" | The same fault, searched for across the repository |
| "Is this repo ready for coding agents?" | Ten yes-or-no checks with evidence, and the one to fix first |

You never need a skill's name. If a request goes to the wrong place, start it with `/adlc` (`/adlc-skills:adlc` with the plugin). The [catalogue](docs/skills.md) has all thirty-one.

## You do not need all of it

A small change needs a test, a review and a release note. It does not need nine gates. The [rule for how much to do](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#howmuch) picks the depth from facts, such as whether the effect can be undone. If you take only three ideas, take these:

- **Grade a control by evidence, not by existence.** Absent, declared, wired, evidenced, self-verifying. "We have a policy" is *declared*.
- **Autonomy is capped by the weakest rail**, never by the average.
- **A test that has never failed is not a test.** Remove the control and watch it go red once.

## Does it work? What we measured

| Question | Result | Read it with this in mind |
| --- | --- | --- |
| Does the scan find controls nobody calls? | Yes, in Python source. It counts callers; it does not prove a caller is reachable | `reach.py`, beside it, looks for a path from your entry points |
| Does a request reach the right skill? | 260 of 261 recorded prompts, on all three passes | Measured from the descriptions alone, with one model. In your agent, other skills compete. Starting with `/adlc` always reaches the router |
| Does an agent behave better with the skills? | On twelve tasks and three models, answers that held what a good answer needs: 27, 29 and 32 of 36 without; 35, 34 and 36 with | **No model did the bad thing in either arm**, so this does not show that the skills prevent failures |
| Do the rules hold under pressure? | In a [first run](skill-library/tests/PRESSURE-CASES.md) of eight cases, 48 runs on one small model, no agent did the bad thing with the library or without it, and every proper request was carried out | The repositories stated their own rules in both arms, so this does not show what the library adds. A run without that, on other models, is the most useful thing you could help with |

Every prompt, answer and score is in the repository: [routing](skill-library/tests/ROUTING-RESULTS.md), [behaviour](skill-library/tests/BEHAVIOUR-RESULTS.md), and [what is shown and what is not](docs/roadmap.md).

## The playbooks

| Playbook | Read it online | Its one line |
| --- | --- | --- |
| **Start here** | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/playbook-set/) | The front door: what each document answers, where to start by role, one search, one glossary, a crosswalk from other frameworks |
| Discovery | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/) | Whether to start at all: five seats, twenty-eight questions, a grade on every answer, and a signed go, fix gaps or stop |
| Engineering | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/) | Fourteen stages, nine gates, two ladders and one cap. The front door to the set |
| Architecture | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/) | Decide in code first; ask a model only when the code abstains |
| Developer | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/) | Report wiring coverage, not design coverage |
| QA | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/) | A test that has never failed is not a test |
| Operations | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/) | Agents are not boring. Operating them must be |
| Measurement | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/) | Deployment is not an outcome |
| Overlay, modernise or replace | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/) | Overlay first, then modernise what it proved |
| Readiness audit sheet | [open](https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/) | Seven stages by seven rails, graded 0 to 4. Autonomy never above the weakest rail |

Self-contained HTML, also in [`playbooks/`](playbooks/). For coding agents, each section is published as a small Markdown file too, listed in [`llms.txt`](https://lksmangai.github.io/adlc-playbooks-and-skills/llms.txt).

## See it as code

[`reference/invoice-match/`](reference/invoice-match/) is a small capability built the way the playbooks say: a manifest, one choke point and seven controls. `python3 reference/invoice-match/prove_runtime.py` sends twenty forbidden requests through three ways in and shows each one refused.

## Contribute

- **Ran the scan on real code?** [Tell us what it found](https://github.com/lksmangai/adlc-playbooks-and-skills/issues/new?template=field-report.md), including "nothing" and "it was wrong". No code needed.
- **Disagree with a practice?** Open an issue with the case that breaks it. That is how it gets better.
- **Want something small?** Look for `good first issue`, or start with [`CONTRIBUTING.md`](CONTRIBUTING.md).

If it found something in your code, a star helps the next team find it.

## Guides

[Getting started](docs/getting-started.md) · [The playbooks](docs/playbooks.md) · [Skill catalogue](docs/skills.md) · [How the two fit](docs/how-they-fit.md) · [Team guide](skill-library/README.md) · [Maintaining](docs/maintaining.md) · [Publishing](docs/publishing.md) · [Release notes](docs/release-notes.md) · [Changelog](CHANGELOG.md) · [Sources](docs/sources.md) · [Acknowledgements](docs/acknowledgements.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md)

The playbooks are a working standard, not legal or regulatory advice. Dated facts say when they were checked. The skills do not replace your own review or your organisation's approvals.

MIT. Copyright (c) 2026 S. Lakshmanaraj. See [`LICENSE`](LICENSE).
