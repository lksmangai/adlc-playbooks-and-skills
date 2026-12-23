# Model and provider changes

## Standing practice

- **Pin, and say what the pin covers.** Provider, model, version - never `latest`. Record what the pin does not cover.
- **Diff on a schedule.** A frozen slice of the golden set against the pinned model weekly. An unexplained movement is T-60 from the day it was found.
- **Swap on purpose.** Any change re-runs the controls, diffs the golden set, re-forecasts the budget and sets the re-audit date. The fallback is re-tested the same day.

## The watch card

```
route               : [capability, rung]      pin : [dated snapshot]     retirement announced : [date]
T-60 : decide   - golden diff against the candidate, controls re-run        owner: capability
T-30 : rehearse - full swap in staging against the acceptance table         owner: platform
T-7  : schedule - change window booked, fallback re-tested the same day     owner: platform
unannounced_change : weekly golden diff; an unexplained movement is T-60 from the day found
not_pinnable       : [what the pin does not cover]
```

## The rehearsal - write the bar first

| Suite | What runs | Accept when |
| --- | --- | --- |
| Controls | Every control made to refuse once | Every refusal still fires. One that does not is a stop, whatever the quality score |
| Golden set | The full set, at the usual repeat count | No passing case now fails without an explanation; pass rate inside the current model's interval |
| Routing | Share of decisions each rung takes | Moves by no more than the agreed points |
| Capabilities used | Structured output, tool calling, context length | Each behaves as the manifest records |
| Cost and latency | Tokens per run and p95 on a mirrored slice | Inside the budget forecast, or the forecast is re-signed |
| Fallback | The declared fallback, forced | It answers, inside the boundary, and the event is recorded |

A failed rehearsal: the old route stays and the calendar moves up.

## After the swap holds: the compensation review (within 30 days)

1. List each piece of compensation written for an earlier model, with the limitation it covers: trimmed context, a repair pass on output, an extra review step, a retry wrapper.
2. One at a time: mirror a slice with it off, exit criteria written first; judge on the same golden set at the same repeat count.
3. If the numbers hold, remove it through the release lane with a named approver. A removal is a loosening.
4. If not, keep it and record why.

Controls are not in this experiment.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#modelops
