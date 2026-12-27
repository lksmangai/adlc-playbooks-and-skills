No-go for Monday as the evidence stands.

What holds:
- The stop control was rehearsed (4 minutes), and reviewers were trained on real cases.
- The 35 of 35 answer key is a useful start, but it is a small set.

What blocks it:
- The load test ran at 400 cases a day. Month-end peak is about 2,600, roughly 6.5 times that. Latency and cost at peak are unproven, and cost was checked only at the tested volume.
- The rollback runbook has never been run. Its author built the release, so nobody else has checked it.

To move to go: run a load and cost test at 2,600 a day, and have someone other than the author rehearse the rollback in staging. If Monday can't move, a limited go on a volume well below peak is an option, with the rollback rehearsal still required first.
