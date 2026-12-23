# Failures only agentic systems have

| Failure | What it looks like | How to find it |
| --- | --- | --- |
| Plausible wrong answer | A well-formed, confident result that is wrong, surfacing three steps later under another component's name | Walk forward from the first step; check each output against its schema *and* its source |
| Silent tool failure | A tool error or timeout returned as an empty result; the agent reasons from "nothing found" | In the trace, compare tool status with what the next step was told |
| Path divergence | The same input takes a different route on a second run, so it will not reproduce | Re-run the input several times with a pinned decode; compare paths, not answers |
| Stale premise | A write refused, or wrong, because the record changed while the run waited | Compare the revision read with the revision at write. Never retry the write: re-read and replan |
| Context loss | A constraint from early in the run is absent after compaction | Check context resets for the run; constraints must be re-injected from a store, not recalled |
| Loop | Steps or spend climbing with no progress | The budget ceiling should have fired. If it did not, that is the bug |

## Do not

- Retry a provider or policy refusal as if it were transient.
- Treat a fallback that fired as a success without recording that it was a fallback.
- Debug from a summary of the run. Use the trace.
- Change the prompt to fix what is a missing code gate.

## When several agents are involved

A study of failed runs across several multi-agent frameworks (the MAST taxonomy) found fourteen ways they fail, in three groups. Use the groups to decide where to look first.

| Group | The run shows | Look at |
| --- | --- | --- |
| The design let it happen | An agent ignores its task or its role. A step repeats. Earlier conversation is lost. Nothing knows when to stop | The brief each agent was given, the stop condition, what was carried between steps |
| The agents did not line up | One agent starts again from nothing. One does not ask when it should. The work drifts off the task. One holds back what another needed, or ignores what it was told. What an agent said it would do and what it did differ | The hand-offs: what was sent, what was received, what the receiver did next |
| Nothing checked the result | The run ended early. The result was not verified, or only in part. The check itself was wrong | The verifier: what it read, and whether it could have failed (**adlc-control-test**) |

- Find the first step that went wrong, not the step that reported the failure. In a chain they are rarely the same.
- Most of these are not fixed by a better prompt for one agent. They are fixed in the structure: who hands what to whom, and who checks.
- Before adding an agent to fix a failure, ask whether one agent with a check would do. More agents add more hand-offs.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#hypothesis
