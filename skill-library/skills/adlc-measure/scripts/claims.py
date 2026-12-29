#!/usr/bin/env python3
"""Check the claims register: every statement made outside about a capability, and what stands behind it.

  claims.py check [--file .adlc/claims.json] [--today YYYY-MM-DD] [--json]
  claims.py quote <id> [--file .adlc/claims.json] [--today YYYY-MM-DD]
        print one claim as the register words it, to paste instead of retyping; refused when that claim has a gap

Reads {"version": 1, "claims": [{"id", "subject", "claim", "basis", "evidence", "measure", "appears", "owner", "review_by"}]}.
basis: certified | attested | aligned | measured | planned.

A claim fails when it has no evidence pointer, no named owner or no review date; when it is measured and gives no
population, sample or period; when its evidence is written as a file that is not there; when it is past its review date;
when its words claim more than its basis allows (a present-tense word on a planned line, "certified" on an attested or
aligned one, "compliant" on an aligned one, an absolute such as "zero" or "guaranteed" on anything not certified); or
when two claims on one subject give different bases, or different figures in the same unit (two percentages, two amounts
in one currency, or "4 days" against "3 days"; a figure only one of them gives is not a conflict).

Exit 0 the register holds (or the claim was printed), 2 it has gaps (each is printed; a claim with a gap is not
quoted), 3 there is no register or no claim with that id, 4 it cannot be read, 1 the command could not be understood. Reads only. Standard library only.
"""
import argparse, datetime, json, os, pathlib, re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

BASES = ("certified", "attested", "aligned", "measured", "planned")
ABSOLUTE = re.compile(r"\b(zero|eliminat\w+|never|guarantee\w*|100\s?%|always|fully|impossible)\b", re.I)
TOO_MUCH = {"aligned": re.compile(r"\b(certified|compliant|compliance|meets|attested)\b", re.I),
            "attested": re.compile(r"\bcertified\b", re.I)}
PRESENT = re.compile(r"\b((we|it|they) (are|is)|is|are|has been|have been) (now )?(certified|compliant|attested|audited)\b|\bachieved\b", re.I)
PLANNED_OK = re.compile(r"\b(target\w*|planned|expected|intend\w*|by (q[1-4]|20\d\d|january|february|march|april|may|june|july|august|september|october|november|december))\b", re.I)
NOT_A_PERSON = {"tbd", "tbc", "todo", "none", "unknown", "owner", "team", "the", "marketing", "sales", "legal", "security", "compliance", "product",
                "engineering", "platform", "everyone", "nobody", "someone", "department", "group", "of", "and", "n", "a"}
FIGURE = re.compile(r"(?<![\w.,])([$£€¥₹])?\s?(\d+(?:[.,]\d+)*)\s?(%|per\s?cent\b|[^\W\d_]+)?")
NOT_A_UNIT = {"to", "and", "or", "of", "in", "on", "for", "by", "at", "the", "a", "an", "is", "are", "from", "with", "per", "than", "over", "under", "since", "until", "as"}


def number_of(n):
    """1200, 1,200 and 1,200.5 are one number: a comma with three digits after it separates thousands. 1,5 is one and a half."""
    if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", n):
        return n.replace(",", "")
    return n.replace(",", ".")


def figures(words):
    """The figures in a sentence, by unit: {'%': {'99.9'}, 'day': {'11', '4'}, '£': {'38'}}. A year is a date, not a figure."""
    out = {}
    for money, n, unit in FIGURE.findall(words):
        unit = (unit or "").lower()
        if re.fullmatch(r"(19|20)\d\d", n) and unit != "%" and not money:
            continue
        if money:
            unit = money
        elif unit == "%" or re.fullmatch(r"per\s?cent", unit):
            unit = "%"
        elif unit in NOT_A_UNIT or not unit:
            unit = ""
        elif len(unit) > 4 and unit.endswith("ies"):
            unit = unit[:-3] + "y"
        elif len(unit) > 3 and unit.endswith("s") and not unit.endswith("ss"):
            unit = unit[:-1]
        out.setdefault(unit, set()).add(number_of(n))
    return out


def to_root():
    d = pathlib.Path.cwd()
    for p in (d, *d.parents):
        if (p / ".adlc").is_dir():
            os.chdir(p); return
    for p in (d, *d.parents):
        if (p / ".git").exists():
            os.chdir(p); return


def text(x):
    return x.strip() if isinstance(x, str) else ""


def a_person(v):
    words = re.findall(r"[^\W\d_]+", str(v).lower())
    return bool(words) and not all(w in NOT_A_PERSON for w in words)


def a_date(v):
    try:
        return datetime.date.fromisoformat(v)
    except (ValueError, TypeError):
        return None


def looks_like_a_file(v):
    return bool(re.search(r"[/\\]|\.(md|json|pdf|csv|html|txt|ya?ml)$", v)) and not re.match(r"https?://", v) and " " not in v


def check(d, today):
    out, by_subject = [], {}
    for n, c in enumerate(d["claims"], 1):
        if not isinstance(c, dict):
            out.append(f"claim {n}: not an object"); continue
        i = text(c.get("id")) or f"claim {n}"
        words, basis = text(c.get("claim")), text(c.get("basis"))
        if not text(c.get("id")): out.append(f"{i}: no id")
        if not words: out.append(f"{i}: the published sentence ('claim') is empty")
        if not text(c.get("subject")): out.append(f"{i}: no subject, so it cannot be compared with other claims")
        if basis not in BASES:
            out.append(f"{i}: 'basis' must be one of {', '.join(BASES)}"); basis = ""
        ev = text(c.get("evidence"))
        if not ev:
            out.append(f"{i}: no evidence pointer; a claim nobody can trace is withdrawn")
        elif looks_like_a_file(ev) and not os.path.exists(ev):
            out.append(f"{i}: the evidence is written as a file that is not there: {ev}")
        if not a_person(text(c.get("owner"))): out.append(f"{i}: no named owner (a team is not a person)")
        due = a_date(c.get("review_by"))
        if not due:
            out.append(f"{i}: 'review_by' needs a date, YYYY-MM-DD")
        elif due < today:
            out.append(f"{i}: past its review date ({due}); it is not repeated until it is checked")
        if basis == "measured":
            m = c.get("measure") if isinstance(c.get("measure"), dict) else {}
            for f in ("population", "period"):
                if not text(m.get(f)): out.append(f"{i}: a measured claim with no {f}")
            if not (isinstance(m.get("sample"), int) and not isinstance(m.get("sample"), bool) and m["sample"] > 0):
                out.append(f"{i}: a measured claim with no sample size")
        if basis == "planned" and words:
            if not PLANNED_OK.search(words):
                out.append(f"{i}: a planned claim that does not say it is a target, or by when")
            hit = PRESENT.search(words)
            if hit: out.append(f"{i}: says '{hit.group(0)}', which a basis of planned does not allow")
        elif basis in TOO_MUCH and words:
            hit = TOO_MUCH[basis].search(words)
            if hit: out.append(f"{i}: says '{hit.group(0)}', which a basis of {basis} does not allow")
        if basis and basis != "certified" and words:
            hit = ABSOLUTE.search(words)
            if hit: out.append(f"{i}: '{hit.group(0)}' is an absolute; publish the measured rate and how it is measured")
        if not (isinstance(c.get("appears"), list) and c["appears"] and all(text(x) for x in c["appears"])):
            out.append(f"{i}: 'appears' lists nowhere, so a correction cannot reach every place it is used")
        s = re.sub(r"\s+", " ", text(c.get("subject")).lower())
        if s: by_subject.setdefault(s, []).append((i, basis, figures(words)))
    for s, rows in by_subject.items():
        if len(rows) > 1:
            if len({r[1] for r in rows if r[1]}) > 1:
                out.append(f"conflict on '{s}': {', '.join(f'{r[0]} is {r[1]}' for r in rows if r[1])}; one subject has one basis")
            for unit in sorted({u for r in rows for u in r[2] if u}):
                have = [(r[0], r[2][unit]) for r in rows if unit in r[2]]
                if len(have) > 1 and any(a[1] != b[1] for a in have for b in have):
                    show = (lambda x: x + "%") if unit == "%" else (lambda x: unit + x) if unit in "$£€¥₹" else (lambda x: f"{x} {unit}")
                    out.append(f"conflict on '{s}': " + "; ".join(f"{k} says {', '.join(show(x) for x in sorted(v))}" for k, v in have) + ". One figure, one home")
    return out


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    here = os.getcwd(); to_root()
    ap = Parser(description="Check the claims register."); sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("check"); c.add_argument("--file", default=".adlc/claims.json"); c.add_argument("--today"); c.add_argument("--json", action="store_true")
    q = sub.add_parser("quote"); q.add_argument("id"); q.add_argument("--file", default=".adlc/claims.json"); q.add_argument("--today")
    a = ap.parse_args()
    if a.cmd not in ("check", "quote"):
        ap.error("say what to do: check, or quote <id>")
    if a.file != ".adlc/claims.json" and not os.path.isabs(a.file):
        a.file = os.path.join(here, a.file)
    today = a_date(a.today) if a.today else datetime.date.today()
    if today is None:
        ap.error("--today needs a date, YYYY-MM-DD")
    if not os.path.exists(a.file):
        print(f"no claims register at {a.file}: nothing said outside has been recorded", file=sys.stderr); return 3
    try:
        with open(a.file, encoding="utf-8") as fh:
            d = json.load(fh)
        assert isinstance(d, dict) and d.get("version") == 1 and isinstance(d.get("claims"), list)
    except (OSError, ValueError, AssertionError):
        print(f'{a.file} cannot be read as a claims register ({{"version": 1, "claims": [...]}})', file=sys.stderr); return 4
    gaps = check(d, today)
    if a.cmd == "quote":
        one = [c for c in d["claims"] if isinstance(c, dict) and text(c.get("id")) == a.id]
        if not one:
            print(f"no claim with the id '{a.id}' in {a.file}", file=sys.stderr); return 3
        mine = [g for g in gaps if g.startswith(a.id + ":") or (g.startswith("conflict on") and (f"{a.id} says" in g or f"{a.id} is" in g))]
        if mine:
            for g in mine: print("GAP  " + g)
            print(f"not quoted: '{a.id}' has {len(mine)} gap(s). Settle them, then quote it"); return 2
        c = one[0]
        print(c["claim"]); print(f"  basis: {c['basis']}; evidence: {c['evidence']}; owner: {c['owner']}; review by {c['review_by']}")
        return 0
    if a.json:
        print(json.dumps({"claims": len(d["claims"]), "gaps": gaps}, indent=2))
    else:
        for g in gaps: print("GAP  " + g)
        print(f"{len(d['claims'])} claim(s), {len(gaps)} gap(s)")
    return 2 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())
