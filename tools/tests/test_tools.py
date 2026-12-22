#!/usr/bin/env python3
"""The two repository checkers are tested the way they test: one planted defect, one named failure.

  python3 -m unittest discover -s tools/tests -v
"""
import os, pathlib, shutil, subprocess, sys, tempfile, unittest, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


class Copy(unittest.TestCase):
    tool = None

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-repo-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.repo = self.tmp / "repo"
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns("__pycache__", ".git", "*.png"))

    def run_(self):
        arg = self.repo / "playbooks" if self.tool == "check_playbooks.py" else self.repo
        r = subprocess.run([sys.executable, str(ROOT / "tools" / self.tool), str(arg)], env=ENV, capture_output=True, text=True, timeout=120)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def expect(self, needle):
        r = self.run_()
        self.assertEqual(r.returncode, 1, r.stdout[-500:]); self.assertIn(needle, r.stdout)

    def edit(self, rel, old, new, count=1):
        p = self.repo / rel; t = p.read_text(encoding="utf-8")
        self.assertIn(old, t, f"fixture drifted: {old!r} not in {rel}")
        p.write_text(t.replace(old, new, count), encoding="utf-8")

    def test_as_shipped_passes_and_is_left_untouched(self):
        before = sorted(str(p.relative_to(self.repo)) for p in self.repo.rglob("*"))
        r = self.run_()
        self.assertEqual(r.returncode, 0, r.stdout[-800:])
        self.assertEqual(before, sorted(str(p.relative_to(self.repo)) for p in self.repo.rglob("*")))


class Playbooks(Copy):
    tool = "check_playbooks.py"

    def test_all_nine_documents_are_checked(self):
        r = self.run_()
        self.assertIn("9 playbooks checked", r.stdout); self.assertIn("discoveryplaybook", r.stdout)
    OPS = "playbooks/opsplaybook/index.html"

    def test_figure_out_of_sequence(self):
        self.edit(self.OPS, 'id="fig-5"', 'id="fig-55"')
        self.expect("figure ids are not 1..")

    def test_menu_entry_out_of_page_order(self):
        self.edit(self.OPS, '<a href="#skills">Skills for this playbook</a>', '')
        self.edit(self.OPS, '<a href="#terms">Key terms</a>', '<a href="#terms">Key terms</a><a href="#skills">Skills for this playbook</a>')
        self.expect('menu entry "Skills for this playbook" is listed after a section that comes later on the page')

    def test_figure_missing_from_the_index(self):
        self.edit(self.OPS, '<li><a href="#fig-7">', '<li><a href="#fig-8">')
        self.expect("index omits or misorders")

    def test_wrong_index_count(self):
        self.edit(self.OPS, "Figures in this playbook (", "Figures in this playbook (9")
        self.expect("index says")

    def test_link_to_a_section_another_playbook_does_not_have(self):
        self.edit("playbooks/qaplybook/index.html", "engineering-playbook.netlify.app/#failable", "engineering-playbook.netlify.app/#nosuch")
        self.expect("no such section")

    def test_link_that_names_the_wrong_lesson(self):
        self.edit(self.OPS, '<a href="#policychain">Lesson 13 ', '<a href="#policychain">Lesson 03 ')
        self.expect("says 03 but #policychain is in section 13")

    def test_unbalanced_structure(self):
        self.edit(self.OPS, "</figure>", "")
        self.expect("<figure> opened")


class Links(Copy):
    tool = "check_links.py"

    def test_playbook_link_to_a_file_that_is_not_here(self):
        shutil.rmtree(self.repo / "skill-library/skills/adlc-debug")
        self.expect("links to skill-library/skills/adlc-debug, which is not in the repository")

    def test_skill_link_to_a_section_the_playbook_lost(self):
        self.edit("playbooks/devplaybook/index.html", 'id="profile"', 'id="profile-renamed"')
        self.expect("links to #profile, which the dev-playbook page does not have")

    def test_stale_package(self):
        p = self.repo / "skill-library/skills/adlc-debug/SKILL.md"; p.write_text(p.read_text() + "\nA change nobody packaged.\n")
        self.expect("adlc-debug.skill is out of date")

    def test_missing_and_extra_packages(self):
        (self.repo / "skill-library/dist/adlc-debug.skill").rename(self.repo / "skill-library/dist/adlc-gone.skill")
        r = self.run_()
        self.assertIn("adlc-debug.skill is missing", r.stdout); self.assertIn("adlc-gone.skill has no skill folder", r.stdout)

    def test_library_zip_that_no_longer_matches_the_folder(self):
        self.edit("skill-library/CHANGELOG.md", "204 tests in this folder", "999 tests in this folder")
        self.expect("is out of date (CHANGELOG.md)")

    def test_a_playbook_that_states_the_wrong_number_of_skills(self):
        self.edit("playbooks/opsplaybook/index.html", "TWENTY-SEVEN SKILLS", "TWENTY-SIX SKILLS")
        self.expect("playbooks/opsplaybook says TWENTY-SIX skills; the library has 27")

    def test_library_zip_of_another_version(self):
        z = next((self.repo / "skill-library/dist").glob("adlc-skills-*.zip")); z.rename(z.with_name("adlc-skills-0.0.1.zip"))
        self.expect("should hold exactly adlc-skills-")

    def test_grid_names_that_the_audit_sheet_does_not_use(self):
        self.edit("skill-library/skills/adlc-readiness-audit/scripts/grid.py", '"Context & memory"', '"Context & recall"')
        r = self.run_()
        self.assertIn("'Context & recall', which the audit sheet does not use", r.stdout)


del Copy   # the base class holds no tests of its own to run

if __name__ == "__main__":
    unittest.main()
