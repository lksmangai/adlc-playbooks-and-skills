#!/usr/bin/env python3
"""Check what joins the playbooks, the skill library and the packaged downloads to each other.

Fails (exit 1) on:
  - a link from a playbook into this repository whose file or folder does not exist here;
  - a playbook link in the skill library or the guides that points at a section the playbook does not have;
  - a packaged .skill file that differs from the skill folder it was built from, or is missing or extra;
  - rail or stage names in the readiness-grid script that the audit sheet does not use.
Reads only. Standard library only. Usage: python3 tools/check_links.py [repository-root]
"""
import html, json, pathlib, re, sys, zipfile
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
REPO = "github.com/lksmangai/adlc-playbooks-and-skills"
HOSTS = {'engineering-playbook': 'engineering-playbook', 'architecture-playbook': 'architecture-playbook',
         'dev-playbook': 'dev-playbook', 'qa-playbook': 'qa-playbook', 'measurement-playbook': 'measurement-playbook',
         'operations-playbook': 'operations-playbook', 'modernise-or-overlay-or-replace': 'modernise-or-overlay-or-replace', 'adlc-audit': 'adlc-audit', 'discovery-playbook': 'discovery-playbook', 'playbook-set': 'playbook-set'}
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
    for host, frag in re.findall(r'https://lksmangai\.github\.io/adlc-playbooks-and-skills/([a-z-]+)/#([\w-]+)', p.read_text(encoding="utf-8")):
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
    import hashlib
    sums = DIST / "SHA256SUMS"
    want = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in sorted(DIST.iterdir()) if p.name != "SHA256SUMS")
    if not sums.exists() or sums.read_text(encoding="utf-8") != want:
        fails.append("skill-library/dist/SHA256SUMS is missing or does not match the files beside it: run skill-library/tools/package.py")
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
                if rel == "BUILD.json":              # written by the packager: check what it says, not a source file
                    _b = json.loads(zf.read(i))
                    if _b.get("version") != (ROOT / "skill-library" / "VERSION").read_text().strip() or _b.get("skills") != len([d for d in (ROOT / "skill-library" / "skills").iterdir() if (d / "SKILL.md").exists()]) or not _b.get("tests_passed"):
                        fails.append(f"skill-library/dist/{zips[0]}: BUILD.json does not describe this build: run skill-library/tools/package.py")
                    continue
                if not i.is_dir() and (not src.is_file() or src.read_bytes() != zf.read(i)):
                    fails.append(f"skill-library/dist/{zips[0]} is out of date ({rel}): run skill-library/tools/package.py"); break
else:
    fails.append("skill-library/dist/ is missing: the playbooks link to the files in it")

# 4. one vocabulary: the grid script and the audit sheet
grid = (SK / "adlc-readiness-audit" / "scripts" / "grid.py").read_text(encoding="utf-8")
sheet = html.unescape(re.sub(r"<[^>]+>", " ", books["adlc-audit"]))
sheet = re.sub(r"\s+", " ", sheet).lower()
for block in ("RAILS", "STAGES"):
    m = re.search(block + r"\s*=\s*\[(.*?)\]", grid, re.S)
    for name in re.findall(r'"([^"]+)"', m.group(1)) if m else []:
        if name.lower() not in sheet:
            fails.append(f"grid.py {block} has '{name}', which the audit sheet does not use: change both together")
_m = re.search(r"WORD\s*=\s*\[(.*?)\]", grid, re.S)
for name in re.findall(r'"([^"]+)"', _m.group(1)) if _m else []:
    if name.lower() not in sheet:
        fails.append(f"grid.py WORD has '{name}', which the audit sheet does not use: change both together")
_eng = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", books["engineering-playbook"]))).lower()
_gates = re.findall(r"^\| (\d) ([^|]+?) \|", (SK / "adlc-gate-record" / "references" / "nine-gates.md").read_text(encoding="utf-8"), re.M)
if [n for n, _ in _gates] != [str(i) for i in range(1, 10)]:
    fails.append("skills/adlc-gate-record/references/nine-gates.md should list gates 1 to 9, in order")
for _n, name in _gates:
    if name.lower() not in _eng:
        fails.append(f"nine-gates.md calls gate {_n} '{name}', which the Engineering playbook does not: change both together")

# no credential-shaped text anywhere that is published (the library check covers the skills; this covers the rest)
for _p in sorted(ROOT.rglob("*")):
    if _p.is_file() and _p.suffix in (".md", ".py", ".json", ".yml", ".yaml", ".html", ".txt") and ".git" not in _p.parts and "dist" not in _p.parts and "tests" not in _p.parts:
        _t = _p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9/+_-]{20,}['\"]", _t) or re.search(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{30,}", _t):
            fails.append(f"{_p.relative_to(ROOT)} contains something shaped like a credential")

# 5. the same list in a playbook and in a skill
_art = set(re.findall(r"\bAR-\d\d\b", (SK / "adlc" / "references" / "artefacts.md").read_text(encoding="utf-8")))
_art_book = set(re.findall(r"\bAR-\d\d\b", books["engineering-playbook"]))
if _art != _art_book:
    fails.append(f"the artefact register differs between the Engineering playbook and skills/adlc/references/artefacts.md: {sorted(_art ^ _art_book)}")
_cw = (SK / "adlc" / "references" / "crosswalk.md").read_text(encoding="utf-8")
_m = re.search(r"## Published frameworks(.*?)(?=\n## |\nGo deeper)", _cw, re.S)
_key = lambda t: re.sub(r"[^a-z0-9]+", " ", html.unescape(re.sub(r"<[^>]+>", "", t)).lower()).split()[:3]
_skill_rows = [_key(r) for r in re.findall(r"^\| ([^|]+) \|", _m.group(1) if _m else "", re.M) if not set(r) <= set("- ") and r.strip() != "Framework"]
_h = re.search(r'id="cw-frameworks".*?<tbody>(.*?)</tbody>', books.get("playbook-set", ""), re.S)
_hub_rows = [_key(r) for r in re.findall(r"<tr><td>(.*?)</td>", _h.group(1) if _h else "", re.S)]
if sorted(_skill_rows) != sorted(_hub_rows):
    fails.append(f"the published-frameworks table differs between the front door and skills/adlc/references/crosswalk.md: {[r for r in _skill_rows + _hub_rows if (r in _skill_rows) != (r in _hub_rows)]}")

# the catalogue and the playbook guide state counts; they must be the counts
_cat = (ROOT / "docs" / "skills.md").read_text(encoding="utf-8")
_scripts = sorted((ROOT / "skill-library" / "skills").glob("*/scripts/*.py"))
_with = {p.parent.parent.name for p in _scripts}
_m = re.search(r"Version (\S+?)\. .*?in (\d+) cases helper scripts \((\d+) in all\)", _cat, re.S)
_ver = (ROOT / "skill-library" / "VERSION").read_text().strip()
if not _m or (_m.group(1), int(_m.group(2)), int(_m.group(3))) != (_ver, len(_with), len(_scripts)):
    fails.append(f"docs/skills.md should open with version {_ver}, {len(_with)} skills with helper scripts and {len(_scripts)} scripts; it says {_m.groups() if _m else 'something else'}")
for _s in _scripts:
    if _s.name not in _cat:
        fails.append(f"docs/skills.md does not name {_s.parent.parent.name}/scripts/{_s.name}")
_NUM = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
_say = lambda n: _NUM[n] if n < len(_NUM) else str(n)
_pages = len([d for d in (ROOT / "playbooks").iterdir() if (d / "index.html").exists()])
for _file, _pattern, _want in (
        ("docs/getting-started.md", r"(\w+) skills call small Python scripts \((\w+) scripts in all\)", (_say(len(_with)), _say(len(_scripts)))),
        ("docs/release-notes.md", r"for (\w+) of them, standard-library scripts", (_say(len(_with)),)),
        ("docs/maintaining.md", r"Search all (\w+) pages for links", (_say(_pages),)),
        ("docs/maintaining.md", r"publishes all (\w+) pages together", (_say(_pages),))):
    _t = (ROOT / _file).read_text(encoding="utf-8") if (ROOT / _file).exists() else ""
    _m = re.search(_pattern, _t, re.I)
    if not _m or tuple(g.lower() for g in _m.groups()) != _want:
        fails.append(f"{_file} should say {' and '.join(_want)} where it counts ({_pattern.split('(')[0].strip() or 'skills with scripts'}...); it says {_m.groups() if _m else 'nothing that matches'}")
_map = (ROOT / "docs" / "how-they-fit.md").read_text(encoding="utf-8")
_mapped = set(re.findall(r"`(adlc[\w-]*)`", _map))
_all = {d.name for d in (ROOT / "skill-library" / "skills").iterdir() if (d / "SKILL.md").exists()}
for _n in sorted(_all - _mapped - {"adlc"}):
    fails.append(f"docs/how-they-fit.md has no row for {_n}: the map lists every skill beside the playbook section it carries")
for _n in sorted(_mapped - _all):
    fails.append(f"docs/how-they-fit.md names {_n}, which is not a skill in the library")
def _data(path, key, shape):
    """A data file read for one key. A file that cannot be read as that shape is a named failure, never a traceback."""
    if not path.exists():
        return shape()
    try:
        value = json.loads(path.read_text(encoding="utf-8"))[key]
        assert isinstance(value, shape)
        if key == "editions":
            assert all(isinstance(rows, list) and all(isinstance(r, dict) and {"playbook", "anchor", "skill", "reference"} <= set(r) for r in rows) for rows in value.values())
        return value
    except (ValueError, KeyError, TypeError, AssertionError):
        fails.append(f'{path.relative_to(ROOT)} cannot be read: it should hold "{key}" as {"a table of editions, each a list of rows with playbook, anchor, skill and reference" if key == "editions" else "a table of old path to new address" if key == "moved" else "numbers"}')
        return shape()


# what each edition added is data: the section, and the reference that carries it, must still point at each other
_ed = ROOT / "docs" / "editions.json"
for _edition, _rows in _data(_ed, "editions", dict).items():
    for _r in _rows:
        _page = books.get(_r["playbook"], "")
        _ref = ROOT / "skill-library" / "skills" / _r["skill"] / "references" / _r["reference"]
        _what = f'docs/editions.json, {_edition}: {_r["playbook"]}#{_r["anchor"]} and {_r["skill"]}/references/{_r["reference"]}'
        if f'id="{_r["anchor"]}"' not in _page:
            fails.append(f"{_what}: the playbook has no section with that id")
        elif not _ref.exists():
            fails.append(f"{_what}: the reference is not there")
        elif not re.search(rf'^Go deeper: \S*/{re.escape(_r["playbook"])}/#{re.escape(_r["anchor"])}\s*$', _ref.read_text(encoding="utf-8"), re.M):
            fails.append(f"{_what}: the reference does not end in a link to that section")
_mv = ROOT / "tools" / "moved.json"
for _old in _data(_mv, "moved", dict):
    if (ROOT / "playbooks" / _old / "index.html").exists():
        fails.append(f"tools/moved.json says {_old} has moved, and playbooks/{_old}/ is still here: the forwarding page would replace it")
# the routing figure the guides quote is the one that was measured
_st = ROOT / "skill-library" / "tests" / "results" / "measured.json"
if _st.exists():
    try:
        _stamp = json.loads(_st.read_text(encoding="utf-8")); _fig = f"{int(_stamp['passed'])} of {int(_stamp['total'])}"; _tot = str(int(_stamp["total"]))
    except (ValueError, KeyError, TypeError):
        fails.append("skill-library/tests/results/measured.json cannot be read: it should hold passed and total as numbers"); _stamp = None
    if _stamp:
        for _f, _need in (("docs/getting-started.md", _fig), ("README.md", _fig), ("docs/release-notes.md", _fig)):
            if _need not in (ROOT / _f).read_text(encoding="utf-8"):
                fails.append(f'{_f} does not quote the measured routing figure ("{_need}"; measured.json says {_fig})')
# the behaviour record holds what its table counts: three outputs an arm for every task, and one rubric
for _dir in sorted((ROOT / "skill-library" / "tests" / "results").glob("behaviour-*")):
    if not (_dir / "RUBRIC.md").exists():
        fails.append(f"{_dir.relative_to(ROOT)} has no RUBRIC.md: the rubric is written before the runs and kept with them")
    for _task in sorted(_dir.glob("*.TASK.txt")):
        _t = _task.name[:-len(".TASK.txt")]
        for _arm in ("with", "without"):
            _n = len(list(_dir.glob(f"{_t}-{_arm}-[0-9]*.md")))
            if _n != 3:
                fails.append(f"{_dir.relative_to(ROOT)}: task '{_t}' has {_n} output(s) {_arm} the skill; the results table counts three")
for _dir in sorted((ROOT / "skill-library" / "tests" / "results").glob("evaluation-*")):
    _tasks = sorted(p.name[:-len(".TASK.txt")] for p in _dir.glob("*.TASK.txt"))
    for _need in ("RUBRIC.md", "scores/FINAL.json", "scores/KEY.json"):
        if not (_dir / _need).exists():
            fails.append(f"{_dir.relative_to(ROOT)} has no {_need}")
    for _run in sorted(d for d in (_dir / "answers").iterdir() if d.is_dir()) if (_dir / "answers").is_dir() else []:
        _lost = [t for t in _tasks if not (_run / f"{t}.md").exists()]
        if _lost:
            fails.append(f"{_dir.relative_to(ROOT)}: run '{_run.name}' has no answer for {', '.join(_lost)}; the results table counts every one")
# a guide nobody links to is a guide nobody finds
_reach = (ROOT / "README.md").read_text(encoding="utf-8") + "".join(p.read_text(encoding="utf-8") for p in sorted((ROOT / "docs").glob("*.md")))
for _doc in sorted((ROOT / "docs").glob("*.md")):
    if not re.search(r"\]\((?:docs/|\./)?" + re.escape(_doc.name) + r"(?:#[\w-]*)?\)", _reach.replace(_doc.read_text(encoding="utf-8"), "")):
        fails.append(f"docs/{_doc.name} is linked from neither README.md nor another guide: add it to the README's list of guides")
# every section an edition added can be found from its page's own menu
for _edition, _rows in _data(_ed, "editions", dict).items():
    for _r in _rows:
        _page = books.get(_r["playbook"], "")
        _menu = re.search(r'<(nav|aside)\b[^>]*id="sidenav"[^>]*>.*?</\1>', _page, re.S)
        if _menu and f'id="{_r["anchor"]}"' in _page and f'href="#{_r["anchor"]}"' not in _menu.group(0):
            fails.append(f'{_r["playbook"]}: the section #{_r["anchor"]} is listed in docs/editions.json for {_edition} and is not in the page\'s side menu')
_guide = (ROOT / "docs" / "playbooks.md").read_text(encoding="utf-8")
for _folder, _figs in re.findall(r"^\| [^|]+ \| `([\w-]+)` \| [^|]+ \| (\d+)(?: diagrams)? \|", _guide, re.M):
    _page = ROOT / "playbooks" / _folder / "index.html"
    if not _page.exists():
        fails.append(f"docs/playbooks.md lists the folder {_folder}, which is not under playbooks/"); continue
    _n = re.search(r"Figures in this playbook \((\d+)\)", _page.read_text(encoding="utf-8"))
    if _n and _n.group(1) != _figs:
        fails.append(f"docs/playbooks.md says {_folder} has {_figs} figures; the page lists {_n.group(1)}")
_listed = set(re.findall(r"^\| [^|]+ \| `([\w-]+)` \|", _guide, re.M))
for _d in sorted(p.name for p in (ROOT / "playbooks").iterdir() if p.is_dir()):
    if _d not in _listed:
        fails.append(f"docs/playbooks.md does not list the folder {_d}")

# every page carries the edition of the skill library it was published with
for _folder, _page in books.items():
    _e = re.search(r"Edition (\d+\.\d+\.\d+)", _page)
    if not _e or _e.group(1) != _ver:
        fails.append(f"playbooks/{_folder} says edition {_e.group(1) if _e else 'nothing'}; the skill library is {_ver}")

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
