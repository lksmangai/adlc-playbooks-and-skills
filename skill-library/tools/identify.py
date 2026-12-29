#!/usr/bin/env python3
"""Say whether a copy of the library is a published release or a build made before one.

  identify.py <adlc-skills-X.Y.Z.zip | a library folder>

Several builds can carry one version number while a release is being prepared; only one of them is published.
A zip is compared, by SHA-256, with the file attached to each release (releases.json). A folder is compared by
its VERSION and the changelog entry for it. A zip that carries BUILD.json has its build record reported too.
Reads only. Exit 0 a published release, 2 not one, 1 cannot be read: not a zip, a single .skill, or a bundle of release files.
"""
import hashlib, json, pathlib, re, sys, zipfile
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip()); return 0 if sys.argv[1:] in (["-h"], ["--help"]) else 1
    target = pathlib.Path(sys.argv[1]).resolve(); build = ""
    try:
        rows = json.loads((HERE / "releases.json").read_text(encoding="utf-8"))["released"]
        if target.is_dir():
            version = (target / "VERSION").read_text(encoding="utf-8").strip()
            log = (target / "CHANGELOG.md").read_text(encoding="utf-8")
            digest, kind = None, "folder"
        else:
            raw = target.read_bytes(); digest, kind = hashlib.sha256(raw).hexdigest(), "zip"
            if not zipfile.is_zipfile(target):
                print(f"error: {target.name} is not a zip file. Give the library zip (adlc-skills-X.Y.Z.zip) or a library folder.", file=sys.stderr); return 1
            with zipfile.ZipFile(target) as z:
                names = z.namelist()
                top = lambda leaf: next((n for n in names if n.endswith("/" + leaf) and n.count("/") == 1), None)
                if not top("VERSION") or not top("CHANGELOG.md"):
                    what = ("a single packaged skill" if any(n.endswith("/SKILL.md") and n.count("/") == 1 for n in names) else
                            "a bundle of release files; the library zip is the adlc-skills-X.Y.Z.zip inside it" if any(n.endswith(".skill") for n in names) else
                            "not a copy of the library")
                    print(f"error: {target.name} is {what}. Only the library zip or a library folder carries the version and changelog this reads.", file=sys.stderr); return 1
                version = z.read(top("VERSION")).decode().strip()
                log = z.read(top("CHANGELOG.md")).decode()
                if top("BUILD.json"):
                    try:
                        bj = json.loads(z.read(top("BUILD.json")).decode())
                        build = f" Its build record: {bj.get('skills')} skills, {bj.get('tests_passed')} tests passed on Python {bj.get('python_used_to_build')}, routing {(bj.get('routing_measured') or {}).get('passed')} of {(bj.get('routing_measured') or {}).get('total')}."
                        if bj.get("version") != version:
                            build = f" Its build record names version {bj.get('version')}, which is not the version it says: treat it as a changed copy."
                    except (ValueError, AttributeError):
                        build = " Its build record cannot be read."
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as e:
        print(f"error: {target.name} cannot be read as a copy of the library ({e or type(e).__name__})", file=sys.stderr); return 1
    row = next((r for r in rows if r["version"] == version), None)
    m = re.search(r"^## v%s[^\n]*\n(.*?)(?=^## v|\Z)" % re.escape(version), log, re.S | re.M)
    entry = hashlib.sha256(m.group(1).strip().encode("utf-8")).hexdigest() if m else None
    if row is None:
        print(f"{target.name}: says {version}, which is not recorded as published here. A build made before release, or a newer version than this copy of releases.json knows.{build}")
        return 2
    if kind == "zip" and row.get("library_zip_sha256") == digest:
        print(f"{target.name}: the published {version} (commit {row.get('commit', '?')[:7]}, {row.get('published')}).{build}")
        return 0
    if kind == "folder" and entry == row["changelog_sha256"]:
        print(f"{target.name}: version {version} with the changelog entry that was published ({row.get('published')}). A folder's other files are not compared; use the zip for that.")
        return 0
    why = "its changelog entry for that version differs from the published one" if entry != row["changelog_sha256"] else "the file is not byte-identical to the one attached to the release"
    print(f"{target.name}: says {version}, but is NOT the published {version}: {why}. It is a build made before the release, or a changed copy. "
          f"Do not compare it with later versions as if it were what shipped.{build}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
