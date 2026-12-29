#!/usr/bin/env python3
"""Structural check for the skill library. Each failure names what it wants. Exit 1 on any failure.

  python3 tools/check_library.py

Reads only: it compiles scripts in memory and writes nothing into the tree it checks.
"""
import json, pathlib, re, sys, hashlib
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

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
        fail(f"skills/{n}/SKILL.md: description is {len(desc)} characters; the Agent Skills format allows at most 1024, and this library's own ceiling is 650")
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
                compile(p.read_text(encoding="utf-8"), str(p), "exec")
            except SyntaxError as e:
                fail(f"{p.relative_to(ROOT)} does not compile: line {e.lineno}: {e.msg}")
        if p.suffix in (".md", ".py", ".json", ".template"):
            t = p.read_text(encoding="utf-8", errors="replace")
            for other in set(re.findall(r"\*\*(adlc(?:-[a-z]+)*)\*\*", t)):
                if other not in dirs:
                    fail(f"{p.relative_to(ROOT)} refers to **{other}**, which is not a skill in this library")
            if re.search(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9/+_-]{16,}", t) or re.search(r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY", t):
                fail(f"{p.relative_to(ROOT)} contains something shaped like a credential")
            if re.search(r"\bTODO\b|\bTBD\b|\bFIXME\b", t) and p.name != "gate.py":
                fail(f"{p.relative_to(ROOT)} contains an unfinished marker (TODO/TBD/FIXME)")
    if ".adlc/profile.md" not in text:
        fail(f"skills/{n}/SKILL.md: add the one-line pointer to `.adlc/profile.md` (the repository comes first)")
    for p in sorted((d / "references").glob("*.md")) if (d / "references").is_dir() else []:
        tail = ([l for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] or [""])[-1]
        if not re.match(r"Go deeper:.*https://", tail):
            fail(f"{p.relative_to(ROOT)}: the last line must be 'Go deeper: <playbook link>'")
        _body = [l for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        _first = next((k for k, l in enumerate(_body) if l.startswith("Go deeper:")), len(_body))
        if any(not l.startswith("Go deeper:") for l in _body[_first:]):
            fail(f"{p.relative_to(ROOT)}: a 'Go deeper:' line has text after it. The links close the file; a reader stops at the first one")
    if n != "adlc" and readme and f"`{n}`" not in readme:
        fail(f"README.md: the skill table does not list `{n}`")
    if n != "adlc" and router and n not in router:
        fail(f"skills/adlc/SKILL.md: the dependency order does not place {n}")

_quick = (SK / "adlc" / "references" / "quick-index.md").read_text(encoding="utf-8") if (SK / "adlc" / "references" / "quick-index.md").exists() else ""
_journey = (SK / "adlc" / "references" / "journey.md").read_text(encoding="utf-8") if (SK / "adlc" / "references" / "journey.md").exists() else ""
for n in dirs:
    if n == "adlc":
        continue
    if not re.search(r"\b" + re.escape(n) + r"\b(?!-)", _quick):
        fail(f"skills/adlc/references/quick-index.md has no row for {n}: a request that names its literal phrase finds nothing")
    if not re.search(r"`" + re.escape(n) + r"`", _journey):
        fail(f"skills/adlc/references/journey.md does not place {n}: give it a step, or a row under 'Skills that belong to no single step'")
    _fm = re.match(r"---\n(.*?)\n---\n", (SK / n / "SKILL.md").read_text(encoding="utf-8"), re.S) if (SK / n / "SKILL.md").exists() else None
    _v = re.search(r'^metadata:\n(?:  .*\n)*?  version: "([^"]+)"', _fm.group(1) + "\n", re.M) if _fm else None
    if _fm and (not _v or _v.group(1) != (ROOT / "VERSION").read_text().strip()):
        fail(f"skills/{n}/SKILL.md: the front matter must carry metadata.version \"{(ROOT / 'VERSION').read_text().strip()}\" (it says {_v.group(1) if _v else 'nothing'}); a loader reads the front matter, not the VERSION file")
    if (SK / n / "SKILL.md").exists() and (front(SK / n / "SKILL.md")[0] or {}).get("license") != "MIT":
        fail(f"skills/{n}/SKILL.md: add 'license: MIT' to the front matter; a skill installed alone must say what it is licensed under")
    if (SK / n / "SKILL.md").exists():
        _comp = (front(SK / n / "SKILL.md")[0] or {}).get("compatibility") or ""
        _has = any((SK / n / "scripts").glob("*.py")) if (SK / n / "scripts").is_dir() else False
        if _has and "Python" not in str(_comp):
            fail(f"skills/{n}/SKILL.md: it ships scripts, so 'compatibility' in the front matter must say they need Python")
        if not _has and _comp:
            fail(f"skills/{n}/SKILL.md: 'compatibility' is set but the skill ships no script; the format says to leave it out unless there is a requirement")
        if len(str(_comp)) > 500:
            fail(f"skills/{n}/SKILL.md: 'compatibility' is over the format's 500 characters")
if (SK / "_template" / "SKILL.md").exists():
    fail("skills/_template must ship SKILL.md.template, not SKILL.md - otherwise it is loaded as a skill")
for other in set(re.findall(r"adlc-[a-z-]+[a-z]", router)):
    if other not in dirs:
        fail(f"skills/adlc/SKILL.md names {other}, which does not exist")

# routing cases: every skill is tested from both sides of its boundary
try:
    cases = json.loads((ROOT / "tests" / "routing-cases.json").read_text(encoding="utf-8")).get("cases", {})
except (OSError, ValueError) as e:
    cases = {}; fail(f"tests/routing-cases.json cannot be read: {e}")
targets, seen = set(), {}
for n in dirs:
    c = cases.get(n)
    if not isinstance(c, dict):
        fail(f"tests/routing-cases.json: add an entry for {n} (at least 3 must_select and 2 near_miss)"); continue
    if len(c.get("must_select", [])) < 3 or len(c.get("near_miss", [])) < 2:
        fail(f"tests/routing-cases.json: {n} needs at least 3 must_select and 2 near_miss")
    for prompt in c.get("must_select", []):
        if seen.setdefault(prompt.strip().lower(), n) != n:
            fail(f"tests/routing-cases.json: the prompt {prompt!r} must select both {seen[prompt.strip().lower()]} and {n}")
    for pair in c.get("near_miss", []):
        if not (isinstance(pair, list) and len(pair) == 2):
            fail(f"tests/routing-cases.json: {n} near_miss entries are [prompt, the skill that should be chosen]"); continue
        if pair[1] == n:
            fail(f"tests/routing-cases.json: {n} lists itself as the right answer to its own near miss {pair[0]!r}")
        elif pair[1] not in dirs:
            fail(f"tests/routing-cases.json: {n} near miss points at {pair[1]}, which is not a skill")
        targets.add(pair[1])
both_sides = {}
for n in dirs:
    c = cases.get(n) or {}
    for prompt in c.get("must_select", []):
        both_sides.setdefault(" ".join(str(prompt).split()).lower(), []).append("must_select")
    for pair in c.get("near_miss", []):
        if isinstance(pair, list) and pair:
            both_sides.setdefault(" ".join(str(pair[0]).split()).lower(), []).append("near_miss")
for prompt, kinds in sorted(both_sides.items()):
    if len(set(kinds)) > 1:
        fail(f"tests/routing-cases.json: the prompt {prompt!r} is both a must_select and a near_miss; reword one, or the scorer drops an expectation")
    elif kinds.count("near_miss") > 1:
        fail(f"tests/routing-cases.json: the prompt {prompt!r} is a near miss for two skills; the scorer can hold one expectation for a prompt")

# the other side of every boundary at once: requests that use the library's words and are not its work
try:
    _none = json.loads((ROOT / "tests" / "routing-cases.json").read_text(encoding="utf-8")).get("no_skill", [])
except (OSError, ValueError):
    _none = []
if not isinstance(_none, list) or len([p for p in _none if isinstance(p, str) and p.strip()]) < 5:
    fail("tests/routing-cases.json: 'no_skill' needs at least 5 prompts that should load nothing; a router that is never tested on what is not its work is only half tested")
else:
    for prompt in _none:
        if " ".join(str(prompt).split()).lower() in both_sides:
            fail(f"tests/routing-cases.json: the prompt {prompt!r} is in 'no_skill' and is also a case for a skill; it cannot be both")

# a released version's changelog entry is never rewritten
rel_path = ROOT / "releases.json"
if rel_path.exists():
    try:
        sealed = json.loads(rel_path.read_text(encoding="utf-8"))["released"]
        log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        for row in sealed:
            m = re.search(r"^## v%s[^\n]*\n(.*?)(?=^## v|\Z)" % re.escape(str(row["version"])), log, re.S | re.M)
            if not m:
                fail(f"CHANGELOG.md: no entry for v{row['version']}, which releases.json records as released")
            elif hashlib.sha256(m.group(1).strip().encode("utf-8")).hexdigest() != row["changelog_sha256"]:
                fail(f"CHANGELOG.md: the entry for v{row['version']} was changed after it was released; put the change under the current version")
    except (ValueError, KeyError, TypeError) as e:
        fail(f"releases.json: cannot be read ({type(e).__name__}: {e})")

# every skill states its rules under a heading that starts "## Rules", and adds at most two headings of its own
for d in sorted(p for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_")):
    heads = re.findall(r"^## (.+)$", (d / "SKILL.md").read_text(encoding="utf-8"), re.M) if (d / "SKILL.md").exists() else []
    if not any(re.match(r"Rules\b", h) for h in heads):
        fail(f"skills/{d.name}/SKILL.md: no '## Rules' heading; what is a rule goes under it")
    own = [h for h in heads if not re.match(r"(Routing|Procedure|Rules)\b", h)]
    if d.name != "adlc" and len(own) > 2:
        fail(f"skills/{d.name}/SKILL.md: {len(own)} headings beyond Routing, Procedure and Rules ({', '.join(own)}); two at most")

# an option shown beside a script in a skill's documents must exist in that script
for d in sorted(p for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_")):
    sources = {p.name: p.read_text(encoding="utf-8") for p in d.glob("scripts/*.py")}
    for md in [d / "SKILL.md", *sorted(d.glob("references/*.md"))]:
        if not md.exists():
            continue
        for line in md.read_text(encoding="utf-8").splitlines():
            for m in re.finditer(r"\b([a-z_]+\.py)\b([^`|#\n]*)", line):
                for opt in re.findall(r"(?<![\w-])--[a-z][a-z-]+", m.group(2)) if m.group(1) in sources else []:
                    if f'"{opt}"' not in sources[m.group(1)]:
                        fail(f"{md.relative_to(ROOT)}: shows {m.group(1)} {opt}, and the script has no such option")

# a description is read in every session by everyone: 450 characters is the aim, 650 the ceiling
for d in sorted(p for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_")):
    m = re.search(r'^description:\s*"?(.*?)"?\s*$', (d / "SKILL.md").read_text(encoding="utf-8"), re.M) if (d / "SKILL.md").exists() else None
    if m and len(m.group(1)) > 650:
        fail(f"skills/{d.name}/SKILL.md: the description is {len(m.group(1))} characters; 650 is the ceiling. Move a literal into the router's index")

# a script says, in its own help text, what its exit codes mean
for p in sorted(SK.glob("*/scripts/*.py")):
    doc = re.search(r'"""(.*?)"""', p.read_text(encoding="utf-8"), re.S)
    if not doc or not re.search(r"\bexit\b", doc.group(1), re.I):
        fail(f"{p.relative_to(ROOT)}: the docstring does not say what the exit codes mean; a caller reads them, so the script states them")

# a skill named in the router or its index exists
for md in [SK / "adlc" / "SKILL.md", *sorted((SK / "adlc" / "references").glob("*.md"))]:
    for name in sorted(set(re.findall(r"\badlc-[a-z]+(?:-[a-z]+)*\b", md.read_text(encoding="utf-8")))):
        if name not in dirs and name not in ("adlc-skills", "adlc-playbooks-and-skills"):
            fail(f"{md.relative_to(ROOT)}: names {name}, and there is no such skill")

# every helper script has a test class
_readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
_kept = re.search(r"Everything lives in `\.adlc/`(.*?)(?=^## |\Z)", _readme, re.S | re.M)
for p in sorted(SK.glob("*/scripts/*.py"), key=lambda q: q.as_posix()):
    for rel in sorted(set(re.findall(r"\.adlc[/\\]{1,2}([A-Za-z0-9_-]+\.json)", p.read_text(encoding="utf-8")) + re.findall(r'"\.adlc", "([A-Za-z0-9_-]+\.json)"', p.read_text(encoding="utf-8")))):
        if _kept and f"`{rel}`" not in _kept.group(1):
            fail(f"README.md: the table of what lives in .adlc/ has no row for `{rel}`, which {p.relative_to(ROOT).as_posix()} reads or writes")
tests_src = (ROOT / "tests" / "test_scripts.py").read_text(encoding="utf-8") if (ROOT / "tests" / "test_scripts.py").exists() else ""
for p in sorted(SK.glob("*/scripts/*.py")):
    if f'script = "{p.relative_to(SK).as_posix()}"' not in tests_src:
        fail(f"{p.relative_to(ROOT)}: add a test class for it in tests/test_scripts.py (script = \"{p.relative_to(SK).as_posix()}\")")

# the README's count of skills is the number of skill folders
WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty"}
def in_words(k):
    return WORDS[k] if k < 20 else TENS[k // 10 * 10] + ("-" + WORDS[k % 10] if k % 10 else "")
want = in_words(len(dirs)) if len(dirs) < 60 else str(len(dirs))
for said in re.findall(r"\b((?:twenty|thirty|forty|fifty)(?:-[a-z]+)?|\d+) (?:skills|folders)\b", readme, re.I):
    if said.lower() not in (want, str(len(dirs))):
        fail(f"README.md says {said!r} skills or folders; there are {len(dirs)} ({want})")

for n in cases:
    if n not in dirs:
        fail(f"tests/routing-cases.json has cases for {n}, which is not a skill")
for n in dirs:
    if cases and n not in targets:
        fail(f"tests/routing-cases.json: no other skill has a near miss that should land on {n}; add one to a neighbour")

# every file the library's own documents tell a reader to open exists
for doc in ("README.md", "CONTRIBUTING.md"):
    t = (ROOT / doc).read_text(encoding="utf-8") if (ROOT / doc).exists() else ""
    for ref in sorted(set(re.findall(r"`((?:tools|tests|profiles|skills)/[\w./-]+\.[a-z]+|[A-Z][A-Z_-]+\.md|LICENSE|VERSION)`", t)) - {"SKILL.md"}):
        if not (ROOT / ref).exists():
            fail(f"{doc} points at `{ref}`, which is not in the library")
if not (ROOT / "LICENSE").exists():
    fail("add LICENSE: a library meant to be copied says under what terms")
if list(SK.rglob("__pycache__")):
    fail("remove __pycache__ from skills/: something wrote bytecode into the tree (run scripts with PYTHONDONTWRITEBYTECODE=1)")

version = (ROOT / "VERSION").read_text().strip()
m = re.search(r"^## v(\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
if not m or m.group(1) != version or index.get("version") != version:
    fail(f"version must match in VERSION ({version}), the first CHANGELOG.md heading ({m.group(1) if m else 'none'}) and index.json ({index.get('version')})")

_pl = ROOT / ".claude-plugin" / "plugin.json"
try:
    _said = json.loads(_pl.read_text(encoding="utf-8")).get("version") if _pl.exists() else version
    if _said != version:
        fail(f".claude-plugin/plugin.json says version {_said}; VERSION says {version}. Someone who installed the plugin is kept on the old one until they match")
except (ValueError, AttributeError) as e:
    fail(f".claude-plugin/plugin.json cannot be read: {e}")

for x in fails:
    print("FAIL", x)
try:
    if rel_path.exists() and version not in [str(r["version"]) for r in json.loads(rel_path.read_text(encoding="utf-8"))["released"]]:
        print(f"note: v{version} is not recorded as published. This is a build made before release; after publishing, run tools/package.py --seal")
except (ValueError, KeyError, TypeError, NameError):
    pass
try:                                               # was skill selection measured for these descriptions and cases?
    stamp = json.loads((ROOT / "tests" / "results" / "measured.json").read_text(encoding="utf-8"))
    h = hashlib.sha256()
    for d in sorted(p for p in SK.iterdir() if p.is_dir() and not p.name.startswith("_")):
        m_ = re.search(r'^description:\s*(.*)$', (d / "SKILL.md").read_text(encoding="utf-8"), re.M)
        h.update((d.name + "\n" + (m_.group(1) if m_ else "") + "\n").encode("utf-8"))
    now = {"descriptions_sha256": h.hexdigest(), "cases_sha256": hashlib.sha256((ROOT / "tests" / "routing-cases.json").read_bytes().replace(b"\r\n", b"\n")).hexdigest()}
    changed = [k.split("_")[0] for k in now if stamp.get(k) != now[k]]
    if changed:
        print(f"note: the {' and the '.join(changed)} changed since skill selection was last measured ({stamp.get('date')}: {stamp.get('passed')}/{stamp.get('total')}). "
              "That figure does not describe this build; record a new run (tests/ROUTING-RESULTS.md).")
except (OSError, ValueError, TypeError):
    print("note: this copy holds no record of a skill-selection measurement (tests/results/measured.json), so none is claimed for it")
print(f"{len(dirs)} skills checked, {len(fails)} failure(s)")
sys.exit(1 if fails else 0)
