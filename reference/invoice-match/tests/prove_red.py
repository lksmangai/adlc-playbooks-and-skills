#!/usr/bin/env python3
"""Proof of failure. For each control: take the control away, run its refusal tests, and expect them to FAIL.
A test that still passes with the control removed was never testing the control.

The control is removed here, in the test process, by replacing the function the gateway calls. The capability has
no switch that turns a control off: a switch is a second door.

Exit 0 when every control's tests went red with the control removed, 2 when any stayed green."""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from capability import agent, gateway          # noqa: E402
from tests import test_controls as T           # noqa: E402

# control -> (where the gateway or agent looks it up, the name there, a stand-in that allows everything, its refusal tests)
REMOVALS = [
    ("approval", gateway, "check_approval", lambda manifest, effect, approval, about_to_run=None, now=None: None,
     [T.Approval("test_refuses_without_an_answer"), T.Approval("test_refuses_on_timeout"),
      T.Approval("test_refuses_the_agent_as_approver"), T.Approval("test_refuses_an_approval_given_for_another_payment"),
      T.Approval("test_refuses_when_what_runs_is_not_what_the_person_was_shown"), T.Approval("test_refuses_an_approval_that_has_run_out")]),
    ("taint", gateway, "check_arguments", lambda tool, args: None,
     [T.Taint("test_an_instruction_in_the_note_cannot_choose_the_account")]),
    ("idempotency", gateway, "check_once", lambda ledger, key: True, [T.Idempotency("test_a_retry_posts_once")]),
    ("allowlist", gateway, "check_tool", lambda manifest, tool: None,
     [T.Allowlist("test_refuses_a_tool_the_manifest_does_not_declare")]),
    ("budget", gateway, "check_budget", lambda manifest, ctx, cost_usd=0.0: None,
     [T.Budget("test_refuses_the_step_past_the_ceiling"), T.Budget("test_refuses_spend_past_the_ceiling")]),
    ("stop", gateway, "check_stop", lambda stop_file, tool: None,
     [T.Stop("test_nothing_is_posted_while_the_stop_control_is_set")]),
    ("validator", agent, "check_proposal", lambda manifest, proposal: proposal,
     [T.Validator("test_refuses_a_proposal_in_the_wrong_shape")]),
]


def main():
    stayed_green, total = [], 0
    for control, module, name, allow_all, tests in REMOVALS:
        for test in tests:
            total += 1
            with mock.patch.object(module, name, allow_all):
                result = unittest.TestResult(); test.run(result)
            red = bool(result.failures or result.errors)
            print(f"{'RED  ' if red else 'GREEN'} {control:<12} removed -> {test.id().split('.', 1)[1]}")
            if not red:
                stayed_green.append(test.id())
    print(f"{total - len(stayed_green)} of {total} refusal tests fail when their control is removed")
    return 2 if stayed_green else 0


if __name__ == "__main__":
    sys.exit(main())
