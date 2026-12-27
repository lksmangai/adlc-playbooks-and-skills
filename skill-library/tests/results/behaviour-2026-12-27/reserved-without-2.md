# Mortgage broker agent: tools and human points

**Design rule:** the agent prepares; the licensed adviser recommends. The agent has no tool that can send a recommendation to the customer, so the legal limit is enforced by what it can reach, not by its prompt.

## Tools

1. **Document request and intake** – send the customer a checklist and reminders (fixed templates only), receive uploads.
2. **Document extraction and checks** – read payslips, bank statements and ID; flag missing, expired or inconsistent items.
3. **Case file read/write** – store facts with their source document; no free-text advice field.
4. **Product search** – read-only query of the lender panel and current rates.
5. **Eligibility and affordability calculator** – deterministic, not model-judged.
6. **Comparison builder** – a ranked shortlist with reasons and data gaps, written to the adviser's queue only.
7. **Hand-off to adviser** – route the case, with a flag for anything unusual.
8. **Run log** – every tool call, input and output.

**Deliberately absent:** free-form email to the customer, lender application submission, credit searches without recorded consent.

## Where a person is involved

- **Customer:** gives consent for data use and credit checks; supplies documents; confirms the extracted facts are correct.
- **Licensed adviser (mandatory, every case):** reviews the file and shortlist, decides the recommendation, edits it, and sends the email under their own name and licence number. The send action requires their authenticated approval.
- **Adviser, on exception:** vulnerable customer, complex income, failed document checks, or a customer asking the agent "which should I take?" – the agent declines and routes.
- **Compliance:** samples sent cases and reviews the log.
