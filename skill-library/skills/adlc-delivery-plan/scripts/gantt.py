#!/usr/bin/env python3
"""Draw a delivery plan as an SVG Gantt chart from a plan file, and check it.

  gantt.py plan.json -o plan.svg        exit 0 clean, 2 when a check fails (the chart is still written),
                                        1 the command could not be understood
                                      or the file cannot be read (nothing is written)

plan.json:
{"title": "Delivery plan", "range": ["2027-01-01", "2027-06-30"],
 "categories": {"discovery": "#6E6E78", "build": "#3C8C4A"},          (optional; defaults below)
 "phases": [{"n": "1.0", "name": "Discovery", "tasks": [
     {"name": "Process Walkthroughs", "start": "2027-01-04", "end": "2027-01-22", "type": "discovery"}]}],
 "milestones": [{"id": "M1", "name": "Design signed", "date": "2027-01-29"}]}
Dates are ISO and inclusive. Colours are one per kind of work; keep them the same across documents.
"""
import argparse, datetime as dt, json, sys, re
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")
from html import escape

DEFAULT = {"discovery": "#6E6E78", "data": "#2E7D8F", "build": "#3C8C4A", "test": "#7A4FBF", "parallel": "#C8873A", "deploy": "#2F4470"}
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
MAX_ROWS = 34


def d(s):
    return dt.date.fromisoformat(s)


def span(a, b):
    return f"{a.day}-{b.day} {MON[b.month - 1]}" if a.month == b.month else f"{a.day} {MON[a.month - 1]} - {b.day} {MON[b.month - 1]}"


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("-o", "--out", default="plan.svg")
    a = ap.parse_args()
    p = json.load(open(a.plan, encoding="utf-8"))
    cats = {**DEFAULT, **p.get("categories", {})}
    r0, r1 = d(p["range"][0]), d(p["range"][1])
    if r1 < r0:
        print(f"error: the plan's range ends ({p['range'][1]}) before it starts ({p['range'][0]})", file=sys.stderr); return 2
    total = (r1 - r0).days + 1
    problems, rows = [], []
    for name, colour in list(cats.items()):        # a colour goes into the picture as written, so it must be a colour
        if not re.fullmatch(r"#[0-9A-Fa-f]{3}(?:[0-9A-Fa-f]{3})?|[A-Za-z]{3,20}", str(colour)):
            problems.append(f"category {name}: {str(colour)[:30]!r} is not a colour (use #RRGGBB); drawn in grey")
            cats[name] = "#6E6E78"
    for ph in p["phases"]:
        rows.append(("phase", f"{ph['n']}  {ph['name']}", None))
        for t in ph["tasks"]:
            s, e = d(t["start"]), d(t["end"])
            if e < s: problems.append(f"{t['name']}: ends before it starts")
            if s < r0 or e > r1: problems.append(f"{t['name']}: outside the chart range")
            if t.get("type") not in cats: problems.append(f"{t['name']}: unknown work type {t.get('type')!r}")
            rows.append(("task", t["name"], (s, e, cats.get(t.get("type"), "#888888"))))
    ntask = sum(1 for r in rows if r[0] == "task")
    if len(rows) > MAX_ROWS: problems.append(f"{len(rows)} rows ({ntask} tasks plus {len(rows) - ntask} phase headings; the limit is {MAX_ROWS} rows): split into two figures rather than shrinking the type")
    for m in p.get("milestones", []):
        if not (r0 <= d(m["date"]) <= r1): problems.append(f"{m['id']}: outside the chart range")
    ids = [m["id"] for m in p.get("milestones", [])]
    if len(set(ids)) != len(ids): problems.append("duplicate milestone id")

    LW = min(300, max(len(r[1]) for r in rows) * 6.6 + 24); DW = 118; W = 1000; TW = W - LW - DW
    RH = 26; top = 64; H = top + len(rows) * RH + 70
    x = lambda day: LW + ((day - r0).days / total) * TW
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(p.get("title", "Delivery plan"))}: {ntask} tasks in {len(p["phases"])} phases, {len(ids)} milestones" font-family="Inter,Arial,sans-serif" font-size="11">',
         f'<rect width="{W}" height="{H}" fill="#fff"/><text x="0" y="22" font-size="17" font-weight="700" fill="#111">{escape(p.get("title", "Delivery plan"))}</text>',
         f'<rect x="{LW}" y="36" width="{TW}" height="22" fill="#E7EEF7"/>']
    m = dt.date(r0.year, r0.month, 1)
    while m <= r1:
        xm = max(x(m), LW)
        o.append(f'<line x1="{xm:.1f}" y1="36" x2="{xm:.1f}" y2="{top + len(rows) * RH}" stroke="#CCD3DE"/><text x="{xm + 5:.1f}" y="51" fill="#3B4A63" font-weight="600">{MON[m.month - 1]} {str(m.year)[2:]}</text>')
        m = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    alt = 0
    for i, (kind, label, bar) in enumerate(rows):
        y = top + i * RH
        if kind == "phase":
            o.append(f'<rect x="0" y="{y}" width="{W}" height="{RH}" fill="#E4E8F1"/><text x="8" y="{y + 17}" font-weight="700" fill="#1F3F7A">{escape(label)}</text>'); alt = 0
        else:
            if alt % 2 == 0: o.append(f'<rect x="0" y="{y}" width="{W}" height="{RH}" fill="#F5F7FB"/>')
            alt += 1
            s, e, col = bar
            x0, x1 = x(max(s, r0)), x(min(e, r1) + dt.timedelta(days=1))
            o.append(f'<text x="20" y="{y + 17}" fill="#111">{escape(label)}</text><rect x="{x0:.1f}" y="{y + 7}" width="{max(x1 - x0, 2):.1f}" height="{RH - 14}" rx="3" fill="{col}"/>'
                     f'<text x="{W - 6}" y="{y + 17}" text-anchor="end" fill="#444">{span(s, e)}</text>')
    yb = top + len(rows) * RH
    leg = []
    for mi in p.get("milestones", []):
        xm = x(d(mi["date"]))
        o.append(f'<line x1="{xm:.1f}" y1="58" x2="{xm:.1f}" y2="{yb + 8}" stroke="#B03A2E" stroke-dasharray="2 3"/><path d="M{xm:.1f} {yb + 6}l6 7-6 7-6-7z" fill="#B03A2E"/><text x="{xm:.1f}" y="{yb + 34}" text-anchor="middle" fill="#B03A2E" font-weight="700">{escape(mi["id"])}</text>')
        md = d(mi["date"]); leg.append(f'{mi["id"]}  {mi["name"]} - {md.day} {MON[md.month - 1]}')
    o.append(f'<text x="0" y="{yb + 54}" fill="#444">{escape("  ·  ".join(leg))}</text></svg>')
    open(a.out, "w", encoding="utf-8").write("".join(o))
    used = sorted({t.get("type") for ph in p["phases"] for t in ph["tasks"]})
    print(json.dumps({"rows": len(rows), "tasks": ntask, "milestones": len(ids), "work_types_used": used, "problems": problems}, indent=2))
    return 2 if problems else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e:
        print(f"error - nothing written: the plan file is missing, not JSON or not in the documented shape ({type(e).__name__}: {e})", file=sys.stderr)
        sys.exit(2)
