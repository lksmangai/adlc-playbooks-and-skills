# A waiver, and evidence that stays put

## The one way round an open gate

A lock that can be skipped with a flag has an override nobody named and nothing logged. The override is a record, or it is a hole.

```
python3 scripts/gate.py waive <gate> --by "<person>" --reason "<why now>" --measure "<what reduces the risk meanwhile>" --until YYYY-MM-DD
```

| A waiver carries | Why |
| --- | --- |
| The control or gate | One waiver, one gate. Never "all checks" |
| The reason | What makes waiting worse than proceeding |
| A compensating measure | What stands in for the control until it closes: a manual review, a lower rung, a narrower population |
| A close date | After it the gate reads as open again, with no further action by anyone |
| The accountable owner's name | A person who can be asked. Never a team, a role or an agent. The script refuses placeholders and role words ("Team Lead", "QA"); it cannot tell a real name from a plausible one, so the name is checked by whoever reads the record |

Rules:

- A waiver is a person's decision. An agent prepares the command and shows it; it never runs `waive` on its own judgement, attended or not.
- Some gates are decided, never waived: an autonomy change, a must-not-happen test, a control that has never been seen to refuse. List them, one per line, in `.adlc/no-waiver`; the script refuses them.
- A waived gate lets the next stage start, and the stage says so in its report. `gate.py check` prints who, until when and the measure.
- A waiver that is renewed is a finding. Two renewals mean the gate is wrong or the work is not being done: take it to the person who owns the gate.
- Nobody waives a control on their own work. The person who signs is not the person who built or tested the thing. The script cannot check this: ask, and record who built it beside the waiver.
- A waiver is closed with evidence that the control is now in place. Its date passing closes nothing: the gate reads as open again.
- Count them. Open waivers and their age are reported beside the gates (see **adlc-measure**).

## Evidence that stays put

`gate.py set` stores a SHA-256 of the evidence when `--evidence` is a file. Later:

```
python3 scripts/gate.py verify            # exit 2 when any evidence file changed or is gone since its decision
```

- A changed file is not proof of anything improper. It is a reason to ask what the decision was made on.
- Evidence that is a link or a ticket number has no digest. Prefer a file in the repository, or a link that carries its own version.
- This is a digest, not a signature: it shows that something changed, not who changed it. Where the release pipeline signs artefacts, record that signature's reference as the evidence instead.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#wirecov
