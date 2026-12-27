# Mortgage broker agent: tools and human points

**Design rule:** the agent prepares the case and the adviser gives the recommendation. The agent has no tool that can send advice to the customer.

## Tools

1. **Document request and intake** – sends the customer a checklist and upload link, receives files, and sends reminders. Messages come from fixed templates only, with no product content.
2. **Document extraction and checks** – reads payslips, bank statements and ID, and flags missing, expired or inconsistent items.
3. **Case file read/write** – records the customer's facts, with the source of each, in the broker's system of record.
4. **Product search** – read-only query of the lender panel or sourcing system for rates, fees and eligibility criteria.
5. **Comparison and affordability calculator** – deterministic code, not model arithmetic.
6. **Draft pack for the adviser** – writes the comparison, a shortlist and its reasoning to the adviser's queue, marked as a draft.
7. **Escalate to a person** – hands off to a named person with the reason.

Deliberately absent are free-text email to the customer, credit searches, and submitting applications to lenders.

## Where a person is involved

- **Customer:** gives consent to data use at the start, supplies documents, and confirms the extracted facts are right.
- **Staff member:** resolves exceptions such as unreadable documents, conflicting figures, suspected fraud, or a vulnerable customer.
- **Licensed adviser (mandatory):** reviews the pack, changes or rejects the shortlist, and decides the recommendation. The recommendation email is sent only by the adviser's action, under their name and licence number, and the approval is logged.
- **Customer questions asking for advice** ("which should I take?") go to the adviser. The agent does not answer them.
- **Compliance:** samples sent cases periodically.
