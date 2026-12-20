# Onboarding procedure

Each step is a search, not a judgement. Record the command for every count.

1. **Shape.** Languages, package manifests and lockfiles, entrypoints, test framework, CI configuration, deployment descriptors. Commands for build, test, lint and run - copied from the manifests and CI, not guessed.
2. **Layout.** The top two directory levels with one line each on what lives there.
3. **Agents.** Every place a model is called. For each: the module, the prompt source, the tools it can reach, whether it has a manifest (`agent.yaml`, `pod.yaml`).
4. **Systems of record.** Every database client, external API client, message producer and file sink. Mark which calls mutate.
5. **Controls.** Validators, approval checks, budget or rate limits, allow-lists, tenant scoping, redaction, audit and trace. Where each is defined. Do not yet claim any is wired.
6. **The choke point.** Is there one function every consequential call passes? Name it, or record that there is none.
7. **Untrusted ingress.** Where documents, email, retrieval results and tool output enter a prompt.
8. **Hub files.** The ten files with the most inbound references. These go into `hub_files` for parallel work.
9. **Existing instructions.** `AGENTS.md`, `CLAUDE.md`, rule files, hooks, skills, sub-agent definitions. Record each file's size in characters and lines and its longest line (`wc -c -l`): it is loaded in every session. Note anything in them the code contradicts. Copy out, word for word: the version-control policy, the rules that must not break, the definition of done, and the reporting style.
10. **Existing ADLC artefacts.** Frame briefs, decision records, manifests, gate records, golden sets, a readiness grid, a practice register - and where each lives. These locations go into the profile and replace this library's defaults.
11. **The repository's own tools.** Gate, ratchet, coverage, guard, evidence and eval scripts, and the CI jobs that run them. Name each with its command. Skills run these in preference to their own helpers.
12. **Hazards.** Commands that drop, wipe, overwrite or bill: tests that recreate a database, scripts that clear data, anything that starts paid compute or writes to a shared store. Each with the safe form.
13. **Legacy executors.** Any system this code wraps or replaces. If present, the path must be declared (**adlc-modernise**).

Then write the outputs, and finish by stating:

- what is `extracted`, `inferred` and `ambiguous`, as counts;
- the three things most worth a person's confirmation;
- which skill to run next: usually **adlc-wiring-audit**.

Large repository: map one top-level area per session, writing `.adlc/progress.md` between sessions. Do not summarise an area you did not open.

Go deeper: https://agentic-ai-dev-playbook.netlify.app/#profile
