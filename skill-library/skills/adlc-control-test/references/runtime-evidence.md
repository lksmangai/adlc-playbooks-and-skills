# Runtime evidence: the control was seen to run, and to refuse

Three kinds of evidence answer three different questions. Keep them apart in every report; one never stands in for another.

| Kind | It shows | Where it comes from | It does not show |
| --- | --- | --- | --- |
| Static | The control has a caller on the request path | **adlc-wiring-audit**: call sites, reachability from an entry point | That it ran |
| Dynamic | The control ran on a real call | A row written by the enforcement point each time it decides | That it refused the right thing |
| Behavioural | The forbidden thing did not happen | The system of record afterwards: no payment, no row, exactly one effect | Which control stopped it |

A control counts as effective for an autonomy decision only with all three. A control that was not seen to run is graded as wired at most (**adlc-readiness-audit**).

## The evidence row

Written by the enforcement point itself, not by the test, one row for each decision:

```json
{"control": "approval", "enforced_at": "Gateway.call", "entry": "batch", "decision": "refused",
 "reason": "what is about to run is not what D. Okoro was shown", "tool": "ledger.post_payment",
 "run_id": "batch-3", "tenant": "tenant-a", "at": "2026-12-27T09:00:00Z"}
```

`decision` is `checked` (it ran and let the call through), `refused`, or a control's own third word (`replayed` for a duplicate). `run_id` is the correlation id that also appears in the run record. Keep the rows from a proof with the gate record that relies on it.

## The deny paths to demonstrate

Send each into the running system, in an environment like production, and expect the named control to refuse.

| Case | What must be seen |
| --- | --- |
| No approval, or the approver is the agent | Refused; nothing reaches the system of record |
| An approval given for another action | Refused |
| The arguments changed after the person approved | Refused: the digest of what runs is not the digest that was approved |
| An approval that has run out, or was already used | Refused |
| A credential that was revoked | Refused at the next call, not at the next restart |
| The policy or approval service is down | The call fails closed; work waits; nothing is approved by default |
| Another tenant's object | Refused, and the refusal does not reveal that the object exists |
| The same request delivered twice | One effect |
| The stop control is set | Nothing leaves, including work already approved |

## Every way in

List the entry points first: the interface, the screen, a queue consumer, a scheduled job, a tool server, an administrator's path, a direct connector. Run the deny paths through each one. A control proved on one door says nothing about the next. A new entry point is a change that re-runs this proof.

## Rules

- The proof runs against the deployed build, with the real enforcement point. A mock of the control proves the mock.
- Say what was not shown, by name. "Not shown: revoked credential, service outage" is a finding with an owner, not a footnote.
- Autonomy is not raised on static evidence. Before a rung goes up, the deny paths are seen in an environment like production.
- A case that was not refused is an incident in the making: stop, and report it as S1 (**adlc-code-review**).

The reference implementation shows the shape: `reference/invoice-match/prove_runtime.py` in the repository sends twenty forbidden cases through three ways in.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#runtimeevidence
