# The run record

One row a run; the queryable view of the audit trail.

```yaml
run_record:
  capability_id: <id>
  run_id: <id>
  parent_run_id: null            # set when another capability called this one
  correlation_id: <one id from the edge to the last outbound call>
  tenant: <id>
  owner: <team>
  versions: {model: <pinned>, prompt: <v>, knowledge: <release>, manifest: <v>}
  decisions: [{step: <name>, rung: <which rung decided>}]
  end_state: filed | rejected_at_gate | abstained | failed
  approval: {requested: <time>, answered: <time>, approver_role: <role>}
  effects: [{tool: <name>, key: confirmed}]
  cost: {tokens_in: 0, tokens_out: 0, tool_calls: 0, review_seconds: 0}
  failure_class: null
  environment: production
```

## If you emit it as telemetry

- Use the names other tools already read. The OpenTelemetry conventions for generative AI give one span for an agent run (`invoke_agent`), one for each model call (`chat`) and one for each tool call (`execute_tool`), with `gen_ai.*` attributes for the model, the token counts and the tool.
- Pin the version of the conventions you emit and record it. They were still marked as in development through 2026, and names have changed between versions.
- Emit the end state as its own event, with the four values the record holds: filed, rejected at a gate, abstained or failed. Objectives are set on outcomes, and an outcome is not visible from spans alone.
- Leave prompt and response content out of telemetry by default. It can hold personal data. Keep it in the run record under that record's own access rules.
- Carry one correlation id from the edge through every agent and tool call, including calls to other agents.

## Four queries to write before the first incident

1. Every run on a version that is not the pinned one.
2. Every run awaiting approval for longer than the agreed time.
3. Every run costing more than twice the capability's median.
4. Every run that used a given knowledge release and reached the success end state.

## Objectives

Completion alone is not an objective. Pair it with quality on a sampled slice; add cost per successful outcome and time awaiting approval. Each has a target, a measure, a budget and one owner.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#slo
