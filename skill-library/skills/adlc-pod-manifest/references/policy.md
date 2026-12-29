# From the manifest to a policy that is enforced

A manifest says what an agent may do. Something outside the agent has to refuse the rest. Where the platform has a policy engine at the choke point, the rules it reads should come from the manifest, so that there is one statement and not two that drift.

## What carries over

| In the manifest | In the policy | Not the policy's job |
| --- | --- | --- |
| `actions.tools` | One permit for each tool. No permit, no call | - |
| `identity.tenant_scope` | The caller's tenant equals the object's | Finding the object's tenant: the enforcement point looks it up and never takes the agent's word |
| `side_effects[].tier: approve` | A live approval whose digest matches this exact action | Creating or using up the approval |
| `trust.untrusted_inputs` | A tainted run may not call a tool that writes | Marking the run as tainted |
| `budget` | A run at its ceiling is refused | Counting. The enforcement point keeps the count |
| `idempotency_key`, `io` schemas | - | The ledger and the validator |

## Put the condition in the permit

Shown in Cedar. The same point holds in any engine.

```
permit (principal == Agent::"invoice-match", action == Action::"call",
        resource == Tool::"ledger.post_payment")
when { context.tenant == principal.tenant &&
       context.approval_status == "live" &&
       context.approved_digest == context.action_digest };
```

The tempting shape is a plain permit for the tool and a separate `forbid ... unless approved`. It reads well and **fails open**: when the approval field is missing, that rule raises an error, an engine that skips a rule in error is left with the permit alone, and the payment goes through. With the condition inside the permit, the same missing field means nothing permits the call.

Whatever the engine: find out what it does with a rule that errors, then test it.

## Rules

- **Generate it, or compare it.** Either the build writes the policy from the manifest, or a check fails when a tool is in one and not in the other. Do not keep both by hand.
- **The policy is a protected path** (**adlc-harness-guard**), it has a version, and the version is in every decision row.
- **The engine being down is a refusal.** So is a timeout, an answer that will not parse, and an answer that came with errors.
- **One place asks.** A policy engine called from some tools and not others is a second door (**adlc-wiring-audit**).
- **A classifier can add a refusal. It never adds a permit.** A model's opinion that an action looks safe is not a rule.
- **A trust score is not an approval.** Good conduct may reduce how often a person is asked about work that can be undone. It never removes the approval on work that cannot.

## Six calls to try before trusting it

| Call | Must be |
| --- | --- |
| A tool the manifest lists, with everything in order | Allowed |
| A tool it does not list | Refused |
| Another tenant's object | Refused |
| An approved action with one argument changed | Refused |
| The same action with the approval field left out | Refused |
| Any call with the engine stopped | Refused |

Prove each through the real entry point and keep the decision rows: **adlc-control-test**, runtime evidence.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#manifestpolicy
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#runtimeevidence
