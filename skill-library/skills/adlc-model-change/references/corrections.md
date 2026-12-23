# Learning from corrections without touching the weights

Every time a reviewer changes an agent's answer, the organisation has paid for a labelled example. Most systems throw it away. Capturing it is the cheapest improvement available, and it needs no training run.

## The loop

| Step | What is kept or done |
| --- | --- |
| **Capture** | At the moment of the edit: the original prediction, the corrected values, the field-level difference, the confidence, the source, and the business context (which counterparty, which system, which document type) |
| **Triage** | A person approves or rejects each correction before it teaches anything. A reviewer's slip is not a lesson; a correction from untrusted input is not one either |
| **Snapshot** | Approved corrections become a dated, versioned dataset |
| **Compile** | Into something a person can read: a value map, a fill for a missing field, a pattern to strip - each with its support (how many examples) and confidence |
| **Evaluate** | Against the captured examples and the frozen eval set: metrics before and after, per slice. A rule that helps one slice and harms another is not promoted |
| **Replay** | The one service that makes model calls applies the active version to raw output. Each adjustment is recorded on the decision log with the version that made it |
| **Roll back** | Retire the version. Replay stops at once; history and metrics stay |

## Two properties to hold on to

- **Attribution.** Any output can be traced to the correction that shaped it, through the version recorded beside the adjustment.
- **Reversibility.** Nothing about the agent's own configuration changes when it learns. So "what the agent is" and "what it has been taught" never drift apart, and removing a lesson is not a deployment.

## Rules

- Raise confidence only for the fields a person has actually taught, and by a stated rule - never across the whole answer.
- A learned version is a release: it has a version, a gate, a record and a rollback, and it goes through the promotion gate like a model change.
- Keep the capture, triage, replay and rollback machinery separate from how the lesson is compiled. Then swapping rule compilation for fine-tuning later changes one step.
- If what is called "training" compiles rules, say so wherever it is described. Do not call it fine-tuning.
- Count corrections per field and per source. A field corrected the same way fifty times is a defect upstream, not a lesson.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#corrections
