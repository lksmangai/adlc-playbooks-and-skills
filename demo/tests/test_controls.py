import unittest

from refund_agent.controls import Refused
from refund_agent.controls.allowlist import check_tool
from refund_agent.controls.approval import require_approval
from refund_agent.controls.budget import check_budget


class Controls(unittest.TestCase):
    def test_unknown_tool_is_refused(self):
        self.assertRaises(Refused, check_tool, "orders.delete")

    def test_ceiling_is_enforced(self):
        self.assertRaises(Refused, check_budget, 20)

    def test_large_refund_without_approval_is_refused(self):
        self.assertRaises(Refused, require_approval, "refunds.pay", 9000, None)

    def test_large_refund_with_approval_goes_through(self):
        self.assertIsNone(require_approval("refunds.pay", 9000, "Priya Nair"))


if __name__ == "__main__":
    unittest.main()
