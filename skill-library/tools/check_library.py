#!/usr/bin/env python3
"""Structural check for the skill library. Each failure names what it wants. Exit 1 on any failure.

  python3 tools/check_library.py
"""
import json, pathlib, py_compile, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SK = ROOT / "skills"
CEILING = 100
fails = []


def fail(msg):
    fails.append(msg)


def front(path):
    t = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    if not m:
        return None, t
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1); fm[k.strip()] = v.strip().strip('"')
    return fm, t[m.end():]


index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
listed = [s["name"] for s in index["skills"]]
dirs = sorted(p.name for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_"))

for n in dirs:
    if n not in listed:
        fail(f"index.json: add an entry for skills/{n}")
for n in listed:
    if n not in dirs:
        fail(f"index.json names '{n}' but skills/{n}/ does not exist: remove the entry or add the folder")
if len(set(listed)) != len(listed):
    fail("index.json: duplicate skill name")

readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
router = (SK / "adlc" / "SKILL.md").read_text(encoding="utf-8") if (SK / "adlc" / "SKILL.md").exists() else ""

for n in dirs:
    d = SK / n; f = d / "SKILL.md"
    if not f.exists():
        fail(f"skills/{n}: add SKILL.md"); continue
    fm, body = front(f)
    if fm is None:
        fail(f"skills/{n}/SKILL.md: front matter must be the first lines of the file"); continue
    if fm.get("name") != n:
        fail(f"skills/{n}/SKILL.md: name is '{fm.get('name')}' - it must equal the folder name '{n}' (rename the folder, not the rule)")
    desc = fm.get("description", "")
    if not desc:
        fail(f"skills/{n}/SKILL.md: add a description")
    if len(desc) > 1024:
        fail(f"skills/{n}/SKILL.md: description is {len(desc)} characters; the limit is 1024")
    if "<" in desc or ">" in desc:
        fail(f"skills/{n}/SKILL.md: remove angle brackets from the description")
    if "Covers " not in desc:
        fail(f"skills/{n}/SKILL.md: description needs a 'Covers ...' sentence listing the literal strings a person might type")
    if re.search(r"claude|anthropic", n):
        fail(f"skills/{n}: a skill name may not contain 'claude' or 'anthropic'")
    lines = f.read_text(encoding="utf-8").count("\n")
    if lines > CEILING:
        fail(f"skills/{n}/SKILL.md: {lines} lines; the ceiling is {CEILING} - move detail into references/")
    text = f.read_text(encoding="utf-8")
    mentioned = set(re.findall(r"`((?:references|scripts)/[\w./-]+)`", text)) | set(re.findall(r"python3 ((?:references|scripts)/[\w./-]+)", text))
    for rel in sorted(mentioned):
        if not (d / rel).exists():
            fail(f"skills/{n}/SKILL.md points at {rel}, which does not exist")
    for sub in ("references", "scripts"):
        if (d / sub).is_dir():
            for p in sorted((d / sub).iterdir()):
                if p.is_file() and f"{sub}/{p.name}" not in text:
                    fail(f"skills/{n}/{sub}/{p.name} is never routed to from SKILL.md: add a route or delete the file")
    for p in d.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix == ".py":
            try:
                py_compile.compile(str(p), doraise=True)
            except py_compile.PyCompileError as e:
                fail(f"{p.relative_to(ROOT)} does not compile: {e.msg.strip().splitlines()[-1]}")
        if p.suffix in (".md", ".py", ".json", ".template"):
            t = p.read_text(encoding="utf-8", errors="replace")
            for other in set(re.findall(r"\*\*(adlc(?:-[a-z]+)*)\*\*", t)):
                if other not in dirs:
                    fail(f"{p.relative_to(ROOT)} refers to **{other}**, which is not a skill in this library")
            if re.search(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9/+_-]{16,}", t) or re.search(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY", t):
                fail(f"{p.relative_to(ROOT)} contains something shaped like a credential")
            if re.search(r"\bTODO\b|\bTBD\b|\bFIXME\b", t) and p.name != "gate.py":
                fail(f"{p.relative_to(ROOT)} contains an unfinished marker (TODO/TBD/FIXME)")
    if n != "adlc" and readme and f"`{n}`" not in readme:
        fail(f"README.md: the skill table does not list `{n}`")
    if n != "adlc" and router and n not in router:
        fail(f"skills/adlc/SKILL.md: the dependency order does not place {n}")

if (SK / "_template" / "SKILL.md").exists():
    fail("skills/_template must ship SKILL.md.template, not SKILL.md - otherwise it is loaded as a skill")
for other in set(re.findall(r"adlc-[a-z-]+[a-z]", router)):
    if other not in dirs:
        fail(f"skills/adlc/SKILL.md names {other}, which does not exist")

version = (ROOT / "VERSION").read_text().strip()
m = re.search(r"^## v(\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
if not m or m.group(1) != version or index.get("version") != version:
    fail(f"version must match in VERSION ({version}), the first CHANGELOG.md heading ({m.group(1) if m else 'none'}) and index.json ({index.get('version')})")

for x in fails:
    print("FAIL", x)
print(f"{len(dirs)} skills checked, {len(fails)} failure(s)")
sys.exit(1 if fails else 0)
