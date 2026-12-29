#!/usr/bin/env python3
"""Build dist/<skill>.skill for each skill and dist/adlc-skills-<version>.zip for the whole library.

  python3 tools/package.py        (runs tools/check_library.py and the tests first; refuses to package a failing library;
then re-opens every package and compares it, file by file, with the folder it was built from;
--seal, run once a release is published, records the version so its changelog entry cannot be rewritten;
--seal --published-zip <file> records the hash of the zip that was actually attached to the release (download it
and name it here): a rebuild on another machine or another day need not be byte-identical, and identify.py compares
against the hash on record;
the built zip is then unpacked and its own check and tests are run from inside it;
a version already recorded as published is never rebuilt)
"""
import json, pathlib, shutil, subprocess, sys, tempfile, zipfile
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

_known = {"--seal", "--published-zip"}
_args = sys.argv[1:]
if any(x in ("-h", "--help") for x in _args):
    print(__doc__.strip()); sys.exit(0)                     # asking what it does changes nothing
_odd = [x for i, x in enumerate(_args) if x not in _known and not (i and _args[i - 1] == "--published-zip")]
if _odd:
    sys.exit(f"error: {_odd[0]} is not an option here (--seal, --published-zip <file>, --help). Nothing was packaged.")
ROOT = pathlib.Path(__file__).resolve().parent.parent
try:                                               # a published version is never rebuilt: its file is on record
    _published = [r["version"] for r in json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))["released"]]
except (OSError, ValueError, KeyError):
    _published = []
if (ROOT / "VERSION").read_text().strip() in _published:
    sys.exit(f"v{(ROOT / 'VERSION').read_text().strip()} is recorded as published. Its files are fixed: change VERSION before building again.")
if subprocess.call([sys.executable, str(ROOT / "tools" / "check_library.py")]) != 0:
    sys.exit("check failed - nothing packaged")
_t = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-q"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
if _t.returncode != 0:
    sys.stderr.write(_t.stderr[-3000:]); sys.exit("tests failed - nothing packaged")
import re as _re0, platform as _pf
_ran = _re0.search(r"Ran (\d+) tests?", _t.stderr)
SK = ROOT / "skills"
dist = ROOT / "dist"; dist.mkdir(exist_ok=True)
for old in dist.glob("*"):
    old.unlink()
version = (ROOT / "VERSION").read_text().strip()
skip = {"__pycache__", "dist", ".git"}
for d in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir() and not p.name.startswith("_")):
    with zipfile.ZipFile(dist / f"{d.name}.skill", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file() and not (skip & set(f.relative_to(d).parts)):
                z.write(f, f"{d.name}/{f.relative_to(d)}")
        # a skill installed alone still carries the licence and says which edition it is
        z.writestr(f"{d.name}/LICENSE.txt", (ROOT / "LICENSE").read_text(encoding="utf-8"))
        z.writestr(f"{d.name}/VERSION", version + "\n")
with zipfile.ZipFile(dist / f"adlc-skills-{version}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(ROOT.rglob("*")):
        if f.is_file() and not (skip & set(f.relative_to(ROOT).parts)) and not (f.relative_to(ROOT).parts[:2] == ("tests", "results") and f.name != "measured.json"):   # raw routing runs stay in the repository; the stamp ships
            z.write(f, f"adlc-skills/{f.relative_to(ROOT)}")
    # what this build was checked with, so a copy can say how it was made
    _stamp = json.loads((ROOT / "tests" / "results" / "measured.json").read_text(encoding="utf-8")) if (ROOT / "tests" / "results" / "measured.json").exists() else None
    z.writestr("adlc-skills/BUILD.json", json.dumps({
        "version": version,
        "skills": len([d for d in SK.iterdir() if d.is_dir() and (d / "SKILL.md").exists()]),
        "scripts": len(list(SK.glob("*/scripts/*.py"))),
        "checker": "tools/check_library.py: 0 failures",
        "tests_passed": int(_ran.group(1)) if _ran else None,
        "python_used_to_build": _pf.python_version(),
        "routing_measured": _stamp,
        "how_to_check": "python3 tools/check_library.py && python3 -m unittest discover -s tests; python3 tools/identify.py <this zip> says whether it is a published release",
    }, indent=2) + "\n")
# verify what was built against the source it was built from, file by file
lib = zipfile.ZipFile(dist / f"adlc-skills-{version}.zip")
lib_files = {i.filename: lib.read(i) for i in lib.infolist() if not i.is_dir()}
for d in sorted(p for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_")):
    src = {f"{d.name}/{f.relative_to(d).as_posix()}": f.read_bytes() for f in d.rglob("*") if f.is_file() and not (skip & set(f.relative_to(d).parts))}
    if not src:
        sys.exit(f"verify failed - {d.name} packaged no files")
    with zipfile.ZipFile(dist / f"{d.name}.skill") as z:
        got = {i.filename: z.read(i) for i in z.infolist() if not i.is_dir()}
    if got.pop(f"{d.name}/VERSION", b"").decode().strip() != version or b"MIT License" not in got.pop(f"{d.name}/LICENSE.txt", b""):
        sys.exit(f"verify failed - {d.name}.skill does not carry the licence and the version")
    pre = "adlc-skills/skills/"
    in_lib = {k[len(pre):]: v for k, v in lib_files.items() if k.startswith(pre + d.name + "/")}
    if got != src or in_lib != src:
        sys.exit(f"verify failed - {d.name}: the package, the library zip and the folder do not hold the same files")
# the artifact is what people receive: unpack it and run its own check and tests there, not only the repository's
with tempfile.TemporaryDirectory(prefix="adlc-artifact-") as tmp:
    with zipfile.ZipFile(dist / f"adlc-skills-{version}.zip") as z:
        z.extractall(tmp)
    inside = pathlib.Path(tmp) / "adlc-skills"
    env = dict(__import__("os").environ, PYTHONDONTWRITEBYTECODE="1")
    if subprocess.call([sys.executable, str(inside / "tools" / "check_library.py")], stdout=subprocess.DEVNULL, env=env) != 0:
        sys.exit("verify failed - the library check fails when run from inside the built zip")
    r = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-q"], cwd=inside, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if r.returncode != 0:
        sys.exit("verify failed - the tests fail when run from inside the built zip:\n" + r.stderr[-1500:])
    import re as _re
    ran = _re.search(r"Ran (\d+) tests?", r.stderr)
    said = _re.search(r"^## v" + _re.escape(version) + r"\n(.*?)(?=^## v|\Z)", (inside / "CHANGELOG.md").read_text(encoding="utf-8"), _re.S | _re.M)
    said = _re.search(r"(\d+) tests in this folder", said.group(1)) if said else None
    if ran and said and ran.group(1) != said.group(1):
        sys.exit(f"verify failed - the changelog entry for v{version} says {said.group(1)} tests in this folder; the suite inside the zip ran {ran.group(1)}. Correct the entry and package again")
import hashlib as _h
(dist / "SHA256SUMS").write_text("".join(f"{_h.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in sorted(dist.iterdir()) if p.name != "SHA256SUMS"), encoding="utf-8")
print(f"packaged and verified {len(list(dist.glob('*.skill')))} skills and adlc-skills-{version}.zip into dist/; its own tests pass from inside the zip")

if "--seal" in sys.argv[1:]:                      # after the release is published: its changelog entry is now fixed
    import datetime, hashlib, json, re
    path = ROOT / "releases.json"
    rel = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"released": []}
    m = re.search(r"^## v%s[^\n]*\n(.*?)(?=^## v|\Z)" % re.escape(version), (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.S | re.M)
    if not m:
        sys.exit(f"seal failed - CHANGELOG.md has no entry for v{version}")
    digest = hashlib.sha256(m.group(1).strip().encode("utf-8")).hexdigest()
    old = [r for r in rel["released"] if r["version"] == version]
    if old and old[0]["changelog_sha256"] != digest:
        sys.exit(f"seal failed - v{version} is already recorded as released with a different changelog entry")
    if not old:
        tag = subprocess.run(["git", "rev-list", "-n1", f"v{version}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        row = {"version": version, "published": datetime.date.today().isoformat(), "changelog_sha256": digest,
               "library_zip_sha256": hashlib.sha256((dist / f"adlc-skills-{version}.zip").read_bytes()).hexdigest()}
        if "--published-zip" in sys.argv[1:]:       # the file people can download is the one on record, not this rebuild
            given = pathlib.Path(sys.argv[sys.argv.index("--published-zip") + 1]) if sys.argv.index("--published-zip") + 1 < len(sys.argv) else None
            if given is None or not given.is_file():
                sys.exit("seal failed - --published-zip needs the path of the zip downloaded from the release")
            theirs = hashlib.sha256(given.read_bytes()).hexdigest()
            if theirs != row["library_zip_sha256"]:
                print(f"note: the published zip differs from the one just built here (file times or Python version); recording the published one")
            row["library_zip_sha256"] = theirs
        if tag.returncode == 0 and tag.stdout.strip():
            row["commit"] = tag.stdout.strip()
        rel["released"].append(row)
        path.write_text(json.dumps(rel, indent=2) + "\n", encoding="utf-8")
    print(f"v{version} recorded as released; its changelog entry can no longer change without failing the check")
