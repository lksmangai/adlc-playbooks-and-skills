#!/usr/bin/env python3
"""Check a data register: what a capability reads, where the copies are, how long each is kept and what erasure does.

  data_register.py check   [--file .adlc/data-register.json] [--json]
        exit 0 nothing missing, 2 gaps listed, 3 no register, 4 register unreadable
  data_register.py receipt <request-id> [--file .adlc/data-register.json]
        print an erasure receipt to fill in: one row for every store that holds personal data.
        exit 0 printed, 2 the register has gaps (a receipt from it would miss a store), 3 no register, 4 unreadable

The register is JSON: {"capability": "...", "datasets": [...], "stores": [...]}.
  dataset: id, what, owner, class, personal (true|false), purpose, processed_in, and basis when personal is true
  store:   id, holds (dataset ids), keeps_for, removed_by, and when it holds personal data: on_erasure, erasure_tested (a date)
This reads only. It writes nothing. Exit 1 is a command that could not be understood. Any exit other than 0 means stop.
"""
import argparse, json, pathlib, re, sys

NOT_A_PERSON = {"", "tbd", "todo", "n/a", "na", "none", "unknown", "owner", "someone", "team", "?"}
NO_PERIOD = re.compile(r"^\s*$|indefinite|forever|for ?ever|permanent|as long as|until further|for debugging|unlimited|tbd|todo|unknown", re.I)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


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
    return x.strip() if isinstance(x, str) else ""


def gaps(d):
    out, ids, personal = [], [], set()
    for n, ds in enumerate(d["datasets"], 1):
        i = text(ds.get("id")) or f"dataset {n}"
        if not text(ds.get("id")):
            out.append(f"{i}: no id")
        if i in ids:
            out.append(f"{i}: listed twice")
        ids.append(i)
        if text(ds.get("owner")).lower() in NOT_A_PERSON:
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
    held = set()
    seen = []
    for n, st in enumerate(d["stores"], 1):
        i = text(st.get("id")) or f"store {n}"
        if i in seen:
            out.append(f"{i}: listed twice")
        seen.append(i)
        holds = st.get("holds") if isinstance(st.get("holds"), list) else []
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
            if not DATE.match(text(st.get("erasure_tested"))):
                out.append(f"{i}: erasure here has not been tried ('erasure_tested' needs a date, YYYY-MM-DD); declared is not evidenced")
    for i in ids:
        if i not in held:
            out.append(f"{i}: no store holds it; a dataset the capability reads is kept somewhere, if only in a trace or a cache")
    return out, personal


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("check"); c.add_argument("--file", default=".adlc/data-register.json"); c.add_argument("--json", action="store_true")
    r = sub.add_parser("receipt"); r.add_argument("request"); r.add_argument("--file", default=".adlc/data-register.json")
    a = ap.parse_args()
    if not a.cmd:
        ap.error("give a command: check or receipt")
    d = load(a.file)
    found, personal = gaps(d)
    if a.cmd == "check":
        if a.json:
            print(json.dumps({"capability": d.get("capability"), "datasets": len(d["datasets"]), "stores": len(d["stores"]), "gaps": found}, indent=2))
        else:
            for g in found:
                print(f"gap  {g}")
            print(f"{len(d['datasets'])} dataset(s), {len(d['stores'])} store(s), {len(found)} gap(s)")
        return 2 if found else 0
    if found:
        print(f"the register has {len(found)} gap(s); a receipt drawn from it could miss a store. Run 'check' and close them first.", file=sys.stderr)
        return 2
    rows = [s for s in d["stores"] if personal & set(s.get("holds", []))]
    print(f"Erasure receipt   request: {a.request}   capability: {d.get('capability', '')}")
    print("received: ________   legal hold checked: ________ by ________")
    print(f"{'store':24} {'action':44} {'done by':12} date")
    for s in rows:
        print(f"{text(s.get('id')):24} {text(s.get('on_erasure')):44} {'________':12} ________")
    print(f"closed: when every one of the {len(rows)} row(s) is dated. A row left blank is a store that still holds the data.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
