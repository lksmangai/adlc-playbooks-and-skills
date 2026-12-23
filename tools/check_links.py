#!/usr/bin/env python3
"""Check what joins the playbooks, the skill library and the packaged downloads to each other.

Fails (exit 1) on:
  - a link from a playbook into this repository whose file or folder does not exist here;
  - a playbook link in the skill library or the guides that points at a section the playbook does not have;
  - a packaged .skill file that differs from the skill folder it was built from, or is missing or extra;
  - rail or stage names in the readiness-grid script that the audit sheet does not use.
Reads only. Standard library only. Usage: python3 tools/check_links.py [repository-root]
"""
import html, pathlib, re, sys, zipfile

ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
REPO = "github.com/lksmangai/adlc-playbooks-and-skills"
HOSTS = {'engineering-playbook': 'engineeringplaybook', 'architecture-playbook': 'archplaybook',
         'dev-playbook': 'devplaybook', 'qa-playbook': 'qaplybook', 'measurement-playbook': 'measurementbook',
         'operations-playbook': 'opsplaybook', 'modernise-or-overlay': 'modernize', 'adlc-audit': 'adlcchecklist', 'discovery-playbook': 'discoveryplaybook', 'playbook-set': 'playbookset'}
fails = []
books = {v: (ROOT / "playbooks" / v / "index.html").read_text(encoding="utf-8") for v in HOSTS.values()}

# 1. playbooks -> repository
n1 = 0
for b, s in books.items():
    for kind, path in sorted(set(re.findall(r'https://' + re.escape(REPO) + r'/(tree|blob|raw)/main/([^"#?]+)', s))):
        n1 += 1
        if not (ROOT / path).exists():
            fails.append(f"playbooks/{b}: links to {path}, which is not in the repository")

# 2. skill library and guides -> playbook sections
n2 = 0
docs = list((ROOT / "skill-library").rglob("*.md")) + list((ROOT / "docs").glob("*.md")) + list(ROOT.glob("*.md")) + list((ROOT / "reference").rglob("*.md"))
for p in sorted(d for d in docs if "dist" not in d.parts):
    for host, frag in re.findall(r'https://agentic-ai-([a-z-]+)\.netlify\.app/#([\w-]+)', p.read_text(encoding="utf-8")):
        if host not in HOSTS:
            fails.append(f"{p.relative_to(ROOT)}: links to an unknown playbook site '{host}'"); continue
        n2 += 1
        if f'id="{frag}"' not in books[HOSTS[host]]:
            fails.append(f"{p.relative_to(ROOT)}: links to #{frag}, which the {host} page does not have")

# 3. packaged downloads == source
SK, DIST = ROOT / "skill-library" / "skills", ROOT / "skill-library" / "dist"
skills = sorted(p.name for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_"))
if DIST.is_dir():
    for name in skills:
        z = DIST / f"{name}.skill"
        if not z.exists():
            fails.append(f"skill-library/dist/{name}.skill is missing: run skill-library/tools/package.py"); continue
        src = {f"{name}/{f.relative_to(SK / name).as_posix()}": f.read_bytes() for f in (SK / name).rglob("*")
               if f.is_file() and "__pycache__" not in f.parts}
        with zipfile.ZipFile(z) as zf:
            got = {i.filename: zf.read(i) for i in zf.infolist() if not i.is_dir()}
        # the packager adds two files to each skill so that one installed alone carries its licence and its edition
        lic, ver = got.pop(f"{name}/LICENSE.txt", None), got.pop(f"{name}/VERSION", None)
        if lic != (ROOT / "skill-library" / "LICENSE").read_bytes() or (ver or b"").decode().strip() != (ROOT / "skill-library" / "VERSION").read_text().strip():
            fails.append(f"skill-library/dist/{name}.skill does not carry the licence and the current version: run skill-library/tools/package.py")
        if got != src:
            diff = sorted(set(got) ^ set(src)) or sorted(k for k in src if got.get(k) != src[k])
            fails.append(f"skill-library/dist/{name}.skill is out of date ({diff[0]}): run skill-library/tools/package.py")
    for z in sorted(DIST.glob("*.skill")):
        if z.stem not in skills:
            fails.append(f"skill-library/dist/{z.name} has no skill folder: delete it or run package.py")
    version = (ROOT / "skill-library" / "VERSION").read_text().strip()
    zips = sorted(p.name for p in DIST.glob("adlc-skills-*.zip"))
    if zips != [f"adlc-skills-{version}.zip"]:
        fails.append(f"skill-library/dist should hold exactly adlc-skills-{version}.zip, found {zips or 'none'}")
    else:
        with zipfile.ZipFile(DIST / zips[0]) as zf:
            for i in zf.infolist():
                rel = i.filename.split("/", 1)[-1]
                src = ROOT / "skill-library" / rel
                if rel == "releases.json":           # the row for a release is written after its zip is built
                    continue
                if not i.is_dir() and (not src.is_file() or src.read_bytes() != zf.read(i)):
                    fails.append(f"skill-library/dist/{zips[0]} is out of date ({rel}): run skill-library/tools/package.py"); break
else:
    fails.append("skill-library/dist/ is missing: the playbooks link to the files in it")

# 4. one vocabulary: the grid script and the audit sheet
grid = (SK / "adlc-readiness-audit" / "scripts" / "grid.py").read_text(encoding="utf-8")
sheet = html.unescape(re.sub(r"<[^>]+>", " ", books["adlcchecklist"]))
sheet = re.sub(r"\s+", " ", sheet).lower()
for block in ("RAILS", "STAGES"):
    m = re.search(block + r"\s*=\s*\[(.*?)\]", grid, re.S)
    for name in re.findall(r'"([^"]+)"', m.group(1)) if m else []:
        if name.lower() not in sheet:
            fails.append(f"grid.py {block} has '{name}', which the audit sheet does not use: change both together")

WORDS = {w: n for n, w in enumerate("zero one two three four five six seven eight nine".split())}
for folder, page in books.items():
    for tens, unit in re.findall(r"\b(twenty|thirty)(?:-(\w+))? skills\b", html.unescape(re.sub(r"<[^>]+>", " ", page)), re.I):
        said = {"twenty": 20, "thirty": 30}[tens.lower()] + (WORDS.get(unit.lower(), -99) if unit else 0)
        if said != len(skills):
            fails.append(f"playbooks/{folder} says {tens}{'-' + unit if unit else ''} skills; the library has {len(skills)}"); break
for x in fails:
    print("FAIL ", x)
print(f"{n1} playbook-to-repository links, {n2} links to playbook sections, {len(skills)} packaged skills checked: {len(fails)} failure(s)")
sys.exit(1 if fails else 0)
