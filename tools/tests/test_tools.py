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
        r = subprocess.run([sys.executable, str(ROOT / "tools" / self.tool), str(arg)], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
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
        self.assertIn("10 playbooks checked", r.stdout); self.assertIn("discovery-playbook", r.stdout)
    OPS = "playbooks/operations-playbook/index.html"

    def test_a_folder_named_differently_from_its_site(self):
        self.edit(self.OPS, 'rel="canonical" href="https://lksmangai.github.io/adlc-playbooks-and-skills/operations-playbook/"', 'rel="canonical" href="https://lksmangai.github.io/adlc-playbooks-and-skills/ops/"')
        self.expect('a folder carries the name of the path it is published at')

    def test_a_page_without_a_main_landmark(self):
        self.edit(self.OPS, '<main', '<div', count=1)
        self.expect("<main> landmarks; it needs exactly one")

    def test_a_heading_that_skips_a_level(self):
        p = self.repo / self.OPS; t = p.read_text(encoding="utf-8")
        p.write_text(t.replace("</h1>", "</h1><h4>Dropped in</h4>", 1), encoding="utf-8")
        self.expect('heading "Dropped in" is level 4 after level 1')

    def test_a_reading_time_the_words_do_not_support(self):
        import re
        p = self.repo / self.OPS; t = p.read_text(encoding="utf-8")
        new, n = re.subn(r"About [^<]{1,12}? hours? to read in full", "About 1 hour to read in full", t, count=1)
        self.assertEqual(n, 1); p.write_text(new, encoding="utf-8")
        self.expect("rounded up to the half hour")

    def test_a_licence_named_and_not_shipped(self):
        (self.repo / "playbooks" / "operations-playbook" / "LICENSE.txt").unlink()
        self.expect("the page links to LICENSE.txt and the folder does not hold it")

    def test_a_sitemap_date_the_page_does_not_share(self):
        self.edit("playbooks/measurement-playbook/sitemap.xml", "<lastmod>2026-12-29", "<lastmod>2026-12-23")
        self.expect("sitemap.xml says the page last changed on 2026-12-23 and the page says 2026-12-29")

    def test_a_footer_month_older_than_the_page(self):
        self.edit("playbooks/qa-playbook/index.html", '<time datetime="2026-12">', '<time datetime="2026-11">')
        self.expect("the footer says 2026-11 and the page metadata says it last changed on 2026-12-29")

    def test_a_page_with_no_edition_line(self):
        self.edit(self.OPS, "Edition ", "Printing ")
        self.expect("no edition line")

    def test_a_linked_figure_marked_as_one_image(self):
        import re
        p = self.repo / self.OPS; t = p.read_text(encoding="utf-8")
        m = re.search(r'<svg\b[^>]*role="group"[^>]*>', t); self.assertTrue(m, "fixture drifted: no linked figure")
        p.write_text(t[:m.start()] + m.group(0).replace('role="group"', 'role="img"') + t[m.end():], encoding="utf-8")
        self.expect('a figure marked role="img" has links in it')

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
        self.edit("playbooks/qa-playbook/index.html", "adlc-playbooks-and-skills/engineering-playbook/#failable", "adlc-playbooks-and-skills/engineering-playbook/#nosuch")
        self.expect("no such section")

    def test_link_that_names_the_wrong_lesson(self):
        self.edit(self.OPS, '<a href="#policychain">Lesson 13 ', '<a href="#policychain">Lesson 03 ')
        self.expect("says 03 but #policychain is in section 13")

    def test_unbalanced_structure(self):
        self.edit(self.OPS, "</figure>", "")
        self.expect("<figure> opened")


class Links(Copy):
    tool = "check_links.py"

    def test_an_artefact_listed_in_the_playbook_and_not_in_the_skill(self):
        self.edit("skill-library/skills/adlc/references/artefacts.md", "AR-07", "AR-77")
        self.expect("the artefact register differs between the Engineering playbook and skills/adlc/references/artefacts.md")

    def test_a_framework_mapped_on_the_front_door_and_not_in_the_skill(self):
        p = self.repo / "skill-library/skills/adlc/references/crosswalk.md"; t = p.read_text(encoding="utf-8")
        row = next(l for l in t.splitlines() if l.startswith("| The DORA AI capabilities model"))
        p.write_text(t.replace(row + "\n", ""), encoding="utf-8")
        self.expect("the published-frameworks table differs between the front door and skills/adlc/references/crosswalk.md")

    def test_checksums_that_do_not_match_the_files(self):
        p = self.repo / "skill-library/dist/SHA256SUMS"; p.write_text(p.read_text().replace("a", "b", 1))
        self.expect("SHA256SUMS is missing or does not match")

    def test_playbook_link_to_a_file_that_is_not_here(self):
        shutil.rmtree(self.repo / "skill-library/skills/adlc-debug")
        self.expect("links to skill-library/skills/adlc-debug, which is not in the repository")

    def test_skill_link_to_a_section_the_playbook_lost(self):
        self.edit("playbooks/dev-playbook/index.html", 'id="profile"', 'id="profile-renamed"')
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
        self.edit("playbooks/operations-playbook/index.html", "THIRTY-ONE SKILLS", "TWENTY-SIX SKILLS")
        self.expect("playbooks/operations-playbook says TWENTY-SIX skills; the library has 31")

    def test_a_guide_that_states_a_count_the_tree_does_not_have(self):
        self.edit("docs/getting-started.md", "Fifteen skills call", "Fourteen skills call")
        self.expect("docs/getting-started.md should say fifteen and eighteen")

    def test_a_skill_left_off_the_map(self):
        self.edit("docs/how-they-fit.md", "`adlc-go-live`", "the go-live skill")
        self.expect("docs/how-they-fit.md has no row for adlc-go-live")

    def test_a_section_an_edition_added_that_its_reference_no_longer_links_to(self):
        self.edit("skill-library/skills/adlc-modernise/references/canonical-model.md", "/#canonical", "/#routing")
        self.expect("modernise-or-overlay-or-replace#canonical and adlc-modernise/references/canonical-model.md: the reference does not end in a link to that section")

    def test_an_address_listed_as_moved_that_is_still_published(self):
        self.edit("tools/moved.json", '"new-year-2027"', '"qa-playbook"')
        self.expect("tools/moved.json says qa-playbook has moved")

    def test_a_guide_that_quotes_a_routing_figure_nobody_measured(self):
        self.edit("skill-library/tests/results/measured.json", '"passed": 260', '"passed": 259')
        self.expect('docs/getting-started.md does not quote the measured routing figure ("259 of 261"')

    def test_a_behaviour_record_with_an_output_missing(self):
        (self.repo / "skill-library/tests/results/behaviour-2026-12-27/batch-without-2.md").unlink()
        self.expect("task 'batch' has 2 output(s) without the skill")

    def test_an_evaluation_record_with_an_answer_missing(self):
        (self.repo / "skill-library/tests/results/evaluation-2026-12-27/answers/haiku-with-2/swap.md").unlink()
        self.expect("run 'haiku-with-2' has no answer for swap")

    def test_the_change_impact_report_names_what_moves(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "impact.py"), "--files", "skill-library/skills/adlc-measure/SKILL.md",
                            "skill-library/skills/adlc-measure/scripts/claims.py", "playbooks/qa-playbook/index.html"], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        for needle in ("adlc-measure", "measure again", "qa-playbook", "claims.py", "tools/sitemaps.py"):
            self.assertIn(needle, r.stdout)
        self.assertEqual(subprocess.run([sys.executable, str(ROOT / "tools" / "impact.py"), "--nonsense"], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace").returncode, 1)

    def test_a_guide_nothing_links_to(self):
        (self.repo / "docs" / "orphan.md").write_text("# A guide nobody can find\n", encoding="utf-8")
        self.expect("docs/orphan.md is linked from neither README.md nor another guide")

    def test_a_new_section_missing_from_its_page_menu(self):
        self.edit("playbooks/engineering-playbook/index.html", '<a href="#applicability">', '<a href="#controlregister">')
        self.expect("engineering-playbook: the section #applicability is listed in docs/editions.json for 2.3.0 and is not in the page's side menu")

    def test_a_data_file_in_another_shape_is_named_not_a_traceback(self):
        self.edit("docs/editions.json", '"editions": {', '"editions": [], "was": {')
        self.expect("docs/editions.json cannot be read")

    def test_library_zip_of_another_version(self):
        z = next((self.repo / "skill-library/dist").glob("adlc-skills-*.zip")); z.rename(z.with_name("adlc-skills-0.0.1.zip"))
        self.expect("should hold exactly adlc-skills-")

    def test_grid_names_that_the_audit_sheet_does_not_use(self):
        self.edit("skill-library/skills/adlc-readiness-audit/scripts/grid.py", '"Context & memory"', '"Context & recall"')
        r = self.run_()
        self.assertIn("'Context & recall', which the audit sheet does not use", r.stdout)

    def test_a_gate_or_grade_named_differently_in_a_skill_and_a_playbook(self):
        self.edit("skill-library/skills/adlc-gate-record/references/nine-gates.md", "| 6 Data readiness |", "| 6 Data sign-off |")
        self.edit("skill-library/skills/adlc-readiness-audit/scripts/grid.py", '"evidenced"', '"zz-shown"')
        r = self.run_()
        self.assertIn("calls gate 6 'Data sign-off', which the Engineering playbook does not", r.stdout)
        self.assertIn("WORD has 'zz-shown', which the audit sheet does not use", r.stdout)

    def test_something_shaped_like_a_credential_outside_the_skills(self):
        self.edit("docs/getting-started.md", "# Getting started", "# Getting started\n\ntoken = '" + "a1B2" * 6 + "'")
        r = self.run_()
        self.assertIn("docs/getting-started.md contains something shaped like a credential", r.stdout)


class ReleaseCheck(unittest.TestCase):
    def test_what_was_not_run_is_never_reported_as_passed(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "release_check.py"), "--quick"], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        self.assertNotIn("Traceback", r.stderr); self.assertEqual(r.returncode, 0, r.stdout)
        tests = [l for l in r.stdout.splitlines() if l.startswith(("Skill library tests", "Repository tests"))]
        self.assertEqual(len(tests), 2); self.assertTrue(all("NOT RUN" in l and "PASS" not in l for l in tests), r.stdout)
        self.assertEqual(subprocess.run([sys.executable, str(ROOT / "tools" / "release_check.py"), "--fast"], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace").returncode, 1)


class Package(unittest.TestCase):
    def test_asking_for_help_packages_nothing(self):
        tool, sums = ROOT / "skill-library" / "tools" / "package.py", ROOT / "skill-library" / "dist" / "SHA256SUMS"
        before = (sums.read_bytes(), sums.stat().st_mtime_ns) if sums.exists() else None
        r = subprocess.run([sys.executable, str(tool), "--help"], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        self.assertEqual(r.returncode, 0); self.assertIn("--seal", r.stdout); self.assertNotIn("packaged and verified", r.stdout)
        self.assertNotEqual(subprocess.run([sys.executable, str(tool), "--sael"], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60).returncode, 0)
        self.assertEqual(before, (sums.read_bytes(), sums.stat().st_mtime_ns) if sums.exists() else None, "dist/ was rebuilt by a request for help")


class Archive(unittest.TestCase):
    """A copy handed to someone carries a list of what it holds and what was left out on purpose."""

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-arc-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.repo = self.tmp / "repo"; (self.repo / "tools").mkdir(parents=True); (self.repo / "poems").mkdir(); (self.repo / "docs").mkdir()
        shutil.copy(ROOT / "tools" / "archive.py", self.repo / "tools" / "archive.py")
        for f, t in (("README.md", "read me"), ("docs/a.md", "a"), ("poems/p.html", "p")):
            (self.repo / f).write_text(t)
        g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *a], cwd=self.repo, check=True, capture_output=True)
        g("init", "-q"); g("add", "-A"); g("commit", "-qm", "base")

    def run_(self, *args):
        r = subprocess.run([sys.executable, str(self.repo / "tools" / "archive.py"), *map(str, args)], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def test_a_copy_with_a_folder_left_out_says_so_and_checks_clean(self):
        z = self.tmp / "copy.zip"
        r = self.run_("make", z, "--without", "poems")
        self.assertEqual(r.returncode, 0, r.stderr); self.assertIn("left out on purpose: poems", r.stdout)
        with zipfile.ZipFile(z) as f:
            self.assertNotIn("poems/p.html", f.namelist()); self.assertIn("ARCHIVE-MANIFEST.json", f.namelist())
        r = self.run_("check", z)
        self.assertEqual(r.returncode, 0, r.stdout); self.assertIn("Left out on purpose: poems", r.stdout)

    def test_a_copy_that_lost_or_changed_a_file_is_not_the_copy_that_was_made(self):
        z = self.tmp / "copy.zip"; self.run_("make", z)
        out = self.tmp / "x"; out.mkdir()
        with zipfile.ZipFile(z) as f:
            f.extractall(out)
        self.assertEqual(self.run_("check", out).returncode, 0)
        (out / "docs" / "a.md").write_text("changed"); (out / "README.md").unlink(); (out / "new.txt").write_text("n")
        r = self.run_("check", out)
        self.assertEqual(r.returncode, 2)
        for needle in ("changed   docs/a.md", "missing   README.md", "not listed new.txt"):
            self.assertIn(needle, r.stdout)

    def test_a_copy_with_no_manifest_and_a_folder_that_is_not_there(self):
        plain = self.tmp / "plain.zip"
        with zipfile.ZipFile(plain, "w") as f:
            f.writestr("README.md", "x")
        r = self.run_("check", plain); self.assertEqual(r.returncode, 1); self.assertIn("was not made with archive.py", r.stderr)
        self.assertEqual(self.run_("make", self.tmp / "y.zip", "--without", "nosuch").returncode, 1)
        self.assertEqual(self.run_("check", self.tmp / "nope.zip").returncode, 1)


del Copy   # the base class holds no tests of its own to run

if __name__ == "__main__":
    unittest.main()
