# The document, part by part

| Part | Sections | Done when |
| --- | --- | --- |
| Document control | Identifier, name, platform or capability, parent, owner, status, readiness score; approval (who blocks, and on what); revision history; related documents in both directions; companion artefacts | Classification recorded; every document named has been told it is cited |
| Why | Introduction; purpose of the document; problem, impact and strategic alignment; objectives; scope; definitions | A reader who stops here knows what goes wrong without it, and which decisions are being asked for |
| The world it works in | Assumptions and constraints; as-is process; context; process overview; high-level to-be; event sequence, interfaces and responsibility | Every weakness in the as-is reappears as a requirement |
| What must be true | Functional requirements; non-functional requirements; platform, safety and regulatory requirements; figures; provenance | Every row can be failed |
| How it will be built | Practice adopted and rejected; technology prerequisites; mandatory conditions; architecture decisions; data model | Every decision topic has a status |
| How we will know | User stories; operational test scenarios | Every requirement is reached by a story and exercised by a scenario |
| What could stop it, and what it costs | Risks; issues; dependencies; costs | Every mitigation cites the requirement or decision that carries it |
| The record | Second-pass re-check; change control; appendices | The re-check is recorded, including "nothing further" |

Risks come after requirements and decisions because every mitigation cites one of them.

## Notes by section

- **Introduction.** Four paragraphs: what it does; who it is for, told through somebody doing their job; the one thing a reader would otherwise get wrong; why it matters more than its size suggests.
- **Problem and impact.** Five to eight problems, each a sentence written from inside somebody's day. Impacts without invented figures. **Strategic alignment**: each row names the source document and section; every objective traces there or is marked local.
- **Objectives.** Eight to twelve, each falsifiable.
- **Scope.** In and out. Out distinguishes not-this-release, not-this-capability and **prohibited**. A prohibition is a requirement with a must-not-happen scenario.
- **Assumptions and constraints.** Each assumption has an owner and is confirmed, to be confirmed or a placeholder. Each constraint has a kind (regulatory, contractual, commercial, data protection, technical, timeline, budget), a source and a consequence. The organisation's standing data-protection position is always carried.
- **As-is.** Step, what happens, owner, weakness.
- **Context.** Draw the boundary. Grey out what a reader will wrongly assume is in scope.
- **Process overview.** Mark designed fallbacks: branches that look like failure and must raise nothing. Draw it with **adlc-process-flow**.
- **Event sequence and responsibility.** The sixteen events and what each means here; refusal points, each a designed outcome with a recorded reason; fed by and feeds, both directions; exactly one accountable role per event, and a human one for escalation.
- **Architecture decisions.** A register by topic with a status: selected, pending (names what it waits on), inherited (cites the parent) or not applicable (with a checkable reason). Each selected or pending topic records driver, constraints, alternatives with indicative run cost, the selection, and what the detailed design must elaborate. Decisions themselves are written with **adlc-architecture-review**.
- **Costs.** Delivery effort as ranges. Operating cost as drivers times rates, so it can be derived for any customer - never one tenant's total. Human review time is a driver.
- **Second-pass re-check.** Re-read the sources after the draft settles and record what was found.
- **Appendices.** Stakeholders and personas (agents included); use cases; measures, with unmeasured baselines marked; implementation status and how each was verified; an instantiation guide for a new customer; the exception class register; the **parameter register**, where every number lives; the traceability matrix.

`trace.py` takes the requirement sentence from the column whose heading contains "Requirement" or "Statement"; without such a heading it takes the cell that contains "shall". Keep the identifier alone in the first column, and keep notes out of the sentence.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#baseline3

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#failable
Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#scenarioclasses
