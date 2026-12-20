# Maintaining the library

This file is for people. Nothing here is loaded by an agent, which is why the reasoning lives here and not in the skills.

## The shape of a skill

```
skills/adlc-<name>/
  SKILL.md          a router: scope, routes, procedure, rules. 100 lines at most
  references/*.md   templates, tables, checklists. Loaded only when a route matches. No limit
  scripts/*.py      anything that must be computed. Standard library only
```

**Why SKILL.md is thin.** The name and description are in every session. SKILL.md is in every session that selects the skill. A reference is paid for only by the request that needs it. Content moved one layer down stops being charged to sessions that never needed it. Treat growth past 100 lines as a signal to move content, not as a budget.

**Why what ships is instruction only.** Ask of each paragraph: would this change what the agent does next? If not, it was written for you, and it belongs here.

**Why scripts exist.** A schedule, a gate state or a level worked out by reasoning is plausible and sometimes wrong, silently. Extraction is the agent's job; computation is a program's.

## Conventions

1. **The description decides whether the skill is ever used.** Write it first. One sentence of purpose in a team member's words, then `Covers ...` with every literal a person might type: file names, commands, artefact names, codes. No paraphrase recovers `agent.yaml` or `ADLC1-`.
2. **Folder name equals `name`.** If they collide, rename the folder. Do not teach the check an exception.
3. **State the boundary and name the neighbour** in the first lines of each SKILL.md.
4. **Overlap is settled in the router**, in `skills/adlc/SKILL.md` under Precedence - not by adjusting two descriptions until one wins.
5. **The router holds no domain knowledge.** Only precedence, dependency order and the shared rules.
6. **State lives in `.adlc/`.** A skill reads it first and writes its output there.
7. **Every reference ends with the playbook link it is drawn from.** The playbook is the source of truth.
8. **No tool or vendor is required** beyond Python's standard library.

## Adding a skill

1. Copy `skills/_template/` to `skills/adlc-<name>/` and rename `SKILL.md.template` to `SKILL.md`.
2. Write the description. Then the routes. Then the references.
3. `python3 tools/check_library.py`. It names everything structural that is missing, including the three touchpoints: `index.json`, the README table, and the router's dependency order.
4. Add at least three must-select and two near-miss prompts to `tests/routing-cases.json`.
5. Bump `VERSION`, `index.json` and add a `CHANGELOG.md` heading. New skill: minor. Anything else: patch.
6. `python3 tools/package.py`.

### What adding a skill does not require

- **A precedence rule in the router.** Only when the new scope genuinely overlaps an existing one and neither description can settle it.
- **A new script.** Only when something must be computed.
- **A mention in the team guide beyond the table row.**

## What the check cannot see

`check_library.py` proves structure: front matter, names, references that exist, no orphan files, the index and folders agreeing in both directions, scripts that compile, no credential-shaped strings, versions that match.

It cannot tell whether the right skill is chosen for a real request. That rests on description quality. So:

- `tests/routing-cases.json` holds prompts that must select each skill and near misses that must not. Run them in your harness in a fresh session, several times each, whenever a description or the router changes. Record selection rate; one pass in three is not a pass.
- A description edit that moves either set is reviewed like a regression.

## Control or scaffold

Tag each rule you add. A **control** bounds what the agent may do (binding gates stay with a person; never weaken a check). A **scaffold** compensates for what a model could not do when the rule was written (a width cap of 3, a 100-line ceiling, re-reading a draft once). On a model change, re-test scaffolds one at a time against the routing cases and your own task suite; retire the ones that no longer earn their place. Controls are not in that experiment.

## Tailoring to a codebase

Keep the generic skills generic. Put what is specific to a repository in that repository's `.adlc/profile.md` and `.adlc/code-map.md`, which every skill reads first. Add a repository-specific skill only for a procedure that recurs and that the profile cannot express.

The same applies to a house skill that mixes method with branding: take the method into a neutral skill, turn every organisation-specific value into a `House style` field in the profile, and leave the template, artwork and colours in the house skill.

When a repository does something better than the library, harvest it: generalise it (remove names and paths, keep the rule and its reason), put the rule in the skill that owns it and the reason here, and record the source in `ADOPTION.md`. Starter profiles live in `profiles/`; they are a snapshot and the onboarding skill corrects them.

The profile may tighten a library rule and may redirect a location or a tool. It may not loosen a rule in the router. If a repository needs a rule loosened, that is a change to the library, reviewed here.
