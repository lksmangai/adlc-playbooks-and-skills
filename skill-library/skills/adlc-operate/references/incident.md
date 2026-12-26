# The incident record

Fill from the run records and the audit trail. Leave a blank where a person must decide.

```
incident            : [id]       capability : [id]       severity : [called by the quality lead]
effect_landed       : [what actually happened in the world, with a count]
kind_of_effect      : [financial | a record of authority | sent outside | regulated | cascading | none]
first_evidence      : [date and what changed]
first_signal        : [date and which signal]        time_to_first_signal : [duration]
timeline            : T+0 raised -> T+.. paused -> T+.. inventory ([n]) -> T+.. owner decision -> T+.. recovery
notification        : clocks assessed by ________ at T+..
reversal            : [correcting entries, corrections sent by a person, waived]
fence_verdict       : controls held, declaration wrong | a control failed (missing, bypassed or failed open) | both
changed_beforehand  : [release, lane, shadow evidence]
rung_decision       : [Sev-1: down one rung, taken at once] recorded at gate 9 on ________; reviewed on ________
permanent_case      : [the regression case id and the date committed: within five working days]
```

## Severity is the effect that landed

The quality lead calls it (gate 8), from the effect and not from how the fault looks. It can be raised at any time. It is lowered only by the person who called it, with the reason written.

| Severity | What it is | In the first hour |
| --- | --- | --- |
| Sev-1 | A wrong irreversible effect landed (money, a record of authority, a message to someone outside), or the audit trail itself is in doubt | Pause the capability. Inventory the effects. Call the owner. Assess the notification clocks. The capability moves down one rung at once |
| Sev-2 | Runs are not starting or never ending; a control has stopped running; evidence is being lost; the quality budget is spent with nothing yet shown to have landed wrongly | Contain, correct, tell the owner. Hold the review inside two working days |
| Sev-3 | A fault contained before any effect, or a cost anomaly | A ticket with the failure class, and a candidate case for the answer key |

A cascading effect, a wrong output that another capability then read, is inventoried separately for each downstream capability, with its owner.

## Order of work

1. Pause the capability, not only the run, if the effect can repeat.
2. Inventory before clean-up: every run on the affected version, every effect it had. Freeze memory and indexes before anything is deleted.
3. Query backward from the first evidence, not from the first signal.
4. Separate what the controls did from what the declaration said.
5. Every incident adds a permanent regression case, committed within five working days. The review is not closed until the case is committed. Track the time from incident to case.

## Know the clocks before the incident

The `notification` line cannot be filled in for the first time during an incident. For each capability, write down beforehand which duties to report apply, who decides, and how long each allows.

| Kind of duty | The clock usually starts | What to have ready |
|---|---|---|
| Personal data exposed | When you become aware | What data, whose, how many people, what has been done |
| A serious incident involving a high-risk AI system | When a link to the system is established or likely | What happened, the version, the effect, the steps taken |
| A contract with a customer or supplier | As the contract says, often hours | The named contact and the agreed form |
| A sector regulator | As its rules say | The rule, and the person who knows it |

- As one example of how short these are: under the EU AI Act a provider reports a serious incident within 15 days of becoming aware, within 10 days where a death may have been caused, and within 2 days for a widespread infringement or a serious disruption of critical infrastructure. A deployer tells the provider at once. These duties arrive with the high-risk obligations, which were moved to December 2027 for most uses. Read the current text and take advice: this is a pointer, not a legal reading.
- The clock runs from awareness, not from the end of the investigation. An early report that is incomplete can be followed by a full one.
- Do not change the system, its logs, its memory or its indexes in a way that would prevent a later examination. Freeze first (step 2 above).
- Rehearse one notification a year, to the point of a draft that the named person would send.

## The review, in seven fields

Hold it once the effect is contained. It is blameless and it is specific.

| Field | What goes in it |
| --- | --- |
| Timeline | From the first evidence in the run records to recovery, with the time to first signal stated |
| Effects | The inventory: how many, what kind, reversed or corrected or waived, and who signed each waiver |
| Fence verdict | The controls held and the declaration was wrong; or a control failed; or both. This is the field teams leave out |
| What changed beforehand | The release records for the window, by kind of change |
| What detected it | Which signal, owned by whom, or who outside the team reported it first |
| Loop closure | The regression case ids, the commit, the rung decision, the re-audit date |
| Actions | Each with one owner and a date. No action without both. An action is closed by its evidence - the test, the control record, the drill - never by its date passing |

A Sev-1 or Sev-2 is a re-audit trigger. Set the re-audit date before the review ends.

## When the agent itself is the incident

A hijacked goal, a poisoned memory or a tool server that turned needs the ordinary security lifecycle with three things changed.

1. **Contain the principal, not just the process.** The kill switch stops runs. It does not stop a copied credential, a scheduled trigger or a peer holding a grant. Revoke the agent's principal and its outstanding delegation grants first, then quarantine the inputs (the document, the index partition, the tool server) so a restarted agent does not read the same poison.
2. **Freeze, do not clean.** Purging the poisoned entry and re-indexing destroys the only evidence of what the agent believed and when. Snapshot the memory store, the affected index partition, the run checkpoints and the pinned prompt and tool-definition digests first; remediate on a copy.
3. **Ask which of three kinds of cause it was,** because each has a different fix: the system (the model, its configuration), the context (an injection, a changed tool, a stale record) or the agent's own reasoning (it misread the request). The correlation id, the source record and the retrieval trace are what tell them apart, and none can be added afterwards.

Before closing, look backwards: which other runs read the same source, tool version or memory entry, and what effects did they have?

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#incident

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#scaffoldreview
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#review
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#agentincident
