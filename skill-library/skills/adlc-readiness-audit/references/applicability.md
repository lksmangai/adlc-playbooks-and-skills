# Which controls apply: the applicability profile

The control register has sixteen rows. Not every row applies to every capability, and a team left to strike rows by feel strikes the inconvenient ones. Decide from stated facts about the capability, and record the decision.

## The facts

Write these once, in `.adlc/controls/<capability>.md` above the table. Each is a fact somebody can check.

| Fact | Values |
| --- | --- |
| Consequence of a wrong result | an inconvenience; money or time lost; harm to a person, or a legal or regulated decision |
| Acts on the outside world | no (it proposes); yes, and every act can be undone; yes, and some cannot |
| Reaches people outside the organisation | no; yes |
| Data | none personal; personal; special categories or regulated records |
| Where the data may be processed | anywhere; named regions only |
| Autonomy rung asked for | A1 to A5 |
| Who reviews | every case; a sample; exceptions only |

## Four states for a row

| State | Meaning | What is recorded |
| --- | --- | --- |
| Applies, always | No fact switches it off: a named owner, a record for every run, one governed way out, a stop control, a ceiling on spend | Owner, how often verified, its state |
| Applies, because | A fact above triggers it. Name the fact | The fact, then as above |
| Not applicable | No fact triggers it. Give the reason in one sentence | The reason, and the named person who agreed |
| Waived until a date | It applies and is not yet in place | The waiver in the gate record: who, why, what is done meanwhile, the end date |

- A row that applies always cannot be marked not applicable. The only way round it is a waiver, and a waiver ends.
- "Not applicable" is a claim. It is re-read when any fact changes: a new tool, a new kind of data, a higher rung.
- Raising the rung re-opens every "not applicable".

## Three worked profiles

| | An internal assistant that answers from published policy | A capability that reads documents and proposes entries | A capability that pays, files or writes to customers |
| --- | --- | --- | --- |
| Consequence | Inconvenience | Money or time | Harm, or a regulated decision |
| Acts outside | No | Yes, and it can be undone | Yes, and some cannot |
| Data | None personal | Personal | Personal or regulated |
| Rung asked for | A1 | A2 | A3 |
| Applies always | Owner, run record, governed way out, stop, spend ceiling | The same five | The same five |
| Applies because | Answer key (it gives answers) | Answer key; untrusted input kept out of tool arguments (it reads documents); data register and retention (personal data); one effect for one key (it writes) | Everything in the middle column; approval by a named person for one action as shown (irreversible acts); disclosure to the people it writes to; recovery rehearsed; fairness tested where people are affected |
| Not applicable, with the reason | Approval (it performs no action); idempotency (it writes nothing); erasure (it keeps no personal data) | Approval of each entry (every entry can be undone and a sample is reviewed) | None |
| What would change it | Giving it a tool that writes | An entry that cannot be undone; a higher rung | Nothing switches a row off here |

## Reviewing a profile

1. Read the facts against the manifest. A manifest that declares an irreversible effect with "acts outside: no" is a finding.
2. For each "not applicable", ask what would have to be true for it to apply, then look for that.
3. Count waivers past their date. Each is an open gate.
4. You do not decide a row does not apply. A named person does, and you record who.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#applicability
