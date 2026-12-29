#!/usr/bin/env python3
"""Is this copy ready to release? Every check the repository has, in order, in one report.

  python3 tools/release_check.py [--quick]

Each line ends PASS, FAIL or NOT RUN, with the time it took. A check that was not run is never reported as passed:
--quick leaves the two test suites out and says so. What only a person can do is listed last as NOT RUN: publish the
release, compare the published pages, seal the version. Exit 0 nothing failed (read the NOT RUN lines), 1 something
failed. Reads only; the tests work in temporary folders. Standard library only.
"""
import hashlib, json, pathlib, subprocess, sys, time
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB = ROOT / "skill-library"
quick = "--quick" in sys.argv
unknown = [a for a in sys.argv[1:] if a != "--quick"]
if unknown:
    print(f"error: unknown option {unknown[0]}", file=sys.stderr); sys.exit(1)
rows = []


def step(name, cmd=None, fn=None, skip=None):
    if skip:
        rows.append((name, "NOT RUN", 0.0, skip)); return
    t = time.time()
    if cmd:
        r = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        tail = ((r.stdout.strip() or r.stderr.strip()).splitlines() or [""])[-1]
        ok, note = r.returncode == 0, tail if r.returncode == 0 else next((l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("FAIL", "ERROR"))), tail)
    else:
        ok, note = fn()
    rows.append((name, "PASS" if ok else "FAIL", time.time() - t, note))


def checksums():
    sums = LIB / "dist" / "SHA256SUMS"
    if not sums.exists():
        return False, "skill-library/dist/SHA256SUMS is not there: run skill-library/tools/package.py"
    bad = [n for h, n in (l.split() for l in sums.read_text().splitlines() if l.strip())
           if not (LIB / "dist" / n.lstrip("*")).exists() or hashlib.sha256((LIB / "dist" / n.lstrip("*")).read_bytes()).hexdigest() != h]
    return not bad, f"{len(sums.read_text().splitlines())} files match" if not bad else f"do not match: {', '.join(bad[:4])}"


def versions():
    v = (LIB / "VERSION").read_text().strip()
    said = {"skill-library/CHANGELOG.md": f"## v{v}" in (LIB / "CHANGELOG.md").read_text(encoding="utf-8"),
            "CHANGELOG.md": f"## {v} " in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"),
            "docs/release-notes.md": f"Tag `v{v}`" in (ROOT / "docs" / "release-notes.md").read_text(encoding="utf-8"),
            "the library zip": (LIB / "dist" / f"adlc-skills-{v}.zip").exists()}
    wrong = [k for k, ok in said.items() if not ok]
    return not wrong, f"{v} everywhere" if not wrong else f"{v} is not what these say: {', '.join(wrong)}"


step("Playbooks: structure, figures, dates", ["tools/check_playbooks.py"])
step("Skill library: structure, routing cases, references", ["skill-library/tools/check_library.py"])
step("Links, packages, counts, editions, moved addresses", ["tools/check_links.py"])
step("Sitemaps match their pages", ["tools/sitemaps.py", "--check"])
step("Version, changelogs and release notes agree", fn=versions)
step("Downloads match their checksums", fn=checksums)
step("Skill library tests", ["-m", "unittest", "discover", "-s", "skill-library/tests"], skip="left out by --quick" if quick else None)
step("Repository tests", ["-m", "unittest", "discover", "-s", "tools/tests"], skip="left out by --quick" if quick else None)
v = (LIB / "VERSION").read_text().strip()
sealed = any(r.get("version") == v for r in json.loads((LIB / "releases.json").read_text(encoding="utf-8")).get("released", []))
stamp = json.loads((LIB / "tests" / "results" / "measured.json").read_text(encoding="utf-8")) if (LIB / "tests" / "results" / "measured.json").exists() else None
step("Skill selection measured", fn=lambda: (bool(stamp), f"{stamp['passed']} of {stamp['total']} on {stamp['date']}; whether it describes this build is in the library check above" if stamp else "no measurement recorded"))
step("Behaviour with a skill and without", skip="two small measurements exist (skill-library/tests/BEHAVIOUR-RESULTS.md); it is not a release threshold")
step("Published pages are the pages in this copy", skip="after publishing: the pages workflow, then open the front door")
step(f"Version {v} sealed", skip=None if sealed else "after publishing: skill-library/tools/package.py --seal --published-zip <file>", fn=lambda: (True, "recorded in releases.json"))

width = max(len(r[0]) for r in rows)
for name, state, took, note in rows:
    print(f"{name:<{width}}  {state:<7}  {took:6.1f}s  {note}")
failed = [r for r in rows if r[1] == "FAIL"]
print(f"\n{sum(r[1] == 'PASS' for r in rows)} passed, {len(failed)} failed, {sum(r[1] == 'NOT RUN' for r in rows)} not run")
sys.exit(1 if failed else 0)
