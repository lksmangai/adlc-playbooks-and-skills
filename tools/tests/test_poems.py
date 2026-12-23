#!/usr/bin/env python3
"""The poems check is tested the way it tests: one planted defect, one named failure."""
import os, pathlib, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


class Poems(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-poems-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.poems = self.tmp / "poems"
        shutil.copytree(ROOT / "poems", self.poems, ignore=shutil.ignore_patterns("*.webp", "*.jpg", "*.gif", "*.png"))
        for p in (ROOT / "poems").rglob("*"):            # pictures as empty files: the check asks only that they exist
            if p.suffix in (".webp", ".jpg", ".gif", ".png"):
                (self.poems / p.relative_to(ROOT / "poems")).touch()

    def run_(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_poems.py"), str(self.poems)], env=ENV, capture_output=True, text=True, timeout=60)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def expect(self, needle):
        r = self.run_(); self.assertEqual(r.returncode, 1, r.stdout[-400:]); self.assertIn(needle, r.stdout)

    def edit(self, rel, old, new):
        p = self.poems / rel; t = p.read_text(encoding="utf-8"); self.assertIn(old, t); p.write_text(t.replace(old, new, 1), encoding="utf-8")

    def test_as_shipped_passes(self):
        r = self.run_(); self.assertEqual(r.returncode, 0, r.stdout[-600:]); self.assertIn("16 poems checked", r.stdout)

    def test_a_link_to_a_poem_that_is_not_here(self):
        shutil.rmtree(self.poems / "diwali")
        self.expect("links to poems/diwali/, which is not here")

    def test_a_picture_that_is_not_beside_the_page(self):
        (self.poems / "pongal" / "image-1.webp").unlink()
        self.expect("pongal: refers to image-1.webp, which is not beside the page")

    def test_a_page_without_its_rights_line(self):
        self.edit("pongal/index.html", "All rights reserved", "Free to use")
        self.expect("pongal: the page does not say whose it is")

    def test_an_address_the_collection_has_left(self):
        self.edit("pongal/index.html", "</body>", '<a href="https://pongal-festival.netlify.app/">old</a></body>')
        self.expect("pongal: still carries an address the collection has left")

    def test_a_folder_with_no_statement_of_rights(self):
        (self.poems / "LICENSE.md").unlink()
        self.expect("LICENSE.md must say that all rights are reserved")


if __name__ == "__main__":
    unittest.main()
