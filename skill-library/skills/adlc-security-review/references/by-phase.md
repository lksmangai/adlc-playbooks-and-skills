# What security owes at each phase

Security is not a stage near the end. Something is owed at every phase, and each item is cheaper in its own phase than in any later one.

| Phase | What is owed | Evidence |
|---|---|---|
| Decide | The intake screen answered. What data is touched and whose it is | The discovery record |
| Specify | Rules for personal and confidential data. Who may see what. Every prohibition written as a requirement | Requirement ids, each with a must-not-happen case |
| Design | The threat model. Least privilege in the manifest. One governed way out. The stop control designed | The threat model, the manifest, the decision record |
| Build | Secret scan, dependency allow-list, guard on protected paths. No credential in a prompt or a log | The pipeline's verdicts |
| Prove | A test for each risk that applies. The wiring audit. A red-team exercise for higher autonomy | The adversarial set's results, the audit's counts |
| Release | The stop control rehearsed, with the date. Go or no-go by name | The rehearsal record |
| Operate | Monitors for injection and for behaviour that widens. Access reviewed. Keys rotated | Alerts with owners, the access review |

## Least privilege, concretely

- The agent holds its own identity, not a person's and not a shared service account.
- Each tool is allowed by name. Anything not listed is denied.
- Read and write are separate grants. A capability that only reads cannot write.
- A grant that is not used in a review period is removed.
- An action that cannot be undone needs an approval the agent cannot give itself.

## The stop control

One switch that stops the capability acting, which works when the capability itself is misbehaving. It is designed before build, tested before the gate and rehearsed on a calendar. Record who may use it and how long it took in the last rehearsal.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#strips
