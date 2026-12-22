#!/usr/bin/env python3
"""Build dist/<skill>.skill for each skill and dist/adlc-skills-<version>.zip for the whole library.

  python3 tools/package.py        (runs tools/check_library.py and the tests first; refuses to package a failing library;
then re-opens every package and compares it, file by file, with the folder it was built from;
--seal, run once a release is published, records the version so its changelog entry cannot be rewritten)
"""
import pathlib, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
if subprocess.call([sys.executable, str(ROOT / "tools" / "check_library.py")]) != 0:
    sys.exit("check failed - nothing packaged")
if subprocess.call([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-q"], cwd=ROOT) != 0:
    sys.exit("tests failed - nothing packaged")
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
with zipfile.ZipFile(dist / f"adlc-skills-{version}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(ROOT.rglob("*")):
        if f.is_file() and not (skip & set(f.relative_to(ROOT).parts)) and f.relative_to(ROOT).parts[:2] != ("tests", "results"):   # raw routing runs stay in the repository
            z.write(f, f"adlc-skills/{f.relative_to(ROOT)}")
# verify what was built against the source it was built from, file by file
lib = zipfile.ZipFile(dist / f"adlc-skills-{version}.zip")
lib_files = {i.filename: lib.read(i) for i in lib.infolist() if not i.is_dir()}
for d in sorted(p for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_")):
    src = {f"{d.name}/{f.relative_to(d).as_posix()}": f.read_bytes() for f in d.rglob("*") if f.is_file() and not (skip & set(f.relative_to(d).parts))}
    if not src:
        sys.exit(f"verify failed - {d.name} packaged no files")
    with zipfile.ZipFile(dist / f"{d.name}.skill") as z:
        got = {i.filename: z.read(i) for i in z.infolist() if not i.is_dir()}
    pre = "adlc-skills/skills/"
    in_lib = {k[len(pre):]: v for k, v in lib_files.items() if k.startswith(pre + d.name + "/")}
    if got != src or in_lib != src:
        sys.exit(f"verify failed - {d.name}: the package, the library zip and the folder do not hold the same files")
print(f"packaged and verified {len(list(dist.glob('*.skill')))} skills and adlc-skills-{version}.zip into dist/")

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
        tag = subprocess.run(["git", "rev-list", "-n1", f"v{version}"], cwd=ROOT, capture_output=True, text=True)
        row = {"version": version, "published": datetime.date.today().isoformat(), "changelog_sha256": digest,
               "library_zip_sha256": hashlib.sha256((dist / f"adlc-skills-{version}.zip").read_bytes()).hexdigest()}
        if tag.returncode == 0 and tag.stdout.strip():
            row["commit"] = tag.stdout.strip()
        rel["released"].append(row)
        path.write_text(json.dumps(rel, indent=2) + "\n", encoding="utf-8")
    print(f"v{version} recorded as released; its changelog entry can no longer change without failing the check")
