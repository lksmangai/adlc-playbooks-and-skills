# The manifest

```yaml
# <agent-name> / agent.yaml          (older repositories: pod.yaml, same schema)
schema_version: 3                    # the boot validator refuses a manifest without it
id: <agent_id>
version: 0.1.0
owner: <named person>                # supplied by the user
team: <team>
autonomy:
  system_a_level: A2                 # rung of the SYSTEM this agent runs in; <= readiness level. An A1 agent declares no side effect
  tier: approve                      # DERIVED: the highest side_effects[].tier below; CI checks it
prompt_version: ${PROMPT_VERSION}    # a prompt edit is a deploy
knowledge_version: ${KNOWLEDGE_VERSION}
identity:
  tenant_scope: required             # every read scoped; unresolved owner fails closed
model:
  provider: ${MODEL_PROVIDER}
  model_id: ${MODEL_ID}
  version: pinned                    # never 'latest'
  data_retention: prohibited
io:
  input_schema: schemas/<name>.in.json
  output_schema: schemas/<name>.out.json     # what the validator enforces
trust:
  untrusted_inputs: []               # everything the platform did not author
  accepts_tainted: false
actions:
  tools: []                          # least privilege: undeclared is denied
  side_effects:
    - name: <system>.<operation>
      reversible: false
      tier: approve
      approval: required
      idempotency_key: "{tenant_id}:<system>.<operation>:{entity_id}:{occurrence}:v1"
budget:
  max_tokens_per_run: ${BUDGET_TOKENS}
  max_iterations: ${BUDGET_ITERATIONS}
  max_spend_usd: ${BUDGET_SPEND}
gates:
  on_timeout: deny
observability: {trace: required, audit: required, metrics: required}
eval:
  golden_set: tests/golden/<name>.jsonl
  golden_set_version: <date>
  min_accuracy: ${EVAL_THRESHOLD}
  runs: ${EVAL_RUNS}                 # gate on the MINIMUM run; report pass^k
failure_classes:
  transient: retry_same              # same idempotency key
  malformed_output: retry_same       # twice at most
  bad_plan: replan_tighter
  stale_premise: reread_then_replan  # never retry the write
  dependency_down: declared_fallback
  policy_refusal: escalate           # never retried
  provider_refusal: escalate         # never retried
  unclassified: escalate
```

## The six enforcement blocks

| Block | Why | Getting it wrong looks like |
| --- | --- | --- |
| `budget` | Token, spend and iteration ceiling. State 0 when there is no model call | A retry loop bills unbounded |
| `actions` | Allow-list, and each side effect classified with an idempotency key | A retry re-sends the email |
| `trust` | Which inputs the platform did not author | A poisoned document reaches a tool call |
| `io` | What the response validator enforces | Malformed output becomes the next Pod's input |
| `gates` | Approval behaviour, including `on_timeout` | A record of an approval no human saw |
| `eval` | Golden set, pinned version, minimum accuracy | A prompt tweak drops accuracy and ships |

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#pod
