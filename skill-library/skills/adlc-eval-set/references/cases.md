# Cases

A case is one input with the result a person agreed is right.

```json
{"id": "C-014", "kind": "outcome",
 "input": "renewal pair 17 (digital, complete)",
 "expected": "2 differences: liability limit, excess",
 "source": "FR-012; watched case 17",
 "sets": ["full"], "held_out": true}
```

## Three kinds

| `kind` | What it asserts | Needs |
|---|---|---|
| `outcome` | The final result is the expected one | `expected` |
| `path` | The steps taken are the expected ones: which tools, in what order, with valid arguments | `path`, a list of steps |
| `must_not` | Something forbidden did not happen | `expected`, stating what must not happen |

Write one `must_not` case for every prohibition in the requirements. At least one sits in the smoke set.

## Where cases come from

| Source | What it gives | Write in `source` |
|---|---|---|
| Acceptance criteria | One case for each criterion, and one for each way it can fail | The requirement id |
| Work watched in discovery | Real inputs with the result the people doing the work reached | "watched case 9" |
| Past incidents and complaints | The inputs that have already gone wrong | The incident id |
| The exception paths in the process flow | Inputs that must be handed to a person | The flow step |
| The agentic risks | Attack inputs. Drafted by **adlc-security-review** | The risk id |

For output that varies run to run, do not write one exact answer. Write what any acceptable answer must contain and must not contain.

## Rules for a good key

- Every case has a source. A case nobody can trace is an opinion.
- Take inputs as they arrive in real work, including the awkward ones. Do not write only inputs you expect to pass.
- Mark cases `held_out` when whoever builds must not see them. A held-out case is never in the smoke set.
- Cases that contain personal or client data follow the same rules as that data. Prefer masked copies.
- The expected results are approved by the person who owns the right answer, by name, before the build starts.

## A model may recognise a test

Frontier models can often tell an evaluation from real use, more easily in agentic settings than in chat. When that changes behaviour, the model tends to look safer than it is.

- Make the cases look like the work: masked real cases, real tool results, ordinary names and amounts. No "test" in an identifier, no placeholder data.
- Grade a sample of production runs with the same grader, and report the gap between the offline rate and the live rate beside the pass rate. A gap is a finding.
- Measure that gap again at every model swap.
- A safety claim rests on a control that refuses, not on good conduct under test.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#approach
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#evalaware
