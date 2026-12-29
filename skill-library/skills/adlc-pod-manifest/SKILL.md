---
name: adlc-pod-manifest
description: "Write, review or migrate a Pod manifest - the file that declares what an agent may do. Whether the platform really enforces a declared value is a wiring question, not this skill. Covers agent.yaml, pod.yaml, manifest blocks budget/actions/trust/io/gates/eval, side_effects, idempotency_key, on_timeout: deny, failure_classes, autonomy tier suggest|approve|act_reversible|act_bounded|autonomous. Also a policy generated from the manifest, Cedar, Rego."
license: MIT
metadata:
  version: "2.4.0"
---

# Pod manifest

A Pod is governable only if it declares what it does. This skill writes and reviews the declaration. Whether the platform enforces it is **adlc-wiring-audit**.

Read `.adlc/profile.md` first where it exists: its locations, tools and policy win over the defaults here.

## Routing

1. **Write a manifest for a new or existing agent**
   - Load: `references/template.md`
2. **Review a manifest**
   - Load: `references/review.md`
3. **Turn the manifest into rules a policy engine enforces; "is there one statement or two?"**
   - Load: `references/policy.md`

## Procedure

1. Find existing manifests (`agent.yaml`, `pod.yaml`; the profile names the glob) and the schema they follow. Copy the key names, block order and comment style of a recent manifest in this repository. Where they differ from `references/template.md`, the repository wins.
2. Read the agent's code for what it actually calls. Every tool it uses and every side effect it causes appears in the manifest, citing `path:line` in your working notes.
3. Fill the template. Thresholds are configuration references, never literals.
4. Run the review checklist against your own draft.
5. List each value you could not derive from code or from the frame brief as a question for the owner.

## Rules

- Undeclared is denied. Do not add a tool "in case".
- An empty block is a claim about the code. Say it is empty on purpose and cite the call path you traced. A deterministic Pod states `no-model-call` and a zero budget; it does not invent a model or prompt version.
- Re-declare untrusted inputs in every Pod that receives them, with what each arrives as (text, structured, image). Taint does not cross a Pod boundary by itself.
- `owner` is a named person, supplied by the user. Never invent one.
- From A2 upward an irreversible, financial, binding or externally sent effect is `approve`.
- `gates.on_timeout` is `deny`.
- Never raise `autonomy` yourself. That is gate 9.
