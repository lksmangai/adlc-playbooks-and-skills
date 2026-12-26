# Tests the rules ask for: disclosure, marking, fairness, prohibited uses

Use when a capability talks to people, produces synthetic media or affects a decision about a person. Each obligation is a behaviour on an output path, so each is a test. Which rules apply, and from when, is for the organisation's own counsel; the playbook section linked below says what was in force when it was last checked.

Each test is a control like any other: seen to fail once with the control removed, then left running.

| What is tested | The test, and the failure it must produce |
| --- | --- |
| Prohibited-practice screen | Submit at intake a use whose purpose is a prohibited practice. Intake refuses to register it, and nothing deploys without a registration. Keep one known-prohibited case in the suite |
| AI interaction disclosure | Open a new session on every channel served, voice included. The disclosure is shown before the first model output. Assert on what was rendered, not on a setting |
| Machine-readable marking | Generate an image, audio clip, video or document and send it through the real export path: compression, re-encoding, conversion. The mark is still present at the far end. A mark your own pipeline strips fails |
| Visible labels on synthetic media | Produce synthetic audio or visual content. A visible label is present and persists through the export path |
| Disparity on a stratified set | For an agent that affects decisions, score a set stratified by the groups that matter. Report per-group rates and the disparity with every release. Two thresholds declared in advance: one opens a review, one blocks the release |
| Proxy-variable probe | Hold the protected attribute fixed and vary its likely proxies: postcode, name, language, school. A decision that flips is a finding even when the aggregate looks fine |
| Lawful basis for the test data | Protected attributes are held only under a documented basis for bias testing, access-restricted, and absent from every other fixture |
| Accessibility of the agent's own surfaces | The disclosure is announced by a screen reader. The trace and the approval screen work from the keyboard |

## Reading the numbers

- State the count beside every rate. A difference between groups resting on fewer than about thirty cases in a group is not a finding; pool or collect more before comparing.
- Declare the thresholds before the run. One number adjusted afterwards is not a threshold.
- A fairness suite that leaks the data it exists to protect has caused the incident it was meant to prevent.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#obligationtests
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#suiteowes
