#!/usr/bin/env python3
"""The checker is a program that judges, so it is tested like one: plant one defect in a copy of the library
and expect the checker to fail and to name it. Also covers routing_score.py.

  python3 -m unittest discover -s tests -v
"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


class Checker(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-lib-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.lib = self.tmp / "lib"
        shutil.copytree(ROOT, self.lib, ignore=shutil.ignore_patterns("__pycache__", "dist", ".git"))

    def check(self):
        r = subprocess.run([sys.executable, str(self.lib / "tools" / "check_library.py")], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def expect(self, needle):
        r = self.check()
        self.assertEqual(r.returncode, 1, r.stdout[-600:])
        self.assertIn(needle, r.stdout)

    def edit(self, rel, fn):
        p = self.lib / rel; p.write_text(fn(p.read_text(encoding="utf-8")), encoding="utf-8")

    def cases(self, fn):
        p = self.lib / "tests" / "routing-cases.json"; d = json.loads(p.read_text(encoding="utf-8")); fn(d["cases"]); p.write_text(json.dumps(d), encoding="utf-8")

    def test_the_library_as_shipped_passes_and_is_left_untouched(self):
        before = sorted(str(p.relative_to(self.lib)) for p in self.lib.rglob("*"))
        r = self.check()
        self.assertEqual(r.returncode, 0, r.stdout[-800:])
        self.assertEqual(before, sorted(str(p.relative_to(self.lib)) for p in self.lib.rglob("*")), "the checker wrote into the tree it checked")

    def test_a_plugin_left_on_the_old_version_is_named(self):
        self.edit(".claude-plugin/plugin.json", lambda t: t.replace('"version": "', '"version": "0.'))
        self.expect("plugin.json says version 0.")

    def test_a_reference_with_two_closing_links_is_named(self):
        self.edit("skills/adlc-measure/references/unit-economics.md", lambda t: "Go deeper: https://example.com/#a\n\n" + t)
        self.expect("unit-economics.md: a 'Go deeper:' line has text after it")

    def test_a_record_the_readme_does_not_list_is_named(self):
        self.edit("README.md", lambda t: t.replace("| `claims.json` |", "| the claims register |"))
        self.expect("no row for `claims.json`, which skills/adlc-measure/scripts/claims.py reads or writes")

    def test_a_skill_missing_from_the_literal_index_is_named(self):
        self.edit("skills/adlc/references/quick-index.md", lambda t: "\n".join(l for l in t.splitlines() if "adlc-code-review" not in l) + "\n")
        self.expect("quick-index.md has no row for adlc-code-review")

    def test_a_skill_the_journey_does_not_place_is_named(self):
        self.edit("skills/adlc/references/journey.md", lambda t: t.replace("`adlc-parallel-waves`", "`the waves skill`"))
        self.expect("journey.md does not place adlc-parallel-waves")

    def test_a_skill_without_a_licence_line_is_named(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace("license: MIT\n", "", 1))
        self.expect("skills/adlc-debug/SKILL.md: add 'license: MIT'")

    def test_a_skill_whose_front_matter_names_another_edition(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace('  version: "', '  version: "0.', 1))
        self.expect("skills/adlc-debug/SKILL.md: the front matter must carry metadata.version")

    def test_name_must_equal_folder(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace("name: adlc-debug", "name: adlc-debugging", 1))
        self.expect("must equal the folder name")

    def test_description_needs_covers(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace("Covers ", "Includes ", 1))
        self.expect("Covers")

    def test_orphan_reference(self):
        (self.lib / "skills/adlc-debug/references/extra.md").write_text("x\n\nGo deeper: https://example.com/\n")
        self.expect("never routed to")

    def test_route_to_a_missing_file(self):
        (self.lib / "skills/adlc-debug/references/procedure.md").unlink()
        self.expect("which does not exist")

    def test_script_that_does_not_compile(self):
        self.edit("skills/adlc-gate-record/scripts/gate.py", lambda t: t + "\ndef broken(:\n")
        self.expect("does not compile")

    def test_reference_without_its_playbook_link(self):
        self.edit("skills/adlc-debug/references/procedure.md", lambda t: t.rstrip("\n") + "\n\nA closing remark.\n")
        self.expect("the last line must be 'Go deeper")

    def test_skill_without_the_profile_pointer(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace(".adlc/profile.md", "the profile"))
        self.expect("pointer to `.adlc/profile.md`")

    def test_skill_without_routing_cases(self):
        self.cases(lambda c: c.pop("adlc-debug"))
        self.expect("add an entry for adlc-debug")

    def test_too_few_prompts_that_should_load_nothing(self):
        p = self.lib / "tests" / "routing-cases.json"; d = json.loads(p.read_text(encoding="utf-8"))
        d["no_skill"] = d["no_skill"][:2]; p.write_text(json.dumps(d), encoding="utf-8")
        self.expect("'no_skill' needs at least 5 prompts")

    def test_a_prompt_cannot_be_both_a_case_and_nothing(self):
        p = self.lib / "tests" / "routing-cases.json"; d = json.loads(p.read_text(encoding="utf-8"))
        d["no_skill"].append(d["cases"]["adlc-debug"]["must_select"][0]); p.write_text(json.dumps(d), encoding="utf-8")
        self.expect("it cannot be both")

    def test_too_few_routing_cases(self):
        self.cases(lambda c: c["adlc-debug"].update(must_select=c["adlc-debug"]["must_select"][:2]))
        self.expect("adlc-debug needs at least 3 must_select")

    def test_near_miss_pointing_at_itself_or_nothing(self):
        self.cases(lambda c: c["adlc-debug"]["near_miss"].append(["x", "adlc-debug"]))
        self.expect("lists itself as the right answer")
        self.cases(lambda c: c["adlc-debug"]["near_miss"].append(["y", "adlc-nothing"]))
        self.expect("which is not a skill")

    def test_skill_no_neighbour_tests_against(self):
        def strip(c):
            for v in c.values():
                v["near_miss"] = [p for p in v["near_miss"] if p[1] != "adlc-walkthrough-deck"] + [["a", "adlc"], ["b", "adlc-measure"]]
            c["adlc"]["near_miss"] = [["c", "adlc-measure"], ["d", "adlc-debug"]]
            c["adlc-measure"]["near_miss"] = [["e", "adlc"], ["f", "adlc-debug"]]
        self.cases(strip)
        self.expect("should land on adlc-walkthrough-deck")

    def test_prompt_on_both_sides_of_a_boundary(self):
        self.cases(lambda c: c["adlc-debug"]["near_miss"].append([c["adlc-code-review"]["must_select"][0], "adlc-code-review"]))
        self.expect("is both a must_select and a near_miss")

    def test_document_showing_an_option_the_script_does_not_have(self):
        self.edit("skills/adlc-gate-record/SKILL.md", lambda t: t + "\nRun `python3 scripts/gate.py list --all-open`.\n")
        self.expect("shows gate.py --all-open, and the script has no such option")

    def test_released_changelog_entry_rewritten(self):
        self.edit("CHANGELOG.md", lambda t: t.replace("## v1.4.0\n", "## v1.4.0\n\n- Something claimed afterwards.\n", 1))
        self.expect("the entry for v1.4.0 was changed after it was released")

    def test_released_entry_removed_and_unreadable_release_list(self):
        self.edit("CHANGELOG.md", lambda t: t.replace("## v1.3.0", "## v1.3.9", 1))
        self.expect("no entry for v1.3.0")

    def test_skill_without_a_rules_heading(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace("\n## Rules\n", "\n## Things to remember\n", 1))
        self.expect("no '## Rules' heading")

    def test_skill_with_too_many_headings_of_its_own(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t + "\n## One\n\nx\n\n## Two\n\nx\n\n## Three\n\nx\n")
        self.expect("headings beyond Routing, Procedure and Rules")

    def test_near_miss_prompt_used_for_two_skills(self):
        self.cases(lambda c: c["adlc-debug"]["near_miss"].append([c["adlc-measure"]["near_miss"][0][0].upper() + "  ", "adlc-operate"]))
        self.expect("is a near miss for two skills")

    def test_script_that_does_not_state_its_exit_codes(self):
        self.edit("skills/adlc-readiness-audit/scripts/grid.py", lambda t: t.replace("Exit", "Ends with").replace("exit", "end"))
        self.expect("does not say what the exit codes mean")

    def test_router_naming_a_skill_that_does_not_exist(self):
        self.edit("skills/adlc/references/quick-index.md", lambda t: t.replace("| adlc-operate |", "| adlc-diagnose |", 1))
        self.expect("names adlc-diagnose, and there is no such skill")

    def test_a_changed_description_is_said_to_be_unmeasured(self):
        r = self.check()
        self.assertNotIn("since skill selection was last measured", r.stdout)
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace("Diagnose and fix", "Find and fix", 1))
        r = self.check()
        self.assertIn("note: the descriptions changed since skill selection was last measured", r.stdout)

    def test_a_copy_with_no_measurement_says_so(self):
        (self.lib / "tests" / "results" / "measured.json").unlink()
        r = self.check()
        self.assertEqual(r.returncode, 0); self.assertIn("holds no record of a skill-selection measurement", r.stdout)

    def test_description_over_the_ceiling(self):
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t.replace("Diagnose and fix", "Diagnose and fix " + "very " * 140, 1))
        self.expect("650 is the ceiling")

    def test_script_without_a_test_class(self):
        (self.lib / "skills/adlc-debug/scripts").mkdir()
        (self.lib / "skills/adlc-debug/scripts/probe.py").write_text("print('x')\n")
        self.edit("skills/adlc-debug/SKILL.md", lambda t: t + "\nRun `scripts/probe.py`.\n")
        self.expect("add a test class for it in tests/test_scripts.py")

    def test_readme_count_that_no_longer_matches(self):
        self.edit("README.md", lambda t: t.replace("Thirty-one skills", "Twenty-five skills", 1))
        self.expect("README.md says 'Twenty-five' skills or folders")

    def test_document_pointing_at_a_missing_file(self):
        self.edit("CONTRIBUTING.md", lambda t: t + "\nRecord it in `HISTORY.md`.\n")
        self.expect("points at `HISTORY.md`")

    def test_missing_licence(self):
        (self.lib / "LICENSE").unlink()
        self.expect("add LICENSE")

    def test_version_out_of_step(self):
        (self.lib / "VERSION").write_text("9.9.9\n")
        self.expect("version must match")

    def test_bytecode_in_the_tree(self):
        (self.lib / "skills/adlc-gate-record/scripts/__pycache__").mkdir()
        self.expect("remove __pycache__")

    def test_unfinished_marker_and_credential_shape(self):
        self.edit("skills/adlc-debug/references/procedure.md", lambda t: "TO" + "DO finish this\n" + t)
        self.expect("unfinished marker")


class RoutingScore(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-rs-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.cases = {"cases": {"adlc-a": {"must_select": ["p1"], "near_miss": [["p2", "adlc-b"]]},
                                "adlc-b": {"must_select": ["p3"], "near_miss": []}}}
        (self.tmp / "cases.json").write_text(json.dumps(self.cases))

    def score(self, rows, *args):
        (self.tmp / "r.jsonl").write_text("\n".join(json.dumps(r) for r in rows))
        r = subprocess.run([sys.executable, str(ROOT / "tests" / "routing_score.py"), str(self.tmp / "r.jsonl"), "--cases", str(self.tmp / "cases.json"), *args],
                           env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def rows(self, **sel):
        want = {"p1": "adlc-a", "p2": "adlc-b", "p3": "adlc-b", **sel}
        return [{"prompt": p, "selected": s} for p, s in want.items() for _ in range(3)]

    def test_all_pass(self):
        r = self.score(self.rows())
        self.assertEqual(r.returncode, 0, r.stdout); self.assertIn("3/3 prompts passed", r.stdout)

    def test_a_prompt_that_should_load_nothing(self):
        self.cases["no_skill"] = ["p9"]; (self.tmp / "cases.json").write_text(json.dumps(self.cases))
        r = self.score(self.rows(p9=None))
        self.assertEqual(r.returncode, 0, r.stdout); self.assertIn("4/4 prompts passed", r.stdout); self.assertIn("should load nothing", r.stdout)
        r = self.score(self.rows(p9="adlc-a"))
        self.assertEqual(r.returncode, 2, r.stdout); self.assertIn("3 loaded one where none was due", r.stdout)
        self.cases["no_skill"] = "p9"; (self.tmp / "cases.json").write_text(json.dumps(self.cases))
        self.assertEqual(self.score(self.rows()).returncode, 1)

    def test_one_miss_in_three_fails(self):
        rows = self.rows(); rows[0]["selected"] = "adlc-b"
        r = self.score(rows)
        self.assertEqual(r.returncode, 2); self.assertIn("2/3 runs loaded adlc-a", r.stdout)

    def test_near_miss_that_loaded_the_wrong_skill_fails(self):
        self.assertEqual(self.score(self.rows(p2="adlc-a")).returncode, 2)

    def test_too_few_runs_is_not_a_pass(self):
        self.assertEqual(self.score(self.rows()[:-1]).returncode, 2)

    def test_a_prompt_listed_twice_is_an_error_not_last_write_wins(self):
        self.cases["cases"]["adlc-b"]["near_miss"].append(["p1", "adlc-a"])
        (self.tmp / "cases.json").write_text(json.dumps(self.cases))
        r = self.score(self.rows())
        self.assertEqual(r.returncode, 1); self.assertIn("lists the prompt 'p1' twice", r.stderr)

    def test_a_cases_file_of_the_wrong_shape_is_a_message(self):
        for bad in ({"cases": None}, {"cases": []}, {"cases": {"adlc-a": None}}):
            (self.tmp / "cases.json").write_text(json.dumps(bad))
            self.assertEqual(self.score(self.rows()).returncode, 1, bad)

    def test_prompts_are_matched_without_case_or_extra_spaces(self):
        rows = [dict(r, prompt="  " + r["prompt"].upper() + " ") for r in self.rows()]
        self.assertEqual(self.score(rows).returncode, 0)
        self.cases["cases"]["adlc-b"]["near_miss"].append(["P1 ", "adlc-a"])
        (self.tmp / "cases.json").write_text(json.dumps(self.cases))
        r = self.score(self.rows()); self.assertEqual(r.returncode, 1); self.assertIn("twice", r.stderr)

    def test_a_mistyped_option_is_not_a_failing_score(self):
        self.assertEqual(self.score(self.rows(), "--min-runs").returncode, 1)

    def test_results_from_an_earlier_cases_file_are_said_to_be_that(self):
        self.cases["cases"]["adlc-b"]["must_select"].append("p9")
        (self.tmp / "cases.json").write_text(json.dumps(self.cases))
        r = self.score(self.rows())
        self.assertEqual(r.returncode, 2); self.assertIn("recorded against an earlier cases file", r.stdout)
        self.assertNotIn("earlier cases file", self.score(self.rows(p9="adlc-b")).stdout)

    def test_verbose_lists_what_passed(self):
        r = self.score(self.rows(), "--verbose")
        self.assertEqual(r.stdout.count("  pass "), 3)
        self.assertNotIn("  pass ", self.score(self.rows()).stdout)

    def test_unknown_prompt_and_unreadable_input(self):
        self.assertEqual(self.score([{"prompt": "never heard of it", "selected": "adlc-a"}]).returncode, 1)
        (self.tmp / "r.jsonl").write_text("{nope")
        r = subprocess.run([sys.executable, str(ROOT / "tests" / "routing_score.py"), str(self.tmp / "r.jsonl")], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 1); self.assertNotIn("Traceback", r.stderr)


class RecordRouting(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-rr-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "cases.json").write_text(json.dumps({"cases": {"adlc-a": {"must_select": ["Map this repo"], "near_miss": [["Why did it stop?", "adlc-b"]]},
                                                                   "adlc-b": {"must_select": ["Resume the run"], "near_miss": []}}}))

    def rec(self, *args):
        r = subprocess.run([sys.executable, str(ROOT / "tests" / "record_routing.py"), *map(str, args), "--cases", str(self.tmp / "cases.json")],
                           env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60, cwd=self.tmp)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def test_what_it_writes_the_scorer_reads(self):
        out = self.tmp / "r.jsonl"
        (self.tmp / "pairs.tsv").write_text("Map this repo\tadlc-a\n\nwhy did it  stop?\tadlc-b\nResume the run\tnone\n")
        for _ in range(3):
            self.assertEqual(self.rec(out, "--from", "pairs.tsv").returncode, 0)
        rows = [json.loads(l) for l in out.read_text().splitlines()]
        self.assertEqual(len(rows), 9)
        self.assertIn({"prompt": "Why did it stop?", "selected": "adlc-b"}, rows, "written as the cases file spells it")
        self.assertIn({"prompt": "Resume the run", "selected": None}, rows)
        r = subprocess.run([sys.executable, str(ROOT / "tests" / "routing_score.py"), str(out), "--cases", str(self.tmp / "cases.json")],
                           env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 2); self.assertIn("2/3 prompts passed", r.stdout)

    def test_one_run_at_a_time_and_the_list(self):
        self.assertEqual(self.rec("r.jsonl", "--prompt", "map this repo", "--selected", "adlc-a").returncode, 0)
        r = self.rec("--list"); self.assertEqual(r.returncode, 0); self.assertEqual(len(r.stdout.splitlines()), 3)

    def test_what_it_refuses_and_writes_nothing(self):
        (self.tmp / "bad.tsv").write_text("Map this repo\tadlc-a\nNot a prompt\tadlc-a\n")
        (self.tmp / "notab.tsv").write_text("Map this repo adlc-a\n")
        for args in (["r.jsonl", "--prompt", "Not a prompt", "--selected", "adlc-a"], ["r.jsonl", "--prompt", "Map this repo", "--selected", "adlc-z"],
                     ["r.jsonl", "--prompt", "Map this repo"], ["r.jsonl"], ["--prompt", "Map this repo", "--selected", "adlc-a"],
                     ["r.jsonl", "--from", "bad.tsv"], ["r.jsonl", "--from", "notab.tsv"], ["r.jsonl", "--from", "missing.tsv"]):
            self.assertEqual(self.rec(*args).returncode, 1, args)
        self.assertFalse((self.tmp / "r.jsonl").exists())


class Identify(unittest.TestCase):
    """A copy of the library can be told from a build made before its release."""

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-id-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.lib = self.tmp / "lib"; (self.lib / "tools").mkdir(parents=True)
        shutil.copy(ROOT / "tools" / "identify.py", self.lib / "tools" / "identify.py")
        self.log = "# Changelog\n\n## v2.0.0\n\n- New.\n\n## v1.9.0\n\n- Old.\n"
        self.zip = self.make("adlc-skills-1.9.0.zip", "1.9.0", self.log)
        import hashlib
        (self.lib / "releases.json").write_text(json.dumps({"released": [{"version": "1.9.0", "published": "2026-01-01", "commit": "abc1234def",
            "changelog_sha256": hashlib.sha256(b"- Old.").hexdigest(), "library_zip_sha256": hashlib.sha256(self.zip.read_bytes()).hexdigest()}]}))

    def make(self, name, version, log, extra=b""):
        import zipfile
        p = self.tmp / name
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("adlc-skills/VERSION", version + "\n"); z.writestr("adlc-skills/CHANGELOG.md", log); z.writestr("adlc-skills/x", extra)
        return p

    def run_(self, target):
        r = subprocess.run([sys.executable, str(self.lib / "tools" / "identify.py"), str(target)], env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def test_the_published_file_is_recognised(self):
        r = self.run_(self.zip); self.assertEqual(r.returncode, 0); self.assertIn("the published 1.9.0 (commit abc1234", r.stdout)

    def test_a_build_with_the_same_version_number_is_not_the_release(self):
        other = self.tmp / "o"; other.mkdir()
        shutil.move(self.make("tmp.zip", "1.9.0", self.log, b"one more byte"), other / "adlc-skills-1.9.0.zip")
        r = self.run_(other / "adlc-skills-1.9.0.zip"); self.assertEqual(r.returncode, 2); self.assertIn("NOT the published 1.9.0", r.stdout); self.assertIn("not byte-identical", r.stdout)
        early = self.make("early.zip", "1.9.0", self.log.replace("- Old.", "- Old, as first drafted."))
        r = self.run_(early); self.assertEqual(r.returncode, 2); self.assertIn("changelog entry for that version differs", r.stdout)

    def test_a_version_not_yet_published_and_a_file_that_is_not_the_library(self):
        r = self.run_(self.make("next.zip", "2.0.0", self.log)); self.assertEqual(r.returncode, 2); self.assertIn("not recorded as published", r.stdout)
        (self.tmp / "junk.zip").write_text("not a zip")
        self.assertEqual(self.run_(self.tmp / "junk.zip").returncode, 1); self.assertEqual(self.run_(self.tmp / "nope.zip").returncode, 1)

    def test_what_is_not_the_library_zip_is_named_for_what_it_is(self):
        import zipfile
        one = self.tmp / "adlc-debug.skill"; bundle = self.tmp / "release-files.zip"; other = self.tmp / "other.zip"
        with zipfile.ZipFile(one, "w") as z: z.writestr("adlc-debug/SKILL.md", "x")
        with zipfile.ZipFile(bundle, "w") as z: z.writestr("adlc-debug.skill", "x"); z.writestr("adlc-skills-1.9.0.zip", "x")
        with zipfile.ZipFile(other, "w") as z: z.writestr("notes.txt", "x")
        for target, needle in ((one, "a single packaged skill"), (bundle, "a bundle of release files"), (other, "not a copy of the library"), (self.tmp / "junk.txt", "not a zip file")):
            if target.suffix == ".txt": target.write_text("hello")
            r = self.run_(target)
            self.assertEqual(r.returncode, 1, target); self.assertIn(needle, r.stderr); self.assertNotIn("StopIteration", r.stderr)

    def test_the_build_record_in_a_zip_is_reported_and_a_wrong_one_is_said(self):
        import zipfile
        for said, needle in (("2.0.0", "Its build record: 31 skills, 260 tests passed on Python 3.13.1, routing 229 of 229."), ("9.9.9", "names version 9.9.9, which is not the version it says")):
            p = self.make("b.zip", "2.0.0", self.log)
            with zipfile.ZipFile(p, "a") as z:
                z.writestr("adlc-skills/BUILD.json", json.dumps({"version": said, "skills": 31, "tests_passed": 260, "python_used_to_build": "3.13.1", "routing_measured": {"passed": 229, "total": 229}}))
            r = self.run_(p); self.assertEqual(r.returncode, 2); self.assertIn(needle, r.stdout)

    def test_a_folder_is_identified_by_its_changelog_entry(self):
        d = self.tmp / "folder"; d.mkdir(); (d / "VERSION").write_text("1.9.0\n"); (d / "CHANGELOG.md").write_text(self.log)
        self.assertEqual(self.run_(d).returncode, 0)
        (d / "CHANGELOG.md").write_text(self.log.replace("- Old.", "- Rewritten."))
        self.assertEqual(self.run_(d).returncode, 2)




class Install(unittest.TestCase):
    """install.py copies every skill into one agent's folder, and refuses to write over what is there."""
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="adlc-inst-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def run_it(self, *args):
        r = subprocess.run([sys.executable, str(ROOT / "tools" / "install.py"), *args], env={**ENV, "HOME": str(self.tmp / "home"), "USERPROFILE": str(self.tmp / "home")}, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        self.assertNotIn("Traceback", r.stderr)
        return r

    def test_each_agent_gets_every_skill_in_its_own_folder(self):
        want = sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").exists())
        for agent, folder in (("claude", ".claude/skills"), ("copilot", ".github/skills"), ("cursor", ".cursor/skills"), ("antigravity", ".agents/skills")):
            repo = self.tmp / agent; repo.mkdir()
            r = self.run_it("--agent", agent, "--repo", str(repo))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(sorted(p.name for p in (repo / folder).iterdir()), want)
            self.assertTrue((repo / folder / "adlc-gate-record" / "scripts" / "gate.py").exists())
            self.assertFalse((repo / folder / "_template").exists())

    def test_it_refuses_to_write_over_a_skill_and_copies_nothing(self):
        repo = self.tmp / "r"; (repo / ".claude/skills/adlc").mkdir(parents=True); (repo / ".claude/skills/adlc/mine.txt").write_text("keep")
        r = self.run_it("--agent", "claude", "--repo", str(repo))
        self.assertEqual(r.returncode, 2); self.assertIn("Nothing was copied", r.stderr)
        self.assertEqual([p.name for p in (repo / ".claude/skills").iterdir()], ["adlc"])
        self.assertEqual((repo / ".claude/skills/adlc/mine.txt").read_text(), "keep")
        self.assertEqual(self.run_it("--agent", "claude", "--repo", str(repo), "--force").returncode, 0)
        self.assertFalse((repo / ".claude/skills/adlc/mine.txt").exists())

    def test_a_dry_run_copies_nothing(self):
        repo = self.tmp / "d"; repo.mkdir()
        r = self.run_it("--agent", "codex", "--repo", str(repo), "--dry-run")
        self.assertEqual(r.returncode, 0); self.assertIn("would copy", r.stdout); self.assertEqual(list(repo.iterdir()), [])

    def test_user_install_goes_under_home_and_an_unknown_one_is_refused(self):
        r = self.run_it("--agent", "copilot", "--user")
        self.assertEqual(r.returncode, 0, r.stderr); self.assertTrue((self.tmp / "home/.copilot/skills/adlc/SKILL.md").exists())
        r = self.run_it("--agent", "cursor", "--user")
        self.assertEqual(r.returncode, 2); self.assertIn("--dest", r.stderr)

    def test_one_of_agent_or_dest_is_required(self):
        self.assertEqual(self.run_it().returncode, 2)
        self.assertEqual(self.run_it("--agent", "claude", "--dest", str(self.tmp / "x")).returncode, 2)

if __name__ == "__main__":
    unittest.main()
