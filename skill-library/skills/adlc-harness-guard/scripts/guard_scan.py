#!/usr/bin/env python3
"""Scan the work against a base ref for changes that weaken the contract a change is judged by.

  guard_scan.py --base <ref> [--protected .adlc/protected-paths] [--committed-only] [--json]

Reads everything that differs from where the branch left <ref>: commits, staged and unstaged edits, and new
files not yet added. --committed-only reads commits alone, which is what a pull-request check wants.
A deleted or renamed file is reported under the path it had. In the protected list, one pattern per line:
a glob (`*baseline*`), a file, or a directory (`evals/` or `evals`) meaning everything under it.

A text scan: it over-reports on purpose and every finding is read by a person.
It also under-reports: a threshold lowered under a renamed variable, or on a line that was moved or
rewritten, is not matched. A clean scan is not proof that nothing was weakened.
Exit 0 no findings, 2 findings, 1 git error, an unreadable protected list or a command that could not be
understood. Prefer the repository's own
change guard where one exists.
"""
import argparse, fnmatch, json, os, re, subprocess, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

DEFAULT_PROTECTED = [".github/workflows/*", ".github/CODEOWNERS", "CODEOWNERS", ".claude/settings.json", ".claude/hooks/*",
                     ".mcp.json", ".cursor/mcp.json", ".cursor/hooks.json", ".vscode/mcp.json", ".codex/config.toml", ".gemini/settings.json", ".github/hooks/*",
                     "*baseline*", "*_floor*", ".adlc/protected-paths", ".adlc/gates.json",
                     # what sets a run's own limits, and what steers the agent: a run that edits these is giving itself more
                     ".env", ".env.*", ".adlc/settings", ".adlc/no-waiver", ".claude/settings.local.json", "AGENTS.md", "CLAUDE.md", "GEMINI.md",
                     ".github/copilot-instructions.md", ".cursor/rules/*", ".claude/skills/*", ".claude/agents/*", ".agents/skills/*",
                     ".github/skills/*", ".cursor/skills/*", ".gemini/config/skills/*"]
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


def git(*args):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "git failed")
    return r.stdout


def unquote(p):
    """git quotes a path that holds a quote, a backslash or a control character."""
    if len(p) > 1 and p[0] == p[-1] == '"':
        p = p[1:-1].replace('\\"', '"').replace("\\t", "\t").replace("\\\\", "\\")
    return p


def protected(path, globs):
    if os.path.basename(path).startswith(".env") and os.path.basename(path).endswith((".example", ".sample", ".template")):
        return None                                # a committed example of the file holds no secret
    for g in globs:
        d = g.rstrip("/")
        if fnmatch.fnmatch(path, g) or fnmatch.fnmatch(os.path.basename(path), g) or (d and path.startswith(d + "/")):
            return g
    return None


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True); ap.add_argument("--protected", default=".adlc/protected-paths")
    ap.add_argument("--committed-only", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        os.chdir(git("rev-parse", "--show-toplevel").strip())
        git("rev-parse", "--verify", "--quiet", a.base + "^{commit}")
        try:
            start = git("merge-base", a.base, "HEAD").strip()
        except RuntimeError:                      # no commit yet on this branch, or unrelated histories
            start = a.base
        rng = [start, "HEAD"] if a.committed_only else [start]
        status = git("diff", "--name-status", "--no-renames", "-z", *rng).split("\0")
        diff = git("diff", "--unified=0", "--no-color", "--no-renames", *rng)
        new = [] if a.committed_only else [f for f in git("ls-files", "--others", "--exclude-standard", "-z").split("\0") if f]
    except (RuntimeError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    globs = list(DEFAULT_PROTECTED)
    if os.path.exists(a.protected):
        try:
            with open(a.protected, encoding="utf-8") as fh:
                globs += [l.strip() for l in fh if l.strip() and not l.strip().startswith("#")]
        except (OSError, UnicodeDecodeError) as e:
            print(f"error: the protected list {a.protected} cannot be read: {e}", file=sys.stderr); return 1

    files = {}                                     # path -> {"add": [...], "del": [...], "st": "A|M|D|T"}
    for st, path in zip(status[0::2], status[1::2]):
        files[path] = {"add": [], "del": [], "st": st[:1]}
    cur, in_hunk = None, False
    for line in diff.splitlines():
        if line.startswith("diff --git"):
            cur, in_hunk = None, False
        elif line.startswith("@@"):
            in_hunk = True                         # from here a line that begins +++ or --- is content, not a file header
        elif not in_hunk and (line.startswith("--- ") or line.startswith("+++ ")):
            p = unquote(line[4:].rstrip("\t"))
            if p[:2] in ("a/", "b/") and p[2:] in files:
                cur = p[2:]
        elif cur and line.startswith("+"):
            files[cur]["add"].append(line[1:])
        elif cur and line.startswith("-"):
            files[cur]["del"].append(line[1:])
    for path in new:
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                files[path] = {"add": fh.read().splitlines(), "del": [], "st": "A"}
        except OSError:
            files[path] = {"add": [], "del": [], "st": "A"}

    out = []
    for path, ch in sorted(files.items()):
        gone = ch["st"] == "D"
        g = protected(path, globs)
        if g:
            out.append((path, "protected path deleted" if gone else "protected path edited", g))
        if "baseline" in os.path.basename(path).lower() and len(ch["add"]) > len(ch["del"]) and ch["st"] != "A":
            out.append((path, "baseline grew", f"+{len(ch['add'])} -{len(ch['del'])}"))
        if is_golden(path) and (gone or len(ch["del"]) > 0):
            out.append((path, "golden or eval file deleted" if gone else "golden or eval case removed or edited", f"-{len(ch['del'])} +{len(ch['add'])}"))
        for l in ch["add"]:
            if SKIP.search(l):
                out.append((path, "skip, xfail or .only added", l.strip()[:90]))
        if is_test(path):
            names = lambda ls: {m.group(1) or m.group(2) for m in map(TESTDEF.match, ls) if m}
            lost = sorted(names(ch["del"]) - names(ch["add"]))
            if gone:
                out.append((path, "test file deleted", f"{len(lost)} test(s): {', '.join(lost)[:70]}" if lost else "the whole file"))
            else:
                for n in lost:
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
        print(f"\n{len(out)} finding(s) in {len(files)} changed file(s) against {a.base}"
              + (" (commits only)" if a.committed_only else " (commits, uncommitted edits and new files)"))
    return 2 if out else 0


if __name__ == "__main__":
    sys.exit(main())
