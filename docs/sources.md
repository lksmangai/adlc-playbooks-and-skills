# Sources read for the skills and the playbooks

What was read when the skills and the playbooks were last reviewed against published practice, in December 2026. Each line says which skill it informed; the same point is in the playbook that skill links to. These are pointers for a reader who wants the original: the skills state the practice in their own words and do not reproduce these texts.

A source being listed here does not mean the skill follows it in every detail, or that the source endorses this library.

Read these again before the next minor version, and sooner when one of them changes: a new edition of the OWASP agentic list, a revision of the Agent Skills or Model Context Protocol specification, a change to the dates of a regulation the playbooks cite, or a vendor moving the folder its agent loads skills from. Until then the date above is when the reading was done, not a claim that nothing has moved.

## Evaluation

| Source | Informed |
| --- | --- |
| Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | `adlc-eval-set`: kinds of grader, grading the outcome, repeated runs, clean environments, capability and regression cases |
| Jung, Brahman and Choi, [Trust or Escalate: LLM judges with provable guarantees for human agreement](https://arxiv.org/abs/2407.18370) | `adlc-eval-set`: a judge that may answer "cannot tell" |
| MLflow, [Can you trust LLM-as-a-judge evaluations?](https://mlflow.org/articles/tags/llm-judge-calibration/) and Microsoft, [Techniques to reduce variance and boost alignment for LLM judges](https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/evaluating-ai-agents-techniques-to-reduce-variance-and-boost/ba-p/4498571) | `adlc-eval-set`, `adlc-model-change`: checking a judge against people, pinning it, known leanings |

## Security

| Source | Informed |
| --- | --- |
| OWASP GenAI Security Project, [Top 10 for Agentic Applications 2026](https://genai.owasp.org/2025-12-09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) | `adlc-security-review`: the ten identifiers, least agency |
| Meta, [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/), and Simon Willison's [notes on it and the lethal trifecta](https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/) | `adlc-security-review`, `adlc-pod-manifest`, `adlc-architecture-review`: the rule of two |
| OWASP, [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) and the Model Context Protocol's [security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) | `adlc-security-review`, `adlc-harness-guard`: a tool that changes after approval, one server steering another, borrowed authority |
| Liu and others, [Malicious agent skills in the wild](https://arxiv.org/abs/2602.06547), and [MalSkillBench](https://arxiv.org/abs/2606.07131) | `adlc-harness-guard`: comparing what a skill says with what its code does |
| NIST, the AI Agent Standards Initiative and the NCCoE concept paper on agent identity and authorisation (February 2026) | Checked against `adlc-security-review` (the agent's own identity). No change was needed |

## Protocols

| Source | Informed |
| --- | --- |
| Model Context Protocol, [the 2026-07-28 specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) and its [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) | `adlc-architecture-review`: no state in the connection, input as a result, tasks, issuer checks |
| The Agent2Agent protocol, version 1.0, on signed agent cards | `adlc-architecture-review`: a signed card shows integrity, not identity |
| OpenTelemetry, [semantic conventions for generative AI](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-spans/) | `adlc-operate`: span names, pinning the version, outcome events |

## People and oversight

| Source | Informed |
| --- | --- |
| [AI agents push humans out of the loop](https://arxiv.org/abs/2608.23642), and Bainbridge, Ironies of automation (1983) | `adlc-human-loop`: oversight wears out |
| Singapore IMDA, [Model AI Governance Framework for Agentic AI](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf) | `adlc`: the crosswalk. `adlc-human-loop`: the people who receive the result |
| ISO/IEC 42005:2025, AI system impact assessment | `adlc-discovery`: who is affected |

## Operating and regulation

| Source | Informed |
| --- | --- |
| EU AI Act, [Article 73](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-73), and Regulation (EU) 2026/1744, which moved the high-risk dates | `adlc-operate`: knowing the clocks before the incident |
| G7 Cybersecurity Working Group and CISA, Software bill of materials for AI: minimum elements (May 2026); CycloneDX and SPDX 3 | `adlc-go-live`: the list of what a capability is made of |

## Building and measuring

| Source | Informed |
| --- | --- |
| Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) and [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | `adlc-unattended-run`: state in files, the start and end of a session |
| Gloaguen and others, [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | `adlc-codebase-onboard`: what to put in an instruction file |
| Cemri and others, [Why do multi-agent LLM systems fail?](https://arxiv.org/abs/2503.13657) | `adlc-debug`: failures when several agents are involved |
| DORA, [the AI capabilities model](https://dora.dev/ai/capabilities-model) | `adlc-measure`: seven conditions |
| FinOps Foundation, [FinOps for AI](https://www.finops.org/wg/finops-for-ai-overview) | `adlc-measure`: cost per accepted outcome |
| Reports on review of AI-written code during 2026, several of them sponsored by vendors | `adlc-code-review`, `adlc-measure`: whether a change can be reviewed, where the queue forms. No figure from them is quoted |
| Thoughtworks, [Legacy modernization meets GenAI](https://martinfowler.com/articles/legacy-modernization-gen-ai.html) and [From black box to blueprint](https://martinfowler.com/articles/black-box-to-blueprint.html) | `adlc-modernise`: more than one source for a rule |

## Second reading, late December 2026

| Source | Informed |
| --- | --- |
| Wu and others, [When cache poisoning meets LLM systems](https://www.ndss-symposium.org/wp-content/uploads/2026-f200-paper.pdf) (NDSS 2026), and Zhang and others, [From similarity to vulnerability: key collision attack on LLM semantic caching](https://arxiv.org/abs/2601.23088) | `adlc-security-review`: a cache can be written as well as read |
| Cloud Security Alliance, [Computer-use agent safety blind spots](https://labs.cloudsecurityalliance.org/research/csa-research-note-computer-use-agent-safety-blindspots-20260/) (a research note, April 2026), and Foerster and others, [CaMeLs can use computers too](https://arxiv.org/abs/2601.09923) | `adlc-modernise`: when the screen is the only door |
| [Safe to resume? Breaking execution continuity of agent execution via rollback](https://arxiv.org/abs/2608.29381) | `adlc-operate`: restored is not yet safe to resume |
| Writing on unit economics for agents during 2026, much of it from vendors | `adlc-measure`: the break-even rate. The formula is arithmetic and is ours; the figures in the playbook are made up and say so |
| IETF, [AI agent authentication and authorization](https://datatracker.ietf.org/doc/html/draft-klrc-aiagent-auth) (an Internet-Draft, work in progress) | Checked against the Architecture playbook's identity section, which already uses token exchange that only narrows. Nothing changed |

## Final recheck, 26 December 2026

| Source | Informed |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) and its reference validator | Every skill validated; the `compatibility` field on the skills that ship scripts |
| [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) | Checked against how this library measures routing (labelled prompts, near-misses, three passes). Descriptions left as measured |
| Anthropic, Effective context engineering for AI agents, as summarised in [a public digest](https://agentic-ai.readthedocs.io/en/latest/ContextEngineering/anthropic/), and other 2026 writing on context rot and compaction | `adlc-architecture-review`: `context.md`. The rules themselves come from the Architecture and Developer playbooks; the points on tool results kept in files and on re-reading rules after compaction were sharpened by this reading |
| Published skill sets and indexes: [awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) and the most-starred general sets of 2026 | Compared by kind of skill. The general development workflow they share (plan, test first, review, debug) is already here; nothing was copied |
| Needham and others, [Large language models often know when they are being evaluated](https://arxiv.org/abs/2505.23836), and Li and others, [Decomposing and measuring evaluation awareness](https://arxiv.org/abs/2605.23055) | `adlc-eval-set`: a model may recognise a test |
| Elsworth and others, [Measuring the environmental impact of delivering AI at Google scale](https://arxiv.org/abs/2508.15734), and Microsoft Research, [Energy use of AI inference](https://www.microsoft.com/en-us/research/publication/energy-use-of-ai-inference-efficiency-pathways-and-test-time-compute/) | `adlc-measure`: energy and carbon. Both are the providers' own figures or estimates and are quoted as such |
| European Parliament, [Digital Omnibus on AI](https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-omnibus-on-ai) | Checked the dates the playbooks give. Nothing changed |

## Independent read, 26 December 2026

Two reviewers who had not seen the work read the skills and the playbooks against what is published. These are the sources behind what changed.

| Source | Informed |
| --- | --- |
| Claude Code documentation, [Skills: "Skill descriptions are cut short"](https://code.claude.com/docs/en/skills) | The library's README and `tests/ROUTING-RESULTS.md`: a listing budget of 1% of the context window, past which descriptions are dropped; routing measured again with short descriptions and with names only |
| Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), and agentskills.io, [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills) | The README now says that output quality, with a skill and without, has not been measured |
| Claude Code documentation on sandboxing and on worktrees | `adlc-unattended-run`: where a run executes; `adlc-parallel-waves`: a checkout for each sub-agent |
| NIST, [SP 2400-101 initial public draft](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf) (9 December 2026), the draft successor to AI RMF 1.0 | Developer and Measurement playbooks, the front door's frameworks table and the router's crosswalk: 1.0 is still the published version; the successor is cited as a draft |
| NIST, [Control overlays project (COSIS)](https://csrc.nist.gov/projects/cosis): renamed 20 October 2026; IR 8605 and 8605A drafts, 11 December 2026 | Developer playbook, Appendix A |
| OWASP GenAI Security Project, [Agent Control Standard](https://genai.owasp.org/resource/agent-control-standard-acs/) (announced 1 September 2026, specification 0.1) | Developer playbook, Appendix A: hooks at which a policy check allows, denies or changes an agent's next action |
| EU AI Act, Article 50(2) and the transitional period that ended on 2 December 2026 | QA, Developer and Measurement playbooks: the marking duty now applies to systems already on the market |

## Compared with other published sets, 29 December 2026

Public pages were read, not every file. Ideas were restated and no text was copied.

| Source | Informed |
| --- | --- |
| GitHub, [Spec Kit](https://github.github.com/spec-kit/reference/agentic-sdd.html) | `adlc-requirements`: was it built |
| Trail of Bits, [skills](https://github.com/trailofbits/skills) and [variant analysis](https://trailofbits.com/skills/variant-analysis/) | `adlc-debug`: the same fault elsewhere. `adlc-code-review`: what was taken away |
| Every, [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) | `adlc-build-change`: lessons. `adlc-code-review`: answering a review |
| [Superpowers](https://github.com/obra/superpowers) | `tests/PRESSURE-CASES.md` |
| Factory, [Agent Readiness](https://docs.factory.com/agent-readiness/overview) | `adlc-codebase-onboard`: ready for coding agents |
| AWS, [AI-DLC workflows](https://github.com/awslabs/aidlc-workflows) | `adlc`: how much of a route to walk |
| Microsoft, [Agent Governance Toolkit](https://techcommunity.microsoft.com/t5/linux-and-open-source-blog/agent-governance-toolkit-architecture-deep-dive-policy-engines/ba-p/4510105) | `adlc-pod-manifest`: from the manifest to a policy |
| [Lost in Simulation](https://arxiv.org/html/2601.17087v2) and [AURA](https://arxiv.org/pdf/2505.01592) | `adlc-eval-set`: a model that plays the customer |

## Reviewed, and left as they were

These skills were not changed in this review: `adlc-requirements`, `adlc-design-document`, `adlc-controlled-document`, `adlc-process-flow`, `adlc-delivery-plan`, `adlc-walkthrough-deck`, `adlc-frame-brief`, `adlc-build-change`, `adlc-gate-record`, `adlc-readiness-audit`, `adlc-wiring-audit`, `adlc-control-test`, `adlc-parallel-waves`.

`adlc-frame-brief`, `adlc-build-change`, `adlc-controlled-document`, `adlc-delivery-plan`, `adlc-control-test` and `adlc-parallel-waves` were read in full beside the sources above, and nothing was found that they lacked. The others were compared by their section headings only, because the practice they rest on (requirements, design documents, process flows, decks, the gate record, the grid, the wiring scans) changed little in 2026. That is a judgement from one review, not a proof.

## Final read before release, 26 December 2026

Twenty readers who had not seen the work: fourteen took the playbooks line by line, three took the skills file by file and ran every script on input meant to break it, and three read across (skill against skill, playbook against playbook, skill against the playbook section it cites). Each finding was reproduced before anything was changed. What was changed is in the two changelogs.

Left as they are, on purpose:

| Finding | Why it stands |
| --- | --- |
| The self-check tables in four playbooks describe a grade 2 more loosely than the maturity table describes L3 | The self-check is a ten-minute first reading and says so; the audit sheet is the instrument a gate reads |
| The buyer board's straight-through figure and its touch ladder describe different slices of the same cases | The ladder shows a referred case. A sentence saying so is owed in the next edition |
| Two figures draw fewer rows than their tables now hold (anomaly signals, a record's copies) | The tables are right. The figures are redrawn in the next edition |
| `discovery.py` accepts an option whose four numbers are blank | The sign-off is by three named people who read the options; the script checks the record's shape |

## Practice from regulated service work, 27 December 2026

Read for 2.3.0: operating material from document-heavy, licensed service work, where an agent prepares and a licensed person acts. Eight practices were general enough to belong here, and each was rewritten without anything particular to one organisation or one industry.

| Practice | Where it went |
| --- | --- |
| A register of everything said outside, with four grades of assurance | Measurement playbook; `adlc-measure`, `claims.py` |
| Worth, affordable and cost asked together; a margin floor | Measurement playbook; `adlc-measure` |
| Reading a document with the cheapest method that can prove its answer; one promotion gate; unknown is not no | Architecture playbook; `adlc-architecture-review` |
| Acts reserved to a licensed or accountable person | Architecture and Discovery; `adlc-architecture-review`, `adlc-discovery` |
| The lifecycle of software on the customer's machines | Architecture playbook; `adlc-architecture-review` |
| One exception contract; an outcome for every item in a batch; two clocks | Operations playbook; `adlc-human-loop` |
| Standing instructions, suppression, and an account that leaves | Operations playbook; `adlc-human-loop`, `adlc-operate` |
| One model between the systems, with an identity map | Overlay playbook; `adlc-modernise` |
