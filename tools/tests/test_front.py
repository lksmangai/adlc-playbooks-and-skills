#!/usr/bin/env python3
"""What a visitor meets first: the demo, its picture, the plugin files and the sections written for coding agents."""
import json, os, pathlib, re, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)


class Demo(unittest.TestCase):
    def test_it_shows_what_it_says_and_the_picture_is_that_output(self):
        r = run("demo/run.py"); self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, r"approval\.py +0 use\(s\)")
        self.assertIn("9000: done", r.stdout)
        sys.path.insert(0, str(ROOT / "demo"))
        try:
            import draw
        finally:
            sys.path.pop(0)
        self.assertEqual((ROOT / "demo" / "output.svg").read_text(encoding="utf-8"), draw.picture(r.stdout), "run python3 demo/draw.py")


class Plugin(unittest.TestCase):
    def test_the_marketplace_points_at_the_library_and_the_versions_agree(self):
        row, = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["plugins"]
        folder = ROOT / row["source"]; p = json.loads((folder / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(p["name"], row["name"]); self.assertEqual(p["version"], (folder / "VERSION").read_text().strip())


class Sections(unittest.TestCase):
    def test_every_section_the_skills_link_to_is_a_small_file(self):
        with tempfile.TemporaryDirectory() as t:
            r = run("tools/sections.py", t); self.assertEqual(r.returncode, 0, r.stderr)
            links = {m for f in (ROOT / "skill-library" / "skills").rglob("*.md") for m in re.findall(r"adlc-playbooks-and-skills/([a-z-]+)/#([\w-]+)", f.read_text(encoding="utf-8"))}
            self.assertGreater(len(links), 50)
            for book, sec in links:
                f = pathlib.Path(t, book, "md", sec + ".md"); self.assertTrue(f.is_file(), f"{book}#{sec}")
                text = f.read_text(encoding="utf-8"); self.assertGreater(len(text), 200, f.name); self.assertNotRegex(text, r"</?(div|td|p|span)\b")

    def test_no_pages_is_a_message(self):
        with tempfile.TemporaryDirectory() as t:
            r = run("tools/sections.py", t, "--playbooks", t); self.assertEqual(r.returncode, 1); self.assertNotIn("Traceback", r.stderr)


if __name__ == "__main__":
    unittest.main()
