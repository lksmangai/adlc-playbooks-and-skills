# The playbooks

Nine playbooks and a front door: ten self-contained HTML pages. Eight playbooks teach the standard lesson by lesson; the ninth, the readiness audit sheet, is the instrument that grades a capability against it. Each page is one file with its styles, figures and scripts inside it, plus a preview image. Open `index.html` in any browser; no server is needed.

| Playbook | Folder | Lessons | Figures | Published at |
| --- | --- | --- | --- | --- |
| Start here (the front door) | `playbook-set` | - | 1 | https://lksmangai.github.io/adlc-playbooks-and-skills/playbook-set/ |
| Discovery | `discovery-playbook` | 16 | 9 | https://lksmangai.github.io/adlc-playbooks-and-skills/discovery-playbook/ |
| Engineering | `engineering-playbook` | 12 | 26 | https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/ |
| Architecture | `architecture-playbook` | 12 | 26 | https://lksmangai.github.io/adlc-playbooks-and-skills/architecture-playbook/ |
| Developer | `dev-playbook` | 39 | 82 | https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/ |
| QA | `qa-playbook` | 24 | 37 | https://lksmangai.github.io/adlc-playbooks-and-skills/qa-playbook/ |
| Operations | `operations-playbook` | 14 | 22 | https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/ |
| Measurement | `measurement-playbook` | 25 | 43 | https://lksmangai.github.io/adlc-playbooks-and-skills/measurement-playbook/ |
| Overlay, modernise or replace | `modernise-or-overlay-or-replace` | 21 | 39 | https://lksmangai.github.io/adlc-playbooks-and-skills/modernise-or-overlay-or-replace/ |
| Readiness audit sheet | `adlc-audit` | - | 9 diagrams | https://lksmangai.github.io/adlc-playbooks-and-skills/adlc-audit/ |

The published pages are built from this repository: every push to `main` that touches `playbooks/` publishes all ten together, and a check then compares the live pages with the files here. The footer of each page shows its edition. See [Maintaining](maintaining.md#publishing-a-playbook-change).

## Which one to read

| Your question | Playbook |
| --- | --- |
| Should this work be given to an agent at all, and how well do we know? | Discovery |
| What are the stages and gates, and who signs what? | Engineering |
| Where should a decision live - code, model or person? | Architecture |
| How do I build an agent whose controls actually run? | Developer |
| How do I prove a control refuses? | QA |
| What changes after go-live? | Operations |
| Is this number safe to report? | Measurement |
| We have an existing system. Wrap it, change it or replace it? | Overlay, modernise or replace |
| Where do we stand, and how much autonomy is allowed? | Readiness audit sheet |

## How they refer to each other

- Links between playbooks point at the published addresses above, not at files in this repository. A link from a local copy opens the live site.
- Each playbook numbers its own figures from 1 and lists them under "Figures in this playbook".
- Every playbook carries the same vocabulary: 14 stages, 9 gates, 7 rails graded 0 to 4, levels L1 to L5, rungs A1 to A5. If you change one of those anywhere, you change it everywhere.

## Using them in a course

Each playbook that is taught in lessons has a facilitator table with a time per lesson and a starred half-day path. Stated totals: Engineering about 3 hours, Architecture about 3, Operations about 3.5, Modernise about 4.5, QA about 5, Measurement about 7, Developer about 11.
