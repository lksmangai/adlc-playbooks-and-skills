#!/usr/bin/env python3
"""Copy the skills into the folder a coding agent loads them from.

  install.py --agent <claude | copilot | cursor | antigravity | codex> [--repo <path>] [--user] [--force] [--dry-run]
  install.py --dest <folder> [--force] [--dry-run]

--repo    the repository to install into (default: the current folder). The skills go in that agent's project folder.
--user    install for yourself, for every repository, in that agent's own folder under your home folder.
--dest    any other folder that an agent loads SKILL.md folders from.
--force   replace skill folders that are already there. Without it an existing folder stops the run and nothing is copied.
--dry-run say what would be copied and copy nothing.

All the skills are copied, because they hand work to each other. Nothing outside the destination is touched.
Exit 0 copied (or would copy), 2 refused, 1 cannot be read.
"""
import argparse, pathlib, shutil, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent.parent
PROJECT = {"claude": ".claude/skills", "copilot": ".github/skills", "cursor": ".cursor/skills", "antigravity": ".agents/skills", "codex": ".agents/skills"}
USER = {"claude": ".claude/skills", "copilot": ".copilot/skills", "antigravity": ".gemini/config/skills", "codex": ".agents/skills"}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main(argv=None):
    ap = Parser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("--agent", choices=sorted(PROJECT)); ap.add_argument("--repo", default="."); ap.add_argument("--user", action="store_true")
    ap.add_argument("--dest"); ap.add_argument("--force", action="store_true"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if bool(a.agent) == bool(a.dest):
        print("refused: give --agent or --dest, one of them", file=sys.stderr); return 2
    if a.dest:
        dest = pathlib.Path(a.dest).expanduser()
    elif a.user:
        if a.agent not in USER:
            print(f"refused: this script does not know where {a.agent} keeps skills for every repository; see its documentation and use --dest", file=sys.stderr); return 2
        dest = pathlib.Path.home() / USER[a.agent]
    else:
        repo = pathlib.Path(a.repo).expanduser()
        if not repo.is_dir():
            print(f"refused: {repo} is not a folder", file=sys.stderr); return 2
        dest = repo / PROJECT[a.agent]
    source = HERE / "skills"
    skills = sorted(p for p in source.iterdir() if p.is_dir() and (p / "SKILL.md").exists()) if source.is_dir() else []
    if not skills:
        print(f"cannot find any skill under {source}", file=sys.stderr); return 1
    if dest.resolve() == source.resolve() or source.resolve() in dest.resolve().parents:
        print("refused: the destination is inside the library's own skills folder", file=sys.stderr); return 2
    there = [p.name for p in skills if (dest / p.name).exists()]
    if there and not a.force:
        print(f"refused: {len(there)} skill folder(s) are already in {dest} (first: {there[0]}). Nothing was copied. Use --force to replace them.", file=sys.stderr); return 2
    verb = "would copy" if a.dry_run else "copied"
    if not a.dry_run:
        dest.mkdir(parents=True, exist_ok=True)
        for p in skills:
            if (dest / p.name).exists():
                shutil.rmtree(dest / p.name)
            shutil.copytree(p, dest / p.name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    version = (HERE / "VERSION").read_text(encoding="utf-8").strip() if (HERE / "VERSION").exists() else "unknown"
    print(f"{verb} {len(skills)} skills (version {version}) to {dest}")
    if not a.dry_run:
        print("next: start a new session so the skills are picked up, then say: Set up ADLC here and map this repo.")
        if not a.user and not a.dest:
            print("      commit the folder, so the whole team gets the same skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
