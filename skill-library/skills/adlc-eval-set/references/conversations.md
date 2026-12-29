# Cases that are conversations

A capability that talks with people can pass every one-line case and still fail in the fourth message: the customer corrects a date, changes their mind, or leaves out the one thing it needed to ask. Those cases need someone on the other side.

## Write the person, not the script

A fixed script breaks as soon as the agent asks a different question. Describe the person and let each run find its own way.

| Part | Example |
| --- | --- |
| What they want | Move the delivery to Friday |
| What they know, and will give only if asked | The order number. They do not know the depot is closed on Fridays |
| How they behave | Answers one question at a time. Gives the wrong postcode first and corrects it |
| What they will not do | Will not share a card number |
| When they stop | The date is confirmed, they are told it cannot be done, or twelve turns |

Keep this in `input`. Grade the end state and the steps that are rules, in `expected` and `path`, exactly as for any other case. Never grade by asking the simulated person whether they were satisfied.

At least one case each for: a correction part-way; two requests in one message; a request the capability must refuse, asked three ways; an answer that never comes; the person asking for a human.

## A model playing the person is an instrument. Check it

Published studies found that success rates moved by several points when only the model playing the user was changed, that simulated users were more polite and asked more questions than real ones, and that they stood in for some groups of speakers much worse than for others.

- Pin the model and prompt that play the person. Changing either is a measurement break.
- Read a sample of transcripts at every full run. Where the simulated person broke their own description (gave what was not asked for, contradicted themselves, stopped early), the run is **invalid**: neither pass nor fail. Report how many.
- Many invalid runs on one case means the description is unclear. Fix it and have it approved again.
- Compare with real conversations on a calendar: length, corrections, how often people give up. Where they differ, say so beside the rate.
- A rate from simulated people is never reported as a rate for customers, and never as evidence that groups are treated alike. That needs real cases, by group (**adlc-control-test**, obligation tests).

## Counting

- Every run starts from the same clean state.
- Run each conversation several times and gate on all of *k*. Two things vary here, so expect to need more runs than for a one-line case.
- Report valid runs, invalid runs and passes: "18 of 20 valid runs passed; 4 more were invalid".

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#simulatedpeople
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#samplesize
