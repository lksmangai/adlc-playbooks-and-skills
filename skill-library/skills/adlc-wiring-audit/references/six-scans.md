# The six scans

Each is a count. The first three say whether controls are wired at all; the last three say where the blast radius is. Adapt directory names to the repository.

| # | Scan | Run | The number means |
| --- | --- | --- | --- |
| 1 | Control call sites | `python3 scripts/call_sites.py <controls-dir> --root <src>`. If the repository has its own `wiring_coverage.py`, prefer it: it also proves reachability from an entrypoint | Zero call sites is a control that is documentation with a test suite. A control file the script cannot parse is listed as such and never counted as wired |
| 2 | Irreversible actions | `grep -rnE "\.(write\|update\|delete\|create\|insert\|upsert\|send\|submit\|post\|put\|patch\|execute\|commit\|charge\|approve)\(" <adapters>` | For each: is there an idempotency key and an approval check on the same path? The second is the finding |
| 3 | Egress paths | List HTTP, RPC and socket clients from the lockfile, then grep for each outside the gateway module | More than one way out is a second door, with the redaction on the wrong one |
| 4 | Prompt-held policy | `grep -rniE "max_\|limit\|allow\|api[_-]?key\|threshold" <prompts>` | Any hit is policy that can be argued with |
| 5 | Untrusted ingress | `grep -rnE "retriev\|search_result\|tool_output" <src>` | Is it marked as data where it enters a prompt? Unmarked ingress is the precondition for injection |
| 6 | Authority scope | `grep -rnE "role\|scope\|policy_arn" <src> <deploy>` plus the deployment manifest | Permissions held minus permissions used is the excess |

## Report format

```
# Wiring audit - [repository] - [date] - commit [sha]
Scan 1  controls: [n] modules, [m] with zero call sites        cmd: ...
  - controls/budget.py        0 call sites        -> grade 1
  - controls/validator.py     3 (runner.py:88, ...) -> grade 2
Scan 2  irreversible calls: [n]; without key: [a]; without approval on path: [b]
  - adapters/policy.py:142 file()   key: yes (line 139)   approval: NOT ON PATH
Scan 3  egress clients outside gateway: [n]
...
Wiring coverage: [wired controls] / [declared controls] = [x]%
First three fixes, by blast radius: ...
Could not determine: ...
```

## Also look for: knowledge that nothing reads

A rule book, a knowledge base or a policy store can be filled, displayed and edited while the list handed to the model at run time is empty. It is the same defect as an unwired control, and it hides better, because the screen looks complete.

- Find where grounding is assembled for a model call. Is the list built from the store, or fixed?
- Run one case and read the decision log: which passages was the model shown, and with what score? No record means no evidence.
- Ask for an unrelated case. It should retrieve nothing. Returning the nearest passage regardless is worse than returning none.
- Edit a shared rule set. Does the screen say which other agents the edit changes?

Go deeper: https://agentic-ai-dev-playbook.netlify.app/#preflight
