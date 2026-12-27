# The go-live checklist

Every line points at evidence or says "not done" with an owner. A named person reads it and says go or no-go.

```markdown
# Go-live: <capability>, version <v>            Decision owner: <person>       Date: <date>

## Proven
- [ ] Every change in this release merged at gate 3 . <gate records; none waived>
- [ ] Full answer key run ........................... <N of M, runs for each case, date>
- [ ] Adversarial set run ........................... <result, open findings and owners>
- [ ] Wiring audit .................................. <controls on the request path, of those declared>
- [ ] Readiness audit and the autonomy rung ........ <grid code, the cap>

## Under load
- [ ] Load and cost test at peak .................... <volume, conversation length, date>
- [ ] Cost for each completed case at peak ......... <figure, against the budget>
- [ ] Behaviour at a rate limit ..................... <queue | shed | fail, as designed>

## Able to stop
- [ ] Stop control rehearsed ........................ <date, time taken, who - not the runbook's author>
- [ ] Rollback rehearsed ............................ <date, time taken, who - not the runbook's author>
- [ ] Degraded mode designed and tried ............. <what the people see>

## Ready for people
- [ ] Reviewers trained on real cases .............. <who confirmed, date>
- [ ] Route to report a wrong result, tested ....... <owner, test date>
- [ ] The capability's card published .............. <link, date>
- [ ] Duties from the intake screen met ............ <each duty, its owner>
- [ ] What is said outside matches the evidence .... <`claims.py check`, date; gaps and owners; or "nothing is said outside">

## Known
- [ ] List of what it is made of ................... <link, date>
- [ ] On-call owner and runbook ..................... <person, link>
- [ ] Success measure, baseline and review date .... <metric card>
- [ ] First review date ............................. <date>

## Decision
go | no-go, by <person>, on <date>. If no-go: what is missing, who owns it, by when.
```

## Reading it

- **Any "not done" under Proven or Able to stop is a no-go.** These are not negotiable on the day.
- A waived gate is not a passed gate. Say which it was.
- "Ready for people" lines are the ones most often ticked without evidence. Ask who confirmed, and when.
- A go with conditions is a no-go with a list. Record it that way.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#people
