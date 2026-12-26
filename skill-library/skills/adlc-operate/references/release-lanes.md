# Six things change what an agent does. Only one of them is a build

A service pipeline asks whether the build passed. A prompt edit, a moved threshold or a new knowledge release changes behaviour with no build at all, so each needs a lane of its own.

## Sort the change

| What changed | Lane | Review, and what it re-runs | Rollout |
| --- | --- | --- | --- |
| Code: tools, plumbing, tests | A - routine | Pull request and CI; the golden set scoped to changed paths | Canary on one capability, then the rest |
| Prompt: wording, examples | B - gated | The evaluation owner approves; full golden-set diff; the behaviour change named - what got stricter, what got looser | Shadow first, then on, dated |
| Threshold or rule | B - gated | As a prompt. A tolerance or a limit is policy, not configuration | Shadow first, then on |
| Model: a chosen swap, or a silent update you found | B - gated | Controls re-run, golden diff, routing tests, budget re-forecast (`references/model-swap.md`) | Shadow, then on, one capability at a time |
| Knowledge release, retrieval index or corpus | B - gated | The approved, versioned release; golden diff; a measurement break is announced | Shadow, then on. The previous release stays loadable |
| Manifest: a new irreversible effect, a raised tier, a key version, a taint or timeout flag | C - windowed | Architect and security review, recorded; adversarial set and drills re-run | A change window, alone, with the re-audit date set |
| A raised autonomy rung | C - windowed | The audited level already matches; everything re-runs | Never in the same change as anything else |

The lane is chosen by what could change silently and how far the effects reach. Never by who is asking or how small the diff looks.

## Rules

- **One kind of change per release.** A prompt edit inside a code release makes the later regression unattributable.
- **Each of the six is a versioned artefact.** A prompt, a rule file, a model pin and a knowledge release have a version, an owner and a previous version that still loads. If one of them lives in a database field or a console, that is the first finding.
- **The pipeline picks the lane, not the author.** A diff that touches a prompt, rule, pin, release or manifest file leaves lane A by itself. Check where that is enforced, with `path:line`.
- **Compare by slice.** A golden-set diff reports each slice - by case type, risk class, language, customer segment - and the worst one decides. An average that improved over a slice that fell is a regression.
- **Shadow ends in a decision.** Before it starts, write the volume it must reach, the agreement it must show and the date it ends. Shadow acts on nothing.
- **Promotion to shadow and promotion to on are two approvals.** The artefact tested is the artefact promoted, by digest.
- **The way back is rehearsed.** Re-point to the previous version and revert the cache namespace with it. A key-version bump is never rolled back blind: reconcile runs in flight first.
- **Every lane ends in a release record** naming which of the six moved, the versions before and after, the cache namespace it bumped, and the shadow result.

## The release record

```
release            : [capability] [date]
moved              : code | prompt | threshold/rule | model | knowledge | manifest      (one of the six; a rung change is recorded at gate 9, not here)
from -> to         : [version or digest] -> [version or digest]
lane               : A | B | C        chosen by: [the pipeline rule, path:line | a person - finding]
re-run             : [golden diff by slice: worst slice, delta] [controls] [routing tests] [drills]
behaviour change   : stricter: [...]   looser: [...]
shadow             : [runs, agreement, exit criteria met | not run - why]
way back           : [previous version, loads: yes/no, last rehearsed]
approved           : shadow ______   on ______
```

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/#release
