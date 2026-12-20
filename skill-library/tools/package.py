#!/usr/bin/env python3
"""Build dist/<skill>.skill for each skill and dist/adlc-skills-<version>.zip for the whole library.

  python3 tools/package.py        (runs tools/check_library.py and the tests first; refuses to package a failing library)
"""
import pathlib, subprocess, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
if subprocess.call([sys.executable, str(ROOT / "tools" / "check_library.py")]) != 0:
    sys.exit("check failed - nothing packaged")
if subprocess.call([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-q"], cwd=ROOT) != 0:
    sys.exit("tests failed - nothing packaged")
dist = ROOT / "dist"; dist.mkdir(exist_ok=True)
for old in dist.glob("*"):
    old.unlink()
version = (ROOT / "VERSION").read_text().strip()
skip = {"__pycache__", "dist", ".git"}
for d in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir() and not p.name.startswith("_")):
    with zipfile.ZipFile(dist / f"{d.name}.skill", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file() and not (skip & set(f.parts)):
                z.write(f, f"{d.name}/{f.relative_to(d)}")
with zipfile.ZipFile(dist / f"adlc-skills-{version}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(ROOT.rglob("*")):
        if f.is_file() and not (skip & set(f.relative_to(ROOT).parts)):
            z.write(f, f"adlc-skills/{f.relative_to(ROOT)}")
print(f"packaged {len(list(dist.glob('*.skill')))} skills and adlc-skills-{version}.zip into dist/")
