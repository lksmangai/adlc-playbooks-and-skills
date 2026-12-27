The agent prepares the case and the licensed adviser gives the recommendation. The agent has no tool that can put a recommendation in front of the customer.

**Tools the agent should have**

- **Document intake (read-only):** request, receive and read payslips, bank statements, ID and credit report from the customer's upload area.
- **Document check:** extract figures, and flag anything missing, expired or inconsistent.
- **Templated customer messages:** send fixed-wording requests and status updates only ("please upload your latest payslip"). No free text, so it cannot express a product opinion.
- **Product search (read-only):** query the lender panel for rates, fees and eligibility criteria.
- **Comparison calculator:** deterministic code for affordability, total cost and monthly payment. The model does not do the arithmetic.
- **Case file writer:** save the fact-find summary, the comparison and a draft rationale to the adviser's queue, marked as a draft.
- **Escalation:** hand a case or a customer question to a person.

**Tools it should not have:** free-form email to the customer, submitting applications to lenders, credit searches that leave a footprint, or editing customer records in the system of record.

**Where a person is involved**

1. **Customer:** consents to data use and confirms that the extracted facts are correct.
2. **Adviser:** resolves flagged discrepancies and any customer request for advice ("which should I pick?").
3. **Adviser, mandatory:** reviews the comparison, decides the recommendation, edits it and sends it under their own name and licence number. The mail system enforces this, because only an authenticated adviser can release the email.
4. **Compliance:** samples sent recommendations against the case files.
5. **Customer:** accepts or declines, and the adviser then submits the application.
