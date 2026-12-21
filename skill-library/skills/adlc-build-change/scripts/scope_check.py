#!/usr/bin/env python3
"""Measure a change against the scope that was agreed for it.

  scope_check.py --base <ref> [--scope 'src/intake/*' ...] [--max-lines N] [--json | --format report]

Reads `git diff <base>` (committed and uncommitted work) and untracked files. Flags:
  outside-scope   a changed file that matches no --scope pattern (only when --scope is given)
  dependency      a dependency or lock file changed: say why existing code or the platform could not do it
  no-test         code changed and no test file changed
  too-large       more changed lines than --max-lines
It over-reports on purpose: a flag is a question the change description must answer. Renamed files are counted
under their new path. Paths and --scope patterns are relative to the top of the repository, from whichever
directory inside it the script is run. `--format report` prints the Diff row of the change report, ready to paste. Exit 0 no flags, 2 flags, 1 not a repository or an unknown base.
"""
import argparse, fnmatch, json, os, subprocess, sys

DEPS = ["requirements*.txt", "pyproject.toml", "setup.py", "setup.cfg", "Pipfile", "package.json", "go.mod", "Cargo.toml",
        "pom.xml", "build.gradle*", "Gemfile", "composer.json", "*.lock", "*-lock.json", "*-lock.yaml", "go.sum"]
NOT_CODE = ("*.md", "*.txt", "*.rst", "*.png", "*.jpg", "*.svg", "LICENSE", ".gitignore")


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "git failed")
    return r.stdout


def is_test(path):
    parts = path.lower().split("/")
    return any(p in ("tests", "test", "__tests__", "spec") for p in parts[:-1]) or parts[-1].startswith("test_") or \
        any(s in parts[-1] for s in ("_test.", ".test.", ".spec."))


def match(path, patterns):
    name = path.split("/")[-1]
    return any(fnmatch.fnmatch(path, p) or fnmatch.fnmatch(name, p) or path.startswith(p.rstrip("*").rstrip("/") + "/") for p in patterns)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True); ap.add_argument("--scope", action="append", default=[])
    ap.add_argument("--max-lines", type=int); ap.add_argument("--json", action="store_true")
    ap.add_argument("--format", choices=["text", "report"], default="text")
    a = ap.parse_args()
    try:
        os.chdir(git("rev-parse", "--show-toplevel").strip())
        git("rev-parse", "--verify", "--quiet", a.base + "^{commit}")
        rows = [l.split("\t") for l in git("diff", "--numstat", "-M", a.base).splitlines() if l.strip()]
        new = [l for l in git("ls-files", "--others", "--exclude-standard").splitlines() if l.strip()]
    except (RuntimeError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    files = {}
    for add, rem, path in rows:
        path = path.split(" => ")[-1].replace("}", "").replace("{", "") if "=>" in path else path
        files[path] = (0 if add == "-" else int(add), 0 if rem == "-" else int(rem))
    for path in new:
        try:
            files[path] = (sum(1 for _ in open(path, encoding="utf-8", errors="replace")), 0)
        except OSError:
            files[path] = (0, 0)
    added, removed = sum(v[0] for v in files.values()), sum(v[1] for v in files.values())
    flags = []
    if a.scope:
        flags += [("outside-scope", f) for f in sorted(files) if not match(f, a.scope)]
    flags += [("dependency", f) for f in sorted(files) if match(f, DEPS)]
    code = [f for f in files if not is_test(f) and not match(f, NOT_CODE) and not match(f, DEPS)]
    if code and not any(is_test(f) for f in files):
        flags.append(("no-test", f"{len(code)} code file(s) changed and no test file did"))
    if a.max_lines is not None and added + removed > a.max_lines:
        flags.append(("too-large", f"{added + removed} changed lines; the limit given was {a.max_lines}"))
    out = {"base": a.base, "files": len(files), "added": added, "removed": removed, "flags": [{"kind": k, "what": w} for k, w in flags]}
    if a.json:
        print(json.dumps(out, indent=2))
    elif a.format == "report":
        outside = [w for k, w in flags if k == "outside-scope"]
        print(f"Diff:         {len(files)} file(s), +{added} -{removed} against {a.base}; "
              + (f"outside the agreed scope: {', '.join(outside)}" if outside else "nothing outside the agreed scope" if a.scope else "no scope was given"))
        for k, w in flags:
            if k != "outside-scope":
                print(f"              flag - {k}: {w}")
    else:
        print(f"{len(files)} file(s) changed against {a.base}: +{added} -{removed}")
        for f in sorted(files):
            print(f"  +{files[f][0]:<5} -{files[f][1]:<5} {f}")
        for k, w in flags:
            print(f"FLAG {k}: {w}")
        if not flags:
            print("no flags")
    return 2 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
