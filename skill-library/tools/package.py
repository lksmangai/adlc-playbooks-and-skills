#!/usr/bin/env python3
"""Build dist/<skill>.skill for each skill and dist/adlc-skills-<version>.zip for the whole library.

  python3 tools/package.py        (runs tools/check_library.py and the tests first; refuses to package a failing library;
then re-opens every package and compares it, file by file, with the folder it was built from)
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
        if f.is_file() and not (skip & set(f.relative_to(ROOT).parts)):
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
