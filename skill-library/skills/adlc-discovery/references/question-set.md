# The question set

Twenty-eight questions in seven areas. `discovery.py init` writes them into the record. The set is a checklist for whoever leads the discovery. Do not send it out as a survey: most answers come from watching and from records.

## The ten key questions

A key question can decide go or stop by itself.

| id | Question |
|---|---|
| O1 | What result does the sponsor want, shown by which number, by when? |
| O2 | Who decides go or stop, by name? |
| W1 | How is the work done today, step by step, by the people who do it? |
| W2 | How many cases are there, how long does each take, and how often is the result wrong today? |
| D1 | Can we see a real sample of what the agent would read, this month? |
| S1 | What would the agent write, send or pay, and can each be undone? |
| R1 | Is the use prohibited, or allowed only with duties, where it will run? |
| R2 | What is the worst wrong result, who is hurt, and how would anyone find out? |
| P1 | Who answers for a wrong result after go-live, by name? |
| M1 | Who pays to run it each month after the project ends? |

The other eighteen (O3, O4, W3, W4, D2 to D4, S2 to S4, R3, R4, P2 to P4, M2 to M4) change the plan, the cost or the order.

## Reserved acts, inside S1 and R1

When S1 and R1 are answered, list every act in the work that a law, a licence, a professional rule or a contract reserves to a named kind of person: advice only a licensed person may give, committing the organisation, signing a filing. Record the act, the rule and who performs it today. The agent may prepare these; no design may perform them, at any rung. The list goes into the decision record and from there to the design (**adlc-architecture-review**, reserved acts).

## The two states

Every question ends in one of these.

```json
{"id": "W2", "status": "answered",
 "answer": "4,000 a month. Median 9 min of work; 26 when a page is missing. 7 of 200 closed files had a missed difference.",
 "grade": "measured",
 "sources": ["system count, March", "30 cases watched 3-7 March", "200 closed files checked again by a second handler"]}

{"id": "D1", "status": "open",
 "owner": "A. Rao", "due": "2027-03-21", "to_close": "50 scanned schedules from the two largest carriers"}
```

- A blank question is a gap. So is an open one with a team, a role or "TBC" as its owner, and an open one past its date.
- `not_applicable` is allowed for an ordinary question, with the reason in `answer`. It is refused for a key question: answer it and say so.
- Do not remove a key question. The checker notices.
- Add questions the work needs, with new ids. They are treated as ordinary questions.

## What a key question needs

- Grade `shown` or `measured` closes it.
- Grade `said` or `documented` closes it only with two or more sources. The checker counts them and adds a note: check that neither source learned it from the other.
- Grade `assumed` never closes it.

A go cannot be signed while a key question is open. The verdict available is fix gaps.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/#questions
