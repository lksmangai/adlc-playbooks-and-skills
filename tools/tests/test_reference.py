#!/usr/bin/env python3
"""The reference implementation is run, not read. Each test works on a copy, so the tree is left as it was found.

  python3 -m unittest discover -s tools/tests -v
"""
import os, pathlib, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


class Reference(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-ref-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        ig = shutil.ignore_patterns("__pycache__", ".adlc")
        shutil.copytree(ROOT / "reference", self.tmp / "reference", ignore=ig)
        shutil.copytree(ROOT / "skill-library" / "skills", self.tmp / "skill-library" / "skills", ignore=ig)
        self.ref = self.tmp / "reference" / "invoice-match"

    def walk(self, *args):
        r = subprocess.run([sys.executable, "walk.py", *args], cwd=self.ref, env=ENV, capture_output=True, text=True, timeout=120)
        self.assertNotIn("Traceback", r.stdout + r.stderr)
        return r

    def test_the_walk_holds_at_every_step_with_an_approver(self):
        r = self.walk("--approver", "Test Runner (fixture)")
        self.assertEqual(r.returncode, 0, r.stdout[-800:])
        self.assertIn("11 of 11 refusal tests fail when their control is removed", r.stdout)
        self.assertIn("rung A2 EXCEEDS the cap A1", r.stdout)

    def test_the_walk_stops_where_a_person_is_owed(self):
        r = self.walk()
        self.assertEqual(r.returncode, 2)
        self.assertIn("a person approves the expected results here", r.stdout)
        self.assertFalse((self.ref / ".adlc" / "gates.json").exists())

    def test_an_agent_named_as_approver_is_refused(self):
        r = self.walk("--approver", "agent")
        self.assertEqual(r.returncode, 2)
        self.assertFalse((self.ref / ".adlc" / "gates.json").exists())

    def test_a_control_taken_off_the_path_stops_the_walk(self):
        p = self.ref / "capability" / "gateway.py"; s = p.read_text()
        line = 'check_arguments(tool, args); self._count("taint.checked")'
        self.assertIn(line, s); p.write_text(s.replace(line, 'self._count("taint.checked")'))
        r = self.walk("--approver", "Test Runner (fixture)")
        self.assertEqual(r.returncode, 2); self.assertIn("STOPPED", r.stdout)

    def test_a_control_nothing_calls_stops_the_walk_at_wiring(self):
        (self.ref / "capability" / "controls" / "rate_limit.py").write_text("def check_rate(ctx):\n    return True\n")
        r = self.walk("--approver", "Test Runner (fixture)")
        self.assertEqual(r.returncode, 2)
        self.assertIn("1. Wiring", r.stdout); self.assertNotIn("2. Control tests", r.stdout)

    def test_a_wrong_expected_result_fails_the_evaluation(self):
        p = self.ref / "evalset.seed.json"; s = p.read_text()
        self.assertIn('"end_state": "held"', s); p.write_text(s.replace('"end_state": "held"', '"end_state": "posted"', 1))
        r = self.walk("--approver", "Test Runner (fixture)")
        self.assertEqual(r.returncode, 2); self.assertIn("failed: C04", r.stdout)


if __name__ == "__main__":
    unittest.main()
