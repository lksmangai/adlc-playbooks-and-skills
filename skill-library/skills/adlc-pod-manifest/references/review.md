# Reviewing a manifest

Report each finding as `file:line - finding - severity` (severity per **adlc-code-review**).

## Blocking

- `schema_version` missing.
- `owner` empty, a team alias, or a placeholder.
- `model.version` is `latest` or unpinned; `prompt_version` or `golden_set_version` unpinned.
- A literal threshold where a configuration reference belongs.
- A tool the code calls that the manifest does not declare, or the reverse.
- A side effect with no `reversible`, no `tier`, or no `idempotency_key`.
- An idempotency key containing a run id, a timestamp or a random value. The five slots are tenant : operation : entity : occurrence : key-version.
- An irreversible, financial, binding or externally sent effect at any tier other than `approve`, from A2 upward.
- `autonomy.tier` not equal to the highest `side_effects[].tier`.
- `system_a_level` above the readiness level (check with **adlc-readiness-audit**).
- `gates.on_timeout` anything but `deny`.
- `accepts_tainted: true` on a Pod with a write side effect.
- A failure class mapped to a retry for `policy_refusal`, `provider_refusal`, `stale_premise` (the write) or `unclassified`.
- An A1 manifest that declares a side effect.
- A deterministic Pod that names a model or prompt version, or a Pod with a model call that says `unset`.
- An untrusted input with no statement of what it arrives as, or a converter that is not pinned.
- An empty `tools` or `side_effects` with no traced evidence, when the code reaches a governed tool.

## Should fix

- `budget` absent on a Pod that makes no model call (state 0 explicitly).
- `untrusted_inputs` empty on a Pod that reads documents, email, OCR or retrieval results.
- `eval.runs` of 1.
- No `tenant_scope`.
- A Pod that reads untrusted input, reaches sensitive data and has a write side effect, with no approval on the write. All three in one run means it does not act alone (**adlc-security-review**, the rule of two).

## Then ask

For each declared control: where is it enforced? If you cannot find the call site, hand off to **adlc-wiring-audit**. A manifest is a declaration; this review does not show that anything runs.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#pod
