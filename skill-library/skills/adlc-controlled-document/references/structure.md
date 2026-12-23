# Structure

## Policies and standards

1. **Document control** - title, number, version, classification, owner, approver, effective and publish dates.
2. **Revision history** - version, author, reviewed by and date, approved by and date, description.
3. **Purpose** - what it is for; which policies it puts into practice and which controls it supports.
4. **Scope** - who it applies to, then what the scope includes.
5. **Roles and responsibilities** - one sub-section per role, each line starting "Shall".
6. **Policy** (or **Standard**) - one opening sentence, then numbered topics, each bullet one requirement. Keep the numbering flat.
7. **Exceptions** - how one is requested, who approves, where it is registered, when it expires.
8. **Enforcement.**
9. **Review** - how often, and what triggers an early one.
10. **Related documents** - optional; number, then title.

Sections 7 and 8 use the set's standard wording. Copy it; do not paraphrase it.

## Registers and records

Document control and revision history, then what the record needs: purpose; how an entry is raised; a summary table; open entries, one field table each; closed entries; review.

## Writing

- Requirements use "shall". One requirement per bullet.
- Refer to another document by number and title.
- One date format throughout.
- File name: the document number, then the title.
- The organisation's name, and the names of any partners, as the profile gives them.

## An AI policy, standard or register

Give every requirement a home in the delivery lifecycle, or it stays a sentence:

| The document says | It is implemented by | It is evidenced by |
| --- | --- | --- |
| A named owner for every AI system | The `owner` in each manifest; the agent register | The register generated from the manifests |
| Human oversight of consequential actions | The approval gate; `on_timeout: deny` | A control test seen red |
| Changes to model, prompt or data are controlled | A behaviour change is a release that re-runs the controls | The release record; the swap rehearsal |
| Exceptions are registered and expire | The waiver or quarantine entry with owner and expiry | The exception register |
| Incidents are reviewed | The incident record and its permanent regression case | Time from incident to case |
| Roles and authorities are assigned | One accountable name per gate | The gate decision records |

A requirement with nothing in the middle column is ASPIRATIONAL in the practice register. Say so in the reply; do not write it as though it were met.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#comply

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#policychain
