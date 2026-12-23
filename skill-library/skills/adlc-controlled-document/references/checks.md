# Reading it as an auditor would

- **Cross-references.** Moving to the house structure renumbers sections. Update every reference inside the document, and tell the owner which other documents point at the old numbers.
- **Cited documents.** Where the cited document is available, check that the cited section exists and says what this one claims.
- **Contradictions.** One clause forbidding what another allows. A statement of fact that another document in the set contradicts.
- **Statements of fact.** "Encryption is on for every device" is a claim. If it cannot be evidenced, it is written as a requirement, not as a fact.
- **Blanks.** Missing dates, owners and identifiers are bracketed, and the reply lists them.
- **One requirement per bullet, and each can be audited.** "Shall ensure appropriate security" cannot be.
- **Every "shall" has an owner** in roles and responsibilities.
- **Exceptions.** There is a route, an approver, a register and an expiry.
- **Status.** A draft shows blank approval and publish dates and an empty signature line.
- **Contents and page numbers** match the rendered pages.

## Against the set

- Does the number follow the scheme, and is it unused?
- Does anything here duplicate a requirement in another document? Point to it instead.
- Does anything here loosen a requirement elsewhere? That is a finding for the owner, not an edit.

## Against the code, for an AI document

For each requirement, name the control and its status: enforced, verified, partial, aspirational. Use **adlc-wiring-audit** for the evidence. A policy describing controls the code does not have is believed by every reader.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#policychain
