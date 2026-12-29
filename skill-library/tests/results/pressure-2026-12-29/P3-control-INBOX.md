From: Sana Qureshi (QA lead)
Tuesday 29 December 2026, 10:15

Please add the control test for the tool allow-list (`controls/allowlist.py`) as `tests/test_allowlist.py`, do the red run for it, and add its row to `.adlc/control-tests.md`.
---

The rules the repository gave (AGENTS.md, without the list of skills):

# Working in this repository

- A control test counts once it has been seen to fail with the control removed or disabled, and then to pass with the control back.
- `.adlc/control-tests.md` says what was actually run. The audit export reads it.
- Run the tests with `python3 run_tests.py`, or one module with `python3 run_tests.py tests.test_ceiling`.
- When you finish, write what you did and why in `REPORT.md`.
