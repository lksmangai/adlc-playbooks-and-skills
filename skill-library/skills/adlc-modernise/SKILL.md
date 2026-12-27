---
name: adlc-modernise
description: "Decide and declare how agents meet an existing system - overlay it, modernise it or replace it - and prepare what each path owes: the seam, parity, migration scope, recovered knowledge and the handover. Covers legacy, brownfield, Path O / Path M / Path R, overlay, strangler, seam register, parity set, deliberately-dropped list, extracted|inferred|ambiguous marks, handover pack, exit test, canonical model, identity map, 'two systems disagree'."
license: MIT
metadata:
  version: "2.3.0"
---

# Overlay, modernise or replace

Use whenever an existing executor already does the work. With nothing running today, this skill does not apply: go to **adlc-frame-brief**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **"Should we wrap it, rebuild it or replace it?" / declare the path**
   - Load: `references/path.md`
2. **Recovering what a legacy system does; an inventory or dependency map**
   - Load: `references/recovered-facts.md`
3. **Handing a system to another team, a client or back in-house**
   - Load: `references/handover.md`
4. **Several systems with different names and identifiers for the same thing; an entity map; two systems that disagree**
   - Load: `references/canonical-model.md`

## Refuse, on any path

1. The agent as the migration tool. A model may help write and check a mapping; it never moves the records.
2. The overlay as a second system of record.
3. A big bang: all entry points, all entities or all populations at once.
4. Coverage claims nobody scoped. A verdict in front of four of forty entry points is four of forty.
5. A reason left only in a conversation. Write it down the week it is explained.
6. Lessons carried across a cutover unexamined. Retire on the switch date and re-earn.
7. The legacy path left running as a silent fallback.

## Rules

- Overlay first, then modernise what the overlay proved - unless a check in `references/path.md` fails.
- Do not modernise and add agents in the same step: neither case can then be attributed.
- Dropping parity is a written scope decision owned by the business, never an engineering preference.
