# The six scans

Each is a count. The first three say whether controls are wired at all; the last three say where the blast radius is. Adapt directory names to the repository.

| # | Scan | Run | The number means |
| --- | --- | --- | --- |
| 1 | Control call sites | `python3 scripts/call_sites.py <controls-dir> --root <src>`. If the repository has its own `wiring_coverage.py`, prefer it: it also proves reachability from an entrypoint | Zero call sites is a control that is documentation with a test suite. A control file the script cannot parse is listed as such and never counted as wired |
| 2 | Irreversible actions | Command 2 below | For each: is there an idempotency key and an approval check on the same path? The second is the finding |
| 3 | Egress paths | List HTTP, RPC and socket clients from the lockfile, then grep for each outside the gateway module | More than one way out is a second door, with the redaction on the wrong one |
| 4 | Prompt-held policy | Command 4 below | Any hit is policy that can be argued with |
| 5 | Untrusted ingress | Command 5 below | Is it marked as data where it enters a prompt? Unmarked ingress is the precondition for injection |
| 6 | Authority scope | Command 6 below plus the deployment manifest | Permissions held minus permissions used is the excess |

The commands, to copy. They are written here and not in the table because a table cell cannot hold the `|` they need:

```sh
# 2
grep -rnE "\.(write|update|delete|create|insert|upsert|send|submit|post|put|patch|execute|commit|charge|approve)\(" <adapters>
# 4
grep -rniE "max_|limit|allow|api[_-]?key|threshold" <prompts>
# 5
grep -rnE "retriev|search_result|tool_output" <src>
# 6
grep -rnE "role|scope|policy_arn" <src> <deploy>
```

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

## Also look for: wiring that lives in configuration

The scripts read source. A control that is switched on by a registry entry, a tool list, a policy file, a feature flag or an environment variable is wired in a place they do not look. For each control that depends on one:

| Ask | Finding when |
| --- | --- |
| Where is the value, in each environment? | It is set in test and absent, or different, in production |
| What happens when the value is missing or unreadable? | The control is skipped. A missing setting must fail closed, at start-up |
| Who can change it, and does a change go through review? | It can be flipped in a console with no record, or by the agent's own credentials |
| Is there a test with it switched off? | Nothing fails when the control is disabled |
| Does the registry enforce what it registers? | A tool or agent can be added to the list without its contract being checked |
| Do the tool bindings match the manifest? | A tool the manifest does not grant is reachable through a server, a plug-in or a default |

Report each as wired-by-configuration, with the file and key, never as wired. Coverage counts it only when the production value is shown and the switched-off test exists.

## Also look for: knowledge that nothing reads

A rule book, a knowledge base or a policy store can be filled, displayed and edited while the list handed to the model at run time is empty. It is the same defect as an unwired control, and it hides better, because the screen looks complete.

- Find where grounding is assembled for a model call. Is the list built from the store, or fixed?
- Run one case and read the decision log: which passages was the model shown, and with what score? No record means no evidence.
- Ask for an unrelated case. It should retrieve nothing. Returning the nearest passage regardless is worse than returning none.
- Edit a shared rule set. Does the screen say which other agents the edit changes?

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#preflight
