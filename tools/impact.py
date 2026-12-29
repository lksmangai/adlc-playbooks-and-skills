#!/usr/bin/env python3
"""What does this change touch? A report to read before a change is merged.

  python3 tools/impact.py [--since <git ref>]         files changed since the ref (default: HEAD, so uncommitted work)
  python3 tools/impact.py --files <path> [<path> ...] the same report for the paths named, with no git

For the changed files it lists: playbook section ids that were removed and everything that still links to them;
pages that must be published again; skills whose package must be rebuilt; whether skill selection must be measured
again (a description or the routing cases changed); scripts whose tests and README row to look at; and the records
that must move with the change (the edition data, the map, the changelogs). It decides nothing and changes nothing.
Exit 0 always, unless the command could not be understood (1)."""
import pathlib, re, subprocess, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
if "--files" in args:
    changed, since = [a for a in args[args.index("--files") + 1:] if not a.startswith("--")], None
elif not args or (len(args) == 2 and args[0] == "--since"):
    since = args[1] if args else "HEAD"
    r = subprocess.run(["git", "diff", "--name-only", since], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    u = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(f"error: git could not compare with {since}: {r.stderr.strip()}", file=sys.stderr); sys.exit(1)
    changed = sorted(set(r.stdout.split() + u.stdout.split()))
else:
    print(__doc__, file=sys.stderr); sys.exit(1)

ids = lambda t: set(re.findall(r'\bid="([^"]+)"', t))
before = lambda p: subprocess.run(["git", "show", f"{since}:{p}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout if since else ""
out = []


def say(title, lines):
    if lines:
        out.append(f"\n{title}"); out.extend("  " + l for l in lines)


pages = sorted({p.split("/")[1] for p in changed if p.startswith("playbooks/") and p.endswith("index.html") and p.count("/") == 2})
gone = []
for b in pages:
    now = (ROOT / "playbooks" / b / "index.html").read_text(encoding="utf-8") if (ROOT / "playbooks" / b / "index.html").exists() else ""
    old = before(f"playbooks/{b}/index.html")
    for i in sorted(ids(old) - ids(now)) if old else []:
        users = [str(f.relative_to(ROOT)) for f in list((ROOT / "skill-library" / "skills").rglob("*.md")) + list((ROOT / "docs").glob("*")) + list((ROOT / "playbooks").glob("*/index.html"))
                 if f.is_file() and f"/{b}/#{i}" in f.read_text(encoding="utf-8", errors="ignore")]
        gone.append(f"{b}#{i} was removed" + (f"; still linked from: {', '.join(users[:6])}" if users else "; nothing links to it"))
    added = sorted(ids(now) - ids(old)) if old else []
    if added:
        out.append(f"\nNew section ids in {b}: {', '.join(a for a in added if not a.startswith(('fig-', 'nf', 'nx')))[:300]}")
say("Section ids removed, and what still points at them", gone)
say("Pages to publish again (the pages workflow runs on a push that touches playbooks/)", pages)
if pages:
    say("Moves with a playbook change", ["dateModified in each changed page, then python3 tools/sitemaps.py", "docs/editions.json: a row for each new section and the reference that carries it",
                                         "docs/how-they-fit.md, CHANGELOG.md", "the same edition number on all ten pages (skill-library/VERSION)"])

skills = sorted({p.split("/")[2] for p in changed if p.startswith("skill-library/skills/") and p.count("/") >= 3 and not p.split("/")[2].startswith("_")})
say("Skills whose package must be rebuilt (python3 skill-library/tools/package.py)", skills)
remeasure = []
for s in skills:
    p = f"skill-library/skills/{s}/SKILL.md"
    if p in changed:
        d = lambda t: (re.search(r'^description: "(.*)"$', t, re.M) or [None, None])[1]
        now = (ROOT / p).read_text(encoding="utf-8") if (ROOT / p).exists() else ""
        if since is None or d(now) != d(before(p)):
            remeasure.append(f"{s}: its description changed" if since else f"{s}: SKILL.md changed; if its description did, measure again")
if "skill-library/tests/routing-cases.json" in changed:
    remeasure.append("the routing cases changed")
say("Skill selection to measure again (skill-library/tests/ROUTING-RESULTS.md)", remeasure)
scripts = sorted(p for p in changed if re.fullmatch(r"skill-library/skills/[\w-]+/scripts/[\w-]+\.py", p))
say("Scripts changed: read their tests, their docstring and the README's table of records", [f"{p}  (tests: skill-library/tests/test_scripts.py)" for p in scripts])
refs = sorted(p for p in changed if re.fullmatch(r"skill-library/skills/[\w-]+/references/[\w-]+\.md", p))
links = sorted({m for p in refs if (ROOT / p).exists() for m in re.findall(r"adlc-playbooks-and-skills/([\w-]+/#[\w-]+)", (ROOT / p).read_text(encoding="utf-8"))})
say("Playbook sections the changed references point at: read each against its reference", links[:40])
if skills:
    say("Moves with a skill change", ["skill-library/CHANGELOG.md under the current version", "docs/skills.md and skill-library/README.md if what a skill does changed", "skill-library/skills/adlc/references/quick-index.md for a new literal"])
other = sorted(p for p in changed if p.startswith(("tools/", ".github/", "reference/")))
say("Checkers, workflows or the reference changed: run python3 tools/release_check.py", other[:20])
print(f"{len(changed)} file(s) changed" + (f" since {since}" if since else "") + ("" if out else ": nothing here touches the playbooks, the skills, the checkers or the reference"))
print("\n".join(out).lstrip("\n"))
