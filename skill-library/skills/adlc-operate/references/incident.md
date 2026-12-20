# The incident record

Fill from the run records and the audit trail. Leave a blank where a person must decide.

```
incident            : [id]       capability : [id]       severity : [called by the quality lead]
effect_landed       : [what actually happened in the world, with a count]
kind_of_effect      : [record of authority | sent outside | money moved | data exposed | none]
first_evidence      : [date and what changed]
first_signal        : [date and which signal]        time_to_first_signal : [duration]
timeline            : T+0 raised -> T+.. paused -> T+.. inventory ([n]) -> T+.. owner decision -> T+.. recovery
notification        : clocks assessed by ________ at T+..
reversal            : [correcting entries, corrections sent by a person, waived]
fence_verdict       : controls held, declaration wrong | control missing | control present and bypassed | control failed open
changed_beforehand  : [release, lane, shadow evidence]
rung_decision       : ________  (gate 9)
permanent_case      : [the regression case added, and when]
```

## Order of work

1. Pause the capability, not only the run, if the effect can repeat.
2. Inventory before clean-up: every run on the affected version, every effect it had. Freeze memory and indexes before anything is deleted.
3. Query backward from the first evidence, not from the first signal.
4. Separate what the controls did from what the declaration said.
5. Every incident adds a permanent regression case. Track the time from incident to case.

Go deeper: https://agentic-ai-operations-playbook.netlify.app/#incident

Go deeper: https://agentic-ai-operations-playbook.netlify.app/#scaffoldreview
