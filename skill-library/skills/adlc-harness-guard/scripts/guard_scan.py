#!/usr/bin/env python3
"""Scan the diff against a base ref for changes that weaken the contract a change is judged by.

  guard_scan.py --base <ref> [--protected .adlc/protected-paths] [--json]

A text scan of `git diff`: it over-reports on purpose and every finding is read by a person.
It also under-reports: a threshold lowered under a renamed variable, or on a line that was moved or
rewritten, is not matched. A clean scan is not proof that nothing was weakened.
Exit 0 no findings, 2 findings, 1 git error. Prefer the repository's own change guard where one exists.
"""
import argparse, fnmatch, json, os, re, subprocess, sys

DEFAULT_PROTECTED = [".github/workflows/*", ".github/CODEOWNERS", "CODEOWNERS", ".claude/settings.json", ".claude/hooks/*",
                     "*baseline*", "*_floor*", ".adlc/protected-paths", ".adlc/gates.json"]
SKIP = re.compile(r"@pytest\.mark\.(skip|skipif|xfail)|pytest\.(skip|xfail|importorskip)\(|unittest\.skip|\b(it|test|describe)\.(skip|todo)\(|\bx(it|describe)\(|\.only\(")
TESTDEF = re.compile(r"^\s*(?:async\s+)?def\s+(test_\w+)|^\s*(?:it|test)\(\s*['\"]([^'\"]+)")
ASSERT = re.compile(r"^\s*assert\b|\bexpect\(|self\.assert\w+\(")
THRESH = re.compile(r"(min_accuracy|min_coverage|fail[-_]under|threshold|floor|--min)\b[^0-9\n]{0,12}([0-9]*\.?[0-9]+)")
MAXERR = re.compile(r"(--max-errors|max_errors)\b[^0-9\n]{0,6}([0-9]+)")


def is_test(path):
    b = os.path.basename(path)
    return "tests/" in path or "/test/" in path or b.startswith("test_") or re.search(r"\.(test|spec)\.[jt]sx?$", b) is not None


def is_golden(path):
    return re.search(r"golden|eval[_-]?set|parity|frozen", path, re.I) is not None and path.endswith((".jsonl", ".json", ".csv", ".yaml", ".yml"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True); ap.add_argument("--protected", default=".adlc/protected-paths"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    globs = list(DEFAULT_PROTECTED)
    if os.path.exists(a.protected):
        globs += [l.strip() for l in open(a.protected, encoding="utf-8") if l.strip() and not l.startswith("#")]
    try:
        diff = subprocess.run(["git", "diff", "--unified=0", "--no-color", f"{a.base}...HEAD"], capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"git diff failed: {getattr(e, 'stderr', e)}", file=sys.stderr); return 1
    files, cur = {}, None
    for line in diff.splitlines():
        if line.startswith("diff --git"):
            cur = None
        elif line.startswith("+++ "):
            p = line[4:]; cur = p[2:] if p.startswith("b/") else None
            if cur: files.setdefault(cur, {"add": [], "del": []})
        elif line.startswith("--- ") and line[4:].startswith("a/") and cur is None:
            cur = line[6:]; files.setdefault(cur, {"add": [], "del": []})
        elif cur and line.startswith("+") and not line.startswith("+++"):
            files[cur]["add"].append(line[1:])
        elif cur and line.startswith("-") and not line.startswith("---"):
            files[cur]["del"].append(line[1:])
    out = []
    for path, ch in sorted(files.items()):
        for g in globs:
            if fnmatch.fnmatch(path, g) or fnmatch.fnmatch(os.path.basename(path), g):
                out.append((path, "protected path edited", g)); break
        if "baseline" in os.path.basename(path).lower() and len(ch["add"]) > len(ch["del"]):
            out.append((path, "baseline grew", f"+{len(ch['add'])} -{len(ch['del'])}"))
        if is_golden(path) and len(ch["del"]) > 0:
            out.append((path, "golden or eval case removed or edited", f"-{len(ch['del'])} +{len(ch['add'])}"))
        for l in ch["add"]:
            if SKIP.search(l):
                out.append((path, "skip, xfail or .only added", l.strip()[:90]))
        if is_test(path):
            names = lambda ls: {m.group(1) or m.group(2) for m in map(TESTDEF.match, ls) if m}
            for n in sorted(names(ch["del"]) - names(ch["add"])):
                out.append((path, "test removed", n))
            da, aa = sum(bool(ASSERT.search(l)) for l in ch["del"]), sum(bool(ASSERT.search(l)) for l in ch["add"])
            if da > aa:
                out.append((path, "assertions removed", f"{da} removed, {aa} added"))
        old = {m.group(1): float(m.group(2)) for l in ch["del"] for m in THRESH.finditer(l)}
        for l in ch["add"]:
            for m in THRESH.finditer(l):
                if m.group(1) in old and float(m.group(2)) < old[m.group(1)]:
                    out.append((path, "threshold lowered", f"{m.group(1)} {old[m.group(1)]:g} -> {float(m.group(2)):g}"))
        olde = {m.group(1): int(m.group(2)) for l in ch["del"] for m in MAXERR.finditer(l)}
        for l in ch["add"]:
            for m in MAXERR.finditer(l):
                if m.group(1) in olde and int(m.group(2)) > olde[m.group(1)]:
                    out.append((path, "error allowance raised", f"{olde[m.group(1)]} -> {m.group(2)}"))
    if a.json:
        print(json.dumps([{"path": p, "finding": f, "detail": d} for p, f, d in out], indent=2))
    else:
        for p, f, d in out:
            print(f"{f:40} {p}   {d}")
        print(f"\n{len(out)} finding(s) in {len(files)} changed file(s) against {a.base}")
    return 2 if out else 0


if __name__ == "__main__":
    sys.exit(main())
