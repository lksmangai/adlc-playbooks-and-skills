# What onboarding writes

## `.adlc/profile.md` - short; read at the start of every session

```
# Profile - [repository] - mapped [date] at [sha]
Stack        : [languages, frameworks, versions - from the manifests]
Commands     : build: ...   test: ...   lint: ...   run: ...
Layout       : src/agents (agents)  src/controls (controls)  src/adapters (systems of record)  prompts/  tests/
Controls dir : [path]     Adapters dir : [path]     Gateway module : [path or "none found"]
Choke point  : [path:line or "none found"]
Manifests    : [n] agents, [m] with a manifest
Path         : greenfield | O | M | R | undeclared
Rung / level : [declared rung] / [audited level, date, or "not audited"]

## Locations (replace this library's defaults)
Decision records : [dir, naming rule, append-only?]     Manifests : [glob, schema version]
Specs            : [dir]      Decision log : [file]      Registers : [practice register, control catalogue, agent register]

## Own tools (run these, not the library helpers)
Wiring coverage : [command]     Change guard : [command | none]     Ratchets : [script -> baseline, writer command]
Eval / gating   : [command]     Evidence     : [command]            Hook     : [path | none]

## Policy
Commits       : never | on request | allowed          Push : never | on request
Authorship    : [as the instruction file says, quoted]
Report style  : [as the instruction file says: audience, plain words, answer first]

## Guard
Protected paths : [globs]       Code owner : [who clears a finding]

## House style (documents and decks; leave blank where none)
Organisation    : [name as written in documents]      Partners : [names]
Numbering       : [scheme for requirements documents, design documents, policies, records]
Templates       : [path or skill for each document type]   Builders : [script or skill]
Identifiers     : [requirement prefixes in use]            Mandatory conditions : [the standing data-protection and tenancy conditions]
Domain          : [the regulatory domain requirements are reviewed against]
Wording         : [spelling, date format, reference style, defined terms]
Theme           : [palette, font, logo files, footer text]  Classification : [footer wording]

## Layers (optional; read after this file, in this order)
[path] - [what it adds: a client's or regulator's conditions, a runtime's limits]      e.g. .adlc/profile.compliance.md, .adlc/profile.runtime.md

## Hazards
- [command] - [what it destroys or bills] - safe form: [command]

## Rules that must not break
- [rule] - guarded by [test id | "no test"]

## Done means
- [each check with its command, from the instruction file]

Conventions  : [five lines at most, each seen in the code, with one path:line example]
Do not touch : [generated code, vendored code]
Instruction file : [path, chars, lines, longest line, measured on date]
```

Keep it under 110 lines. It is paid for by every session. A rule that must not break and has no guarding test is a finding: list it.

Layers keep one profile from filling with conditions that apply to one client, one regulator or one runtime. Each layer is a file of the same shape holding only what differs. A layer may tighten what the base says and may never loosen it; where two layers disagree the stricter one holds, and the report says which layer a rule came from. A rule that only one deployment needs goes in a layer, never as an "if" inside a skill.

## `.adlc/code-map.md` - by area; loaded a section at a time

Per area: purpose; key modules with one line each; what it imports and what imports it; its tests; entries marked.

```
## adapters/policy  [extracted]
- adapters/policy/client.py:20 PolicyClient - writes to the policy system  [extracted]
  - file()  :142  mutates; idempotency key built at :139  [extracted]
  - appears to be the only writer of filings  [inferred 0.7]
- called from agents/renewal/steps.py:88  [extracted]
- nightly reconcile job: could not find its trigger  [ambiguous]
```

## `.adlc/inventory.md` - the registers

Tables for: agents; side effects (tool, reversible, key, approval on path); systems of record; controls (defined at, call sites: not yet counted); untrusted ingress points; hub files; credential files present (names only).

## A proposed instruction file

Show it; write it only on approval. Where one already exists, do not replace it: propose a split instead when it is large. The always-loaded file keeps the commands, the non-negotiables and an index; history, dated counts and per-area detail move to files loaded on demand, with every count still printed by its command. Under 200 lines: the commands, the layout in a few lines, the conventions that matter, the mistakes to avoid, and "state lives in `.adlc/`; start from `.adlc/profile.md`". Anything that must hold goes in a hook or a check, with the instruction beside it as explanation.

## Keeping it true

- A reviewer correcting the same thing twice: put it in the instruction file.
- A review finding that cites something the map says wrongly: fix the map in the same change.
- Re-run the counts by their recorded commands each release. A count that cannot be reproduced is removed.
- Re-map an area when its directory layout changes.

## One request, end to end

Add to the code map one real request traced from where it enters to where it has an effect: each hop as `path:line`, each control it passes, and each place it leaves the perimeter. Mark every hop extracted or inferred. A map of folders says where things are; a traced request says what actually runs, and it is the list of entry points the wiring audit needs.

Then use the map. In later sessions read `.adlc/code-map.md` before opening source files, and open only what the map points at. Re-reading the tree to rediscover what the map already says is the largest avoidable cost in a long session. When the map is wrong, correct it in the same change.

## Real, simulated, or not connected

In the inventory, mark every component with one of four states, from the code and not from the description:

| State | Means | Evidence |
| --- | --- | --- |
| Real | Does what it says against the real thing | A call site and a test that exercises it |
| Simulated | A stand-in behind the real interface, by design | Where it is selected, and what selects the real one |
| Built, not connected | Runs end to end but lacks a credential, a registration or an agreement | What is missing, named |
| Known limit | Works within a stated bound | The bound, and the production path |

A stand-in must say it is one wherever its output appears. A message that was not delivered is recorded as captured, never as sent. A status of "connected" is computed from what is configured, and names what is missing when it is false. Where a document describes the system, check that it carries the same four-way split; a description that lists only the first column is the finding.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#profile
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/#hazards
