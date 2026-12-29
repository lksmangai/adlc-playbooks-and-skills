#!/usr/bin/env python3
"""Check a data register: what a capability reads, where the copies are, how long each is kept and what erasure does.

  data_register.py check   [--file .adlc/data-register.json] [--json]
        exit 0 nothing missing, 2 gaps listed, 3 no register, 4 register unreadable
  data_register.py receipt <request-id> [--file .adlc/data-register.json]
        print an erasure receipt to fill in: one row for every store that holds personal data, with who removed
        it and, separately, who searched for it afterwards and what they found.
        exit 0 printed, 2 the register has gaps (a receipt from it would miss a store), 3 no register, 4 unreadable.
        A store where erasure has not been tried yet does not stop the receipt: the receipt is that first trial.
  data_register.py schema
        print the format of the register as a JSON Schema, made from the same field lists the check uses. exit 0

The register is JSON: {"version": 1, "capability": "...", "datasets": [...], "stores": [...]}.
  dataset: id, what, owner, class, personal (true|false), purpose, processed_in, and when personal is true:
           basis, and basis_evidence (where that basis is written: a file in the repository, or a link)
  store:   id, holds (dataset ids), keeps_for, removed_by, and when it holds personal data: on_erasure,
           erasure_tested (a date) and erasure_evidence (where the result of that trial is kept)
The owner is a named person, not a team. "not checked yet" and "unknown" count as empty. erasure_tested is a
date that has happened. A pointer that is a file path must exist; a link (anything with ://) or a record id is taken as written.
This reads only. It writes nothing. Exit 1 is a command that could not be understood. Any exit other than 0 means stop.
Run it from anywhere inside the repository: the records are read at its root.
"""
import argparse, datetime, json, os, pathlib, re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

NOT_A_PERSON = {"tbd", "todo", "n/a", "na", "none", "unknown", "owner", "someone", "team", "the", "data", "platform", "agent", "ai", "bot",
                "system", "tbc", "pending", "nobody", "anyone", "everyone", "client", "customer", "lead", "manager", "ops", "support",
                "admin", "engineering", "product", "security", "risk", "compliance", "legal", "squad", "group", "department", "business",
                "office", "function", "of", "and", "not", "checked", "yet", "known"}
NOT_KNOWN = re.compile(r"^\s*(not (yet )?(checked|known|seen)( yet)?|unknown|tbd|tbc|todo|n/?a|\?+|-+)\s*\.?\s*$", re.I)   # the skill's own mark for "nobody has looked"


def names_a_person(v):
    words = re.findall(r"[^\W\d_]+", str(v).lower())
    return bool(words) and not all(w in NOT_A_PERSON for w in words)


def a_past_date(v):
    try:
        return datetime.date.fromisoformat(v) <= datetime.date.today()
    except (ValueError, TypeError):
        return False
NO_PERIOD = re.compile(r"^\s*$|indefinite|forever|for ?ever|permanent|as long as|until further|for debugging|unlimited|tbd|todo|unknown", re.I)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VERSION = 1
DATASET = ["id", "what", "owner", "class", "personal", "purpose", "processed_in"]      # always; then basis, basis_evidence when personal
STORE = ["id", "holds", "keeps_for", "removed_by"]                                     # always; then the three below when it holds personal data
PERSONAL_DATASET, PERSONAL_STORE = ["basis", "basis_evidence"], ["on_erasure", "erasure_tested", "erasure_evidence"]


def schema():
    s = lambda d="": {"type": "string", "minLength": 1, **({"description": d} if d else {})}
    ds = {f: s() for f in DATASET + PERSONAL_DATASET}; ds["personal"] = {"type": "boolean"}
    ds["basis_evidence"] = s("where the basis is written: a file in the repository, or a link")
    st = {f: s() for f in STORE + PERSONAL_STORE}; st["holds"] = {"type": "array", "items": {"type": "string"}, "minItems": 1}
    st["erasure_tested"] = {"type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$"}
    st["erasure_evidence"] = s("where the result of the erasure trial is kept")
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": f"adlc-data-register-v{VERSION}", "title": "ADLC data register",
            "type": "object", "required": ["version", "datasets", "stores"],
            "properties": {"version": {"const": VERSION}, "capability": {"type": "string"},
                           "datasets": {"type": "array", "items": {"type": "object", "required": DATASET, "properties": ds,
                                        "if": {"properties": {"personal": {"const": True}}, "required": ["personal"]},
                                        "then": {"required": PERSONAL_DATASET}}},
                           "stores": {"type": "array", "items": {"type": "object", "required": STORE, "properties": st,
                                      "description": f"a store that holds a personal dataset also requires {', '.join(PERSONAL_STORE)}"}}}}


def pointer(value, base):
    """'' when the pointer can be followed, else what is wrong with it."""
    v = text(value)
    if not v:
        return "is empty"
    if "://" in v or not re.search(r"[/\\]|\.\w{1,5}$", v):          # a link, or a record id such as 'ticket 4412'
        return ""
    return "" if (base / v.split("#")[0]).exists() else f"points at {v}, which is not there"


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def load(path):
    p = pathlib.Path(path)
    if not p.exists():
        print(f"no data register at {path}: nothing has been declared about the data, so nothing can be checked", file=sys.stderr); sys.exit(3)
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(d, dict) or not isinstance(d.get("datasets"), list) or not isinstance(d.get("stores"), list):
            raise ValueError("expected an object with 'datasets' and 'stores' lists")
        if not all(isinstance(x, dict) for x in d["datasets"] + d["stores"]):
            raise ValueError("every dataset and every store is an object")
        return d
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"the data register at {path} cannot be read ({type(e).__name__}: {e}); an unreadable register is never read as clean", file=sys.stderr); sys.exit(4)


def text(x):
    return x.strip() if isinstance(x, str) and not NOT_KNOWN.match(x) else ""          # "not checked yet" is an honest mark and still a gap


def gaps(d, base=pathlib.Path(".")):
    out, ids, personal = [], [], set()
    if d.get("version") != VERSION:
        out.append(f"the register does not say which version of the format it is written in: add \"version\": {VERSION}")
    for n, ds in enumerate(d["datasets"], 1):
        i = text(ds.get("id")) or f"dataset {n}"
        if not text(ds.get("id")):
            out.append(f"{i}: no id")
        if i in ids:
            out.append(f"{i}: listed twice")
        ids.append(i)
        if not names_a_person(text(ds.get("owner"))):
            out.append(f"{i}: no named owner; the owner is the person who can say whether this use is allowed")
        for f in ("what", "class", "purpose", "processed_in"):
            if not text(ds.get(f)):
                out.append(f"{i}: '{f}' is empty")
        if not isinstance(ds.get("personal"), bool):
            out.append(f"{i}: 'personal' must be true or false; unknown is not an answer a register can hold")
        elif ds["personal"]:
            personal.add(i)
            if not text(ds.get("basis")):
                out.append(f"{i}: personal data with no 'basis' (the consent, contract term or rule that allows this use)")
            why = pointer(ds.get("basis_evidence"), base)
            if why:
                out.append(f"{i}: 'basis_evidence' {why}; a basis nobody can be shown is a basis that was said")
    held = set()
    seen = []
    for n, st in enumerate(d["stores"], 1):
        i = text(st.get("id")) or f"store {n}"
        if not text(st.get("id")):
            out.append(f"{i}: no id")
        if i in seen:
            out.append(f"{i}: listed twice")
        seen.append(i)
        holds = [h for h in st.get("holds", []) if isinstance(h, str)] if isinstance(st.get("holds"), list) else []
        if not holds:
            out.append(f"{i}: 'holds' names no dataset")
        for h in holds:
            if h not in ids:
                out.append(f"{i}: holds '{h}', which is not a dataset in this register")
            held.add(h)
        if NO_PERIOD.search(text(st.get("keeps_for"))):
            out.append(f"{i}: 'keeps_for' is not a period ({text(st.get('keeps_for')) or 'empty'}); state how long, or the rule that sets it")
        if not text(st.get("removed_by")):
            out.append(f"{i}: 'removed_by' is empty; a period with nothing that removes the data is a hope")
        if personal & set(holds):
            if not text(st.get("on_erasure")):
                out.append(f"{i}: holds personal data and does not say what an erasure request does here")
            if not (DATE.match(text(st.get("erasure_tested"))) and a_past_date(text(st.get("erasure_tested")))):
                out.append(f"{i}: erasure here has not been tried ('erasure_tested' needs a date that has happened, YYYY-MM-DD); declared is not evidenced")
            else:
                why = pointer(st.get("erasure_evidence"), base)
                if why:
                    out.append(f"{i}: 'erasure_evidence' {why}; the trial has a date and no record of what was found")
    for i in ids:
        if i not in held:
            out.append(f"{i}: no store holds it; a dataset the capability reads is kept somewhere, if only in a trace or a cache")
    return out, personal


def to_root():
    """The records live in .adlc/ at the repository root. Run from a sub-folder, read the same records: move to the
    nearest folder at or above this one that holds .adlc, or failing that .git. With neither, stay where we are."""
    start = os.getcwd()
    for marker in (".adlc", ".git"):
        d = start
        while True:
            if os.path.exists(os.path.join(d, marker)):
                os.chdir(d); return
            up = os.path.dirname(d)
            if up == d:
                break
            d = up


def main():
    here = os.getcwd()
    to_root()
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("check"); c.add_argument("--file", default=".adlc/data-register.json"); c.add_argument("--json", action="store_true")
    r = sub.add_parser("receipt"); r.add_argument("request"); r.add_argument("--file", default=".adlc/data-register.json")
    sub.add_parser("schema")
    a = ap.parse_args()
    if not a.cmd:
        ap.error("give a command: check, receipt or schema")
    if a.cmd == "schema":
        print(json.dumps(schema(), indent=2)); return 0
    if a.file != ".adlc/data-register.json" and not os.path.isabs(a.file):
        a.file = os.path.join(here, a.file)                       # a path you give is read from where you gave it
    d = load(a.file)
    base = pathlib.Path(a.file).resolve().parent
    base = base.parent if base.name == ".adlc" else base          # pointers are written from the repository root
    found, personal = gaps(d, base)
    if a.cmd == "check":
        if a.json:
            print(json.dumps({"capability": d.get("capability"), "datasets": len(d["datasets"]), "stores": len(d["stores"]), "gaps": found}, indent=2))
        else:
            for g in found:
                print(f"gap  {g}")
            print(f"{len(d['datasets'])} dataset(s), {len(d['stores'])} store(s), {len(found)} gap(s)")
        return 2 if found else 0
    blocking = [g for g in found if "erasure here has not been tried" not in g and "'erasure_evidence'" not in g]   # the receipt is what a first trial produces
    if blocking:
        print(f"the register has {len(blocking)} gap(s) that a receipt cannot be drawn through; it could miss a store. Run 'check' and close them first.", file=sys.stderr)
        return 2
    rows = [s for s in d["stores"] if isinstance(s.get("holds"), list) and personal & {h for h in s["holds"] if isinstance(h, str)}]
    print(f"Erasure receipt   request: {a.request}   capability: {d.get('capability', '')}")
    print("received: ________   legal hold checked: ________ by ________")
    print(f"{'store':22} {'action':40} {'removed by':11} {'date':9} {'searched by':12} found afterwards")
    for s in rows:
        print(f"{text(s.get('id')):22} {text(s.get('on_erasure')):40} {'________':11} {'________':9} {'________':12} yes / no")
    print(f"closed: when every one of the {len(rows)} row(s) is dated, each was searched afterwards by someone other than whoever removed it,")
    print("        and every search reads no. A blank row is a store that still holds the data; a 'yes' re-opens that row.")
    print("keep:   this receipt, with the queries used for each search, where the register's erasure_evidence points.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
