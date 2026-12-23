# Ratchets and enforcement modes

## A ratchet

For a rule the codebase does not yet meet everywhere: record today's violations in a baseline, fail the build on any new one, and let the list only shrink.

- The baseline file is a protected path.
- It is written only by the ratchet's own `--write-baseline` (or `--write-floors`) command, and that command refuses to grow it.
- Coverage, mutation score and test count may rise or hold. A diff that lowers one needs a named human waiver.
- A ratchet the same diff can lower is not a ratchet.

Good candidates: broad exception handlers; handlers that discard the error; blocking calls on the event loop; un-owned to-do markers; manifests missing a block; controls with no catalogue row; documents citing paths that do not exist.

## A new control is three changes in one pull request

The call site, the entry in the list of control names, and the catalogue row. One alone fails the build.

## Turning a control on: observe, then enforce

| Mode | Behaviour |
| --- | --- |
| `observe` | Counts and logs what would have been refused. Refuses nothing |
| `enforce` | Refuses |

- The counter increments identically in both modes. That is what makes a soak readable.
- A control gains its first caller in observe, soaks on its own switch, and moves to enforce on a dated decision record.
- A shared environment left in observe refuses to boot, or announces the switch at boot so the soak cannot go quiet.
- Budget ceilings are fail-closed in both modes.
- Every fail-open handler counts a `degraded` verdict at the point it decides to continue. Silence is not a verdict.

## A gate that does not block

List every non-blocking job by name beside the figure it produces. A `continue-on-error` gate reported as a gate is a claim nobody checked.

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/dev-playbook/#practicereg
