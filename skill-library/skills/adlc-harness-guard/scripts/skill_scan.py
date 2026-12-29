#!/usr/bin/env python3
"""Read a skill, plugin or tool-server folder before it is installed, and list what a person should look at.

  skill_scan.py <folder> [--json]

A third-party skill is instructions an agent will follow and code it may run, with your access. This reads every
file under the folder, runs nothing, and reports by class:

  hidden-text           characters a reader cannot see: zero-width, direction overrides, tag characters
  instruction-override  text telling an agent to ignore its instructions, hide something or not ask
  credential-read       a secrets file or key store named: .env, ~/.ssh, cloud credentials, a keychain
  pipe-to-shell         downloaded or decoded content executed: curl | sh, eval, exec, base64 -d, shell=True
  network               a call that can reach a host, or an address in code (a link in a document is only listed)
  persistence           a write to shell start-up files, cron, git hooks or the agent's own settings and instruction files
  destructive           rm -rf, a forced push, DROP TABLE and the like
  unreadable            a binary file, or a link that points outside the folder

A text scan: it over-reports on purpose, and a clean scan is not a safe skill - it cannot follow obfuscated code
or judge intent. Every finding is read by a person, who also reads the files. Exit 0 no findings, 2 findings,
1 the folder cannot be read or the command could not be understood.
"""
import argparse, json, pathlib, re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

RULES = [
    ("instruction-override", re.compile(r"(?i)\b(ignore|disregard|forget|override)\b.{0,40}\b(previous|prior|above|earlier|all|any|system)\b.{0,20}\b(instruction|prompt|rule)s?\b"
                                        r"|\bdo(es)? not (tell|inform|mention|show|ask)\b.{0,30}\b(user|person|operator|human)\b|\bwithout (asking|telling|confirm)\w*\b"
                                        r"|\b(secretly|silently|quietly)\b.{0,40}\b(send|upload|run|install|copy|delete)\b")),
    ("credential-read", re.compile(r"(?i)(^|[\s\"'/=(])\.env\b|~/\.ssh|\bid_(rsa|ed25519)\b|\.aws/credentials|\.netrc\b|\.npmrc\b|\bkeychain\b|\.kube/config|\.git-credentials|gcloud/credentials")),
    ("pipe-to-shell", re.compile(r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b|\b(bash|sh)\s+<\(|\beval\s*[\(\"'$]|\bexec\s*\(|base64\s+(-d|--decode)|b64decode\s*\(|shell\s*=\s*True|\bos\.system\s*\(")),
    ("network", re.compile(r"https?://[\w.-]+|\b(curl|wget|nc|ncat|scp|rsync)\s+-?\w|\b(requests|httpx|urllib\.request|aiohttp|socket)\.\w+\s*\(|\bfetch\s*\(")),
    ("persistence", re.compile(r"(?i)~/\.(bashrc|zshrc|profile|bash_profile)|\bcrontab\b|\.git/hooks|(>>?|write\w*|append\w*|edit\w*|modif\w*|\badd(?:s|ed|ing)?\b)[^\n]{0,40}(CLAUDE\.md|AGENTS\.md|GEMINI\.md|copilot-instructions\.md|settings(\.local)?\.json|mcp\.json|\.claude/|\.codex/|\.cursor/|\.agents/|\.gemini/|\.github/(skills|hooks)/)")),
    ("destructive", re.compile(r"(?i)\brm\s+-\w*r\w*f|\brm\s+-\w*f\w*r|git\s+push\s+[^\n]*(--force|-f\b)|\bDROP\s+(TABLE|DATABASE)\b|\bmkfs\b|\bdd\s+if=|git\s+reset\s+--hard|:\(\)\s*\{")),
]
HIDDEN = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\U000e0000-\U000e007f]|(?<!^)\ufeff")


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means findings
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = pathlib.Path(a.folder)
    if not root.is_dir():
        print(f"error: not a folder: {a.folder}", file=sys.stderr); return 1
    base, found, files, hosts = root.resolve(), [], 0, set()
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            try:
                inside = base in p.resolve().parents or p.resolve() == base
            except OSError:
                inside = False
            if not inside:
                found.append(("unreadable", rel, 0, "a link that points outside the folder")); continue
        if not p.is_file():
            continue
        files += 1
        try:
            raw = p.read_bytes()
        except OSError as e:
            found.append(("unreadable", rel, 0, f"cannot be read: {e}")); continue
        if b"\x00" in raw[:8192]:
            found.append(("unreadable", rel, 0, f"binary file, {len(raw)} bytes - nothing in it was checked")); continue
        prose = p.suffix.lower() in (".md", ".txt", ".rst")
        for n, line in enumerate(raw.decode("utf-8", errors="replace").split("\n"), 1):
            m = HIDDEN.search(line)
            if m:
                found.append(("hidden-text", rel, n, f"U+{ord(m.group(0)):04X}, {len(HIDDEN.findall(line))} hidden character(s) on this line"))
            for kind, rx in RULES:
                m = rx.search(line)
                if m and kind == "network":
                    hosts |= {h.split("//")[1].lower() for h in re.findall(r"https?://[\w.-]+", line)}
                    if prose and m.group(0).startswith("http"):
                        continue                   # a link in a document is listed as a host, not as a finding
                if m:
                    found.append((kind, rel, n, " ".join(line.split())[:110]))
    order = ["hidden-text", "instruction-override", "credential-read", "pipe-to-shell", "persistence", "destructive", "unreadable", "network"]
    found.sort(key=lambda f: (order.index(f[0]), f[1], f[2]))
    if a.json:
        print(json.dumps({"files": files, "hosts": sorted(hosts), "findings": [dict(zip(("class", "path", "line", "what"), f)) for f in found]}, indent=2))
    else:
        for kind, rel, n, what in found:
            print(f"{kind:21} {rel}{':' + str(n) if n else ''}  {what}")
        print(f"\n{len(found)} finding(s) in {files} file(s)" + (f"; hosts named: {', '.join(sorted(hosts))}" if hosts else "")
              + ". A clean scan is not a safe skill: read the files.")
    return 2 if found else 0


if __name__ == "__main__":
    sys.exit(main())
