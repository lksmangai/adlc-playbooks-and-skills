#!/usr/bin/env python3
"""Build the traceability matrix for a requirements document and report every gap.

  trace.py <document.md | document.docx> [--csv out.csv] [--prefixes FR,NFR,...] [--strict]
           [--tasks .adlc/tasks.json] [--cases .adlc/evalset.json]

Reads requirement rows (an identifier alone in the first cell of a table row), user stories (a line starting
USnn, with a "Traces to ..." line) and scenarios (a line starting Snn, with "Exercises USnn" and optionally
"Class X"). Identifiers are read with the prefixes FR and NFR unless --prefixes names others. The first row
that states a requirement defines it; the same identifier in a later table (the matrix, a status list) is ignored.
--tasks also joins each requirement to the task list (the "reqs" list of a task) and --cases to the answer key (the
identifiers in a case's "source"): a requirement neither names is a gap, and so is a name with no requirement behind it.
These show that something claims each requirement. They do not show that the code does it.
Exit 1 when a join is missing; with --strict also when a writing rule is broken; 2 when the document cannot be
read, holds no requirement rows, the --csv file cannot be written or the command could not be understood
(nothing is reported).
Never claim coverage without running this first.
"""
import argparse, csv, json, re, sys, zipfile
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")
from html import unescape


def blocks_docx(path):
    xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf8")
    txt = lambda x: unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", x))).strip()
    out = []
    for m in re.finditer(r"<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>", xml[xml.find("<w:body"):], re.S):
        b = m.group(0)
        if b.startswith("<w:tbl>"):
            for r in re.findall(r"<w:tr[ >].*?</w:tr>", b, re.S):
                out.append(("row", [txt(c) for c in re.findall(r"<w:tc>.*?</w:tc>", r, re.S)]))
        else:
            t = txt(b)
            if t:
                out.append(("p", t))
    return out


def blocks_md(path):
    out = []
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip().strip("*`") for c in s.strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                out.append(("row", cells))
        elif s:
            out.append(("p", re.sub(r"^[#>*\-\s]+", "", s).replace("**", "")))
    return out


def joined(path, key, ids):
    """{requirement: [item ids that name it]} from a JSON file of the form {key: [{"id": ..., ...}]}. ValueError when it is not."""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if not isinstance(d, dict) or not isinstance(d.get(key), list) or not all(isinstance(x, dict) for x in d[key]):
        raise ValueError(f'expected an object with a list of objects under "{key}"')
    out = {}
    for x in d[key]:
        for r in sorted(ids(x)):
            out.setdefault(r, []).append(str(x.get("id")))
    return out


def task_ids(t):
    r = t.get("reqs", [])
    if not isinstance(r, list) or not all(isinstance(v, str) for v in r):
        raise ValueError(f'{t.get("id")}: "reqs" is a list of requirement identifiers')
    return set(r)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("doc"); ap.add_argument("--csv"); ap.add_argument("--strict", action="store_true")
    ap.add_argument("--prefixes", default="FR,NFR")
    ap.add_argument("--tasks"); ap.add_argument("--cases")
    a = ap.parse_args()
    given = [p.strip() for p in a.prefixes.split(",") if p.strip()]
    if not given:
        print("error: --prefixes needs at least one prefix, such as FR,NFR", file=sys.stderr); return 2
    pre = "|".join(sorted((re.escape(p) for p in given), key=len, reverse=True))
    RID = re.compile(rf"(?:{pre})-[A-Z]?\d{{2,4}}")
    try:
        blocks = blocks_docx(a.doc) if a.doc.lower().endswith(".docx") else blocks_md(a.doc)
    except (OSError, UnicodeDecodeError, KeyError, zipfile.BadZipFile) as e:
        print(f"error: {a.doc} cannot be read as a {'Word' if a.doc.lower().endswith('.docx') else 'text'} document: {e}", file=sys.stderr); return 2
    if a.csv:
        try:
            open(a.csv, "a", encoding="utf-8").close()
        except OSError as e:
            print(f"error: cannot write --csv {a.csv}: {e}", file=sys.stderr); return 2

    joins = []
    for path, key, ids, what in ((a.tasks, "tasks", task_ids, "task"), (a.cases, "cases", lambda c: set(RID.findall(str(c.get("source", "")))), "case in the answer key")):
        if path:
            try:
                joins.append((what, joined(path, key, ids)))
            except (OSError, ValueError) as e:
                print(f"error: {path} cannot be read: {e}. Nothing was traced.", file=sys.stderr); return 2

    reqs, stories, scen, cur, hdr = {}, {}, {}, None, []
    for kind, b in blocks:
        if kind == "row":
            if b and RID.fullmatch(b[0]):
                col = next((i for i, h in enumerate(hdr) if i and re.search(r"requirement|statement|shall", h, re.I)), None)
                shall = [c for c in b[1:] if re.search(r"\bshall\b", c, re.I)]
                if col is not None and col < len(b) and b[col]:
                    sentence = b[col]
                else:
                    sentence = max(shall or b[1:], key=len) if len(b) > 1 else ""
                pri = next((c for c in b if c.lower() in ("must", "should", "could", "won't", "wont")), "")
                if b[0] not in reqs or not reqs[b[0]]["text"]:      # the first row that states it defines it: a matrix or a status table lower down repeats the id and must not replace the sentence
                    reqs[b[0]] = {"text": sentence, "pri": pri.lower()}
            else:
                hdr = b
            continue
        m = re.match(r"(US\d{2,3})\b", b)
        n = re.match(r"(S\d{2,3})\b", b)
        if m:
            cur = ("US", m.group(1)); stories[cur[1]] = {"traces": set(), "title": b[:80]}
        elif n:
            cur = ("S", n.group(1)); scen[cur[1]] = {"us": set(), "cls": "", "title": b[:80]}
        if cur and cur[0] == "US" and re.search(r"traces to", b, re.I):
            stories[cur[1]]["traces"] |= set(RID.findall(b))
        if cur and cur[0] == "S":
            if re.search(r"exercises", b, re.I):
                scen[cur[1]]["us"] |= set(re.findall(r"US\d{2,3}", b.split("xercises", 1)[-1]))
            c = re.search(r"\bclass\s+([A-K])\b", b, re.I)
            if c:
                scen[cur[1]]["cls"] = c.group(1).upper()

    if not reqs:
        print(f"error: no requirement rows found in {a.doc}. A requirement is a table row whose first cell is an identifier alone, such as FR-001 "
              f"(prefixes read: {', '.join(given)}; give others with --prefixes). Nothing was traced.", file=sys.stderr); return 2
    gaps, lint = [], []
    by_req = {r: sorted(u for u, s in stories.items() if r in s["traces"]) for r in reqs}
    by_us = {u: sorted(s for s, d in scen.items() if u in d["us"]) for u in stories}
    for r in reqs:
        if not by_req[r]:
            gaps.append(f"{r}: no user story reaches it")
        elif not any(by_us[u] for u in by_req[r]):
            gaps.append(f"{r}: its stories have no scenario")
        t = reqs[r]["text"]
        if "shall not" in t.lower() and not any(scen[s]["cls"] == "G" for u in by_req[r] for s in by_us[u]):
            gaps.append(f"{r}: a prohibition with no must-not-happen (class G) scenario")
        k = len(re.findall(r"\bshall\b", t, re.I))
        if k != 1:
            lint.append(f"{r}: {k} 'shall' in the sentence; one per row")
        if re.search(r"(?<![A-Za-z\-])\d", RID.sub("", t)):
            lint.append(f"{r}: a literal number in the sentence; name the quantity and register it")
    for u, s in stories.items():
        for r in sorted(s["traces"] - set(reqs)):
            gaps.append(f"{u}: traces to {r}, which is not in a requirement table")
        if not s["traces"]:
            gaps.append(f"{u}: no 'Traces to'")
        if not by_us[u]:
            gaps.append(f"{u}: no scenario exercises it")
    for s, d in scen.items():
        for u in sorted(d["us"] - set(stories)):
            gaps.append(f"{s}: exercises {u}, which does not exist")
        if not d["us"]:
            gaps.append(f"{s}: no 'Exercises USnn'")
    for what, by in joins:
        gaps += [f"{r}: no {what} names it" for r in reqs if r not in by]
        gaps += [f"{x}: names {r}, which is not in a requirement table" for r in sorted(set(by) - set(reqs)) for x in by[r]]
    frs = [r for r in reqs if r.startswith("FR")]
    must = [r for r in frs if reqs[r]["pri"] == "must"]
    if frs and len(must) * 3 >= len(frs) * 2:
        lint.append(f"{len(must)} of {len(frs)} functional requirements are Must; fewer than two thirds should be")

    print("| Requirement | Stories | Scenarios |\n|---|---|---|")
    for r in reqs:
        ss = sorted({s for u in by_req[r] for s in by_us[u]})
        print(f"| {r} | {', '.join(by_req[r]) or '-'} | {', '.join(ss) or '-'} |")
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            wr = csv.writer(f); wr.writerow(["requirement", "stories", "scenarios"])
            for r in reqs:
                wr.writerow([r, " ".join(by_req[r]), " ".join(sorted({s for u in by_req[r] for s in by_us[u]}))])
    print(f"\n{len(reqs)} requirements, {len(stories)} stories, {len(scen)} scenarios")
    for g in gaps: print("GAP ", g)
    for l in lint: print("RULE", l)
    print(f"{len(gaps)} gap(s), {len(lint)} writing-rule finding(s)")
    return 1 if gaps or (a.strict and lint) else 0


if __name__ == "__main__":
    sys.exit(main())
