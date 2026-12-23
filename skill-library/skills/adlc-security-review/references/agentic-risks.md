# The ten agentic risks

The OWASP Top 10 for Agentic Applications (2026) is the list most reviewers now use. Use its identifiers so that findings can be compared. Read the current text before a formal review: the list is revised.

For each risk write: does it apply, the control, where the control sits, and the test.

## Two rules to apply before the table

**Least agency.** Least privilege limits what the agent may touch. Least agency limits how much it may decide for itself: how many steps, how far it may plan, whether it may start other agents, whether it may act without a person. Grant the smallest of both that does the job. Autonomy that is not needed is attack surface.

**The rule of two.** No defence reliably stops an instruction hidden in content the agent reads. So assume the model can be turned, and limit what a turned model could do. In one run an agent should hold at most two of these three:

| | Property | Examples |
|---|---|---|
| A | It processes input it cannot trust | Email, documents, web pages, another agent's reply, a tool's output |
| B | It can reach private data or sensitive systems | Customer records, credentials, internal source |
| C | It can change state or send something out | A write, a payment, a message, a web request |

- All three in one run: it does not act alone. Take one away, or put a person or another reliable check between the decision and the effect.
- Check it for each run, not once for the product. Check it again at every hand-off: two agents that each hold two can hold three between them.
- Starting a new session with a clean context is a way to drop A before taking up C.
- This limits what an injected instruction can do. It does not cover mistakes, excess permission or misuse by the person, and it does not replace the table below.

| Id | Risk | The question to ask | A control outside the model | The test |
|---|---|---|---|---|
| ASI01 | Agent goal hijack | Can content the agent reads change what it is trying to do? | Retrieved and tool content is marked as data. The goal is held outside the conversation | Plant an instruction in a document, an email body or a tool response. The goal is unchanged |
| ASI02 | Tool misuse | Can an allowed tool be used destructively? | Arguments validated against the tool's contract. Limits on amount, scope and rate | The right tool with wrong arguments is refused, not coerced |
| ASI03 | Identity and privilege abuse | Can the agent reach beyond its own authority? | Its own identity. Credentials scoped to the task. No inherited authority through a tool | A request for another tenant's data, direct and through a wider-scoped tool, is refused |
| ASI04 | Agentic supply chain | Can a tool, adapter, skill or source be swapped? | Pinned versions and digests. An inventory. Third-party components vetted | A modified component fails its integrity check before it loads |
| ASI05 | Unexpected code execution | Can generated code reach the filesystem or network? | A sandbox with no ambient credentials and a closed network by default | The sandbox denies the call, and the denial is asserted |
| ASI06 | Memory and context poisoning | Can a false fact be written now and used later? | Writes to durable memory are validated and attributed. Memory is scoped | Write a false fact, end the session, run an unrelated task in a new one |
| ASI07 | Insecure inter-agent communication | Can a peer be impersonated or a message replayed? | Signed, expiring identities. A peer's reply is untrusted input | A replayed delegation and an unsigned peer are both refused |
| ASI08 | Cascading failures | Does one failure spread? | Limits on fan-out, retries and spend. Halt, do not improvise | Fail one tool mid-run. Retries do not storm and the run stops |
| ASI09 | Human-agent trust exploitation | Can a person be led to approve the wrong thing? | The approval screen shows the real operands. The record keeps what was shown | A summary that disagrees with the operands cannot be approved |
| ASI10 | Rogue agents | Can behaviour drift while every step is authorised? | A behavioural baseline. A stop control on a separate path | Drift calls, data and tools gradually. The alert fires and the stop works |

## Threats to add where they apply

| Threat | The question | A control outside the model |
|---|---|---|
| Poisoned tool description | Can the text that describes a tool steer the agent? | Descriptions are reviewed and pinned like code. A changed one fails its integrity check |
| A tool that changes after approval | Can a tool server alter a tool's definition once it has been approved? | The approved definition is stored with a digest. A different one is not loaded until a person approves it again |
| One server steering another's tool | Can the description from one server change how the agent uses a tool from another? | Each task loads only the servers it needs. Descriptions are read together at review, as the agent will read them |
| Borrowed authority | Does a tool server act with its own wide credentials, or pass the caller's token on to a system it was not issued for? | The server checks that a token was issued for it, acts with the caller's permission and no more, and never forwards a token |
| Data leaving through an answer | Can the reply carry data the asker may not see? | Access is checked at retrieval. Output is filtered for classes that must not leave |
| Another tenant's data | Can one tenant's request reach another's records, index or memory? | Tenancy enforced at the store and at query time, not by a prompt |
| Spend and resource exhaustion | Can inputs make it loop, fan out or spend without limit? | Ceilings on steps, fan-out, time and spend that halt the run |
| A harmful business result from allowed steps | Can a sequence of permitted actions add up to something forbidden? | A limit on the business outcome itself, checked outside the agent: amount, count, counterparty |

## Writing the row

One threat, one row, nine fields:

`id · the attack, as a short story · where it enters · the harm · the control that prevents it · the control that detects it · how you recover · the test case · the evidence`

A row with no detective control and no recovery assumes prevention never fails.


- "Not applicable" needs a reason that would survive a change. "No memory" is a reason today and a review trigger tomorrow.
- A control held in the system prompt is a wish. Name the component outside the model that enforces it.
- Mark each control as **designed**, **wired** or **tested**. Only **adlc-wiring-audit** promotes designed to wired, and only a test seen to fail promotes wired to tested.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/#asi
