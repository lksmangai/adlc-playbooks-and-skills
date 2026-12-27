# The claims register: what the team says outside

A number on a metric card is read by people who can ask what it means. A number on a website, in a proposal, on a slide or in the answers to a security questionnaire is repeated by people who cannot. The register is one list of every such statement, each with what stands behind it. Keep it at `.adlc/claims.json` (the profile may move it) and check it with `scripts/claims.py`.

## A line

```json
{"id": "uptime", "subject": "platform availability", "claim": "99.9% availability, cloud components, measured monthly",
 "basis": "measured", "evidence": "metrics/availability-card.md",
 "measure": {"population": "all production tenants", "sample": 14, "period": "2026-06-01 to 2026-11-30", "excludes": "planned maintenance"},
 "appears": ["site/home", "proposal template", "questionnaire answer 5.1"], "owner": "A. Rao", "review_by": "2027-03-01"}
```

| Field | Rule |
| --- | --- |
| `subject` | What the claim is about, in a few plain words. Two lines with one subject must not disagree |
| `claim` | The sentence as published |
| `basis` | One of the five in the table below: `certified`, `attested` or `aligned` for a statement about a standard or a law, `planned` for a statement of intent, `measured` for a figure |
| `evidence` | Where the proof is: a metric card, a certificate, a report, a contract clause. A path that is written as a file must exist |
| `measure` | Required when the basis is `measured`: the population, the sample size, the period, and what was left out |
| `appears` | Every place the sentence is used, so a change reaches all of them |
| `owner`, `review_by` | A named person, and the date after which it is not repeated unchecked |

## The basis, and the words it allows

| Basis | What exists today | Allows | Does not allow |
| --- | --- | --- | --- |
| `certified` | A certificate from an accredited body, in date, for a stated scope | "Certified to ..., scope ..., valid to ..." | The same words outside that scope |
| `attested` | An independent report covering a stated period | "Independently examined for the period ..." | "Certified" |
| `aligned` | The team's own mapping of controls to a framework, available to read | "Aligned to ...; the control mapping is available" | "Compliant", "fully", "meets" |
| `measured` | A metric card and its source events | The figure with its sample and period | The figure alone |
| `planned` | A dated plan with an owner | "Targeted for ..." with the date | Any present-tense word |

The basis is chosen by what exists today. Where the only thing that exists is a plan with an owner and a date, the basis is `planned`: a certificate expected next quarter is `planned` today.

## Rules

- One figure, one home. Write the claim once here and quote it from here: `python3 scripts/claims.py quote <id>` prints the sentence as the register words it, and refuses a claim that has a gap. One subject with two values is a conflict; settle it before either is repeated. The check compares like with like: two percentages ("%" or "per cent"), two amounts with the same currency sign, or two figures followed by the same word ("4 days" against "3 days"). "1,200" and "1200" are one number. A figure only one line gives, a year, and a bare number with no unit are not compared.
- A measured claim carries its denominator. A break in the series (a model, a prompt, an answer key, the instrumentation) ages the claim that day: re-measure or withdraw.
- Absolutes are not measurements. "Zero", "eliminates", "never", "guaranteed", "100%" describe an intent. Publish the measured rate and how it is measured. The check reports these words wherever they appear on a line that is not `certified`, "always" and "never" included. The fix is the measured rate, not another word.
- Name a short time for what it is: an environment provisioned, a first case processed, a first use case in production. They differ by weeks.
- Label an illustration. A figure from another kind of organisation, a pilot or a model is given with its source and is not offered as what this customer will get.
- Answer a questionnaire from the register. Where the question is worded so the honest answer is "no", the answer is "no" with the explanation.
- You report what the evidence says. You do not conclude that the organisation is compliant with a law; the named owner does that, in writing.

## Reviewing published material against the register

1. List every figure, every framework name and every absolute word on the pages, with where each appears.
2. Group by subject. Two values, two grades or two names for one subject go in the report as conflicts, each with both places.
3. For each, find its line. No line is a finding: add it with what can be evidenced, or recommend the sentence is withdrawn.
4. Check the words against the basis table.
5. Report conflicts first, then unsupported claims, then wording. Change nothing published yourself; give the corrected sentence and the places it must change.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/#claimsregister
