#!/usr/bin/env python3
"""Write every playbook section as a small Markdown file, with an llms.txt that lists them.

  python3 tools/sections.py <output-folder> [--playbooks <folder>]

A playbook is one page, and the longest holds over a hundred thousand words. A coding agent that follows a link to one
section should not have to read the rest. This writes <output>/<playbook>/md/<section>.md for every heading that has an
id, and <output>/llms.txt. The pages workflow runs it into the published site. Nothing here is edited by hand and
nothing is committed: the HTML stays the only source.
Drawings are left out and their captions kept. Exit 0 written, 1 a page or the output folder cannot be used.
"""
import argparse, html, pathlib, re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")
from html.parser import HTMLParser

SITE = "https://lksmangai.github.io/adlc-playbooks-and-skills"
DROP = {"script", "style", "svg", "nav", "aside", "button", "template", "form", "select"}
BLOCK = {"p", "div", "section", "figure", "figcaption", "ul", "ol", "table", "pre", "blockquote", "details", "summary", "header", "footer", "main", "h1", "h2", "h3", "h4", "h5", "h6"}


class Page(HTMLParser):
    """Sections in page order: a new one starts at each h2, h3 or h4 that has an id, or whose section element has one."""

    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base, self.sections, self.out = base, [], None
        self.drop, self.lists, self.row, self.cell, self.pre, self.href, self.pending, self.title = 0, [], None, None, 0, [], None, None
        self.inside = {}                           # an id further down a section -> that section

    def w(self, s):
        if self.title is not None:
            self.title.append(s)
        elif self.cell is not None:
            self.cell.append(s)
        elif self.out is not None:
            self.out.append(s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.drop or tag in DROP:
            self.drop += tag in DROP; return
        if tag == "section":
            self.pending = a.get("id")
        if a.get("id") and self.sections:
            self.inside[a["id"]] = self.sections[-1][0]
        if tag in ("h2", "h3", "h4"):
            sid = a.get("id") or (self.pending if tag == "h2" else None)
            if sid:
                self.out = []; self.sections.append([sid, None, self.out]); self.title = []; self.pending = None; return
        if tag in ("h2", "h3", "h4", "h5", "h6"):
            self.w("\n\n### ")
        elif tag == "li":
            self.w("\n" + "  " * max(0, len(self.lists) - 1) + ("1. " if self.lists and self.lists[-1] == "ol" else "- "))
        elif tag in ("ul", "ol"):
            self.lists.append(tag); self.w("\n")
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.cell = []
        elif tag == "pre":
            self.pre += 1; self.w("\n\n```\n")
        elif tag == "br":
            self.w(" " if self.cell is not None or self.title is not None else "\n")
        elif tag == "code" and not self.pre:
            self.w("`")
        elif tag in ("strong", "b"):
            self.w("**")
        elif tag == "a":
            h = a.get("href", ""); h = self.base + h if h.startswith("#") else h
            self.href.append(h if h.startswith("http") else ""); self.w("[" if self.href[-1] else "")
        elif tag == "caption":
            self.cell = None
        elif tag in BLOCK:
            self.w(" " if self.cell is not None or self.title is not None else "\n\n")

    def handle_endtag(self, tag):
        if self.drop:
            self.drop -= tag in DROP; return
        if tag in ("h2", "h3", "h4") and self.title is not None:
            self.sections[-1][1] = " ".join("".join(self.title).replace("**", "").split()); self.title = None
        elif tag in ("ul", "ol") and self.lists:
            self.lists.pop(); self.w("\n")
        elif tag in ("td", "th") and self.cell is not None:
            c = " ".join("".join(self.cell).split()).replace("|", "\\|"); self.cell = None
            if self.row is not None:
                self.row.append(c)
        elif tag == "tr" and self.row is not None:
            r, self.row = self.row, None
            if r and self.out is not None:
                self.out.append("\n| " + " | ".join(r) + " |")
        elif tag == "thead" and self.out:
            self.out.append("\n|" + " --- |" * (self.out[-1].replace("\\|", "").count("|") - 1))
        elif tag == "pre":
            self.pre = max(0, self.pre - 1); self.w("\n```\n\n")
        elif tag == "code" and not self.pre:
            self.w("`")
        elif tag in ("strong", "b"):
            self.w("**")
        elif tag == "a" and self.href:
            h = self.href.pop(); self.w(f"]({h})" if h else "")
        elif tag in BLOCK:
            self.w(" " if self.cell is not None or self.title is not None else "\n\n")

    def handle_data(self, d):
        if not self.drop:
            self.w(d if self.pre else re.sub(r"\s+", " ", d))


def tidy(parts):
    chunks = re.split(r"(\n```\n.*?\n```\n)", "".join(parts), flags=re.S)
    for i in range(0, len(chunks), 2):
        c = re.sub(r"\*\*(\s*)\*\*|\[\s*\]\([^)]*\)", " ", chunks[i])
        chunks[i] = re.sub(r"\n{3,}", "\n\n", "\n".join(re.sub(r"(?<=\S) {2,}", " ", l).rstrip() if l.lstrip().startswith(("- ", "1. ")) else l.strip() for l in c.split("\n")))
    return re.sub(r"\n{3,}", "\n\n", "".join(chunks)).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out"); ap.add_argument("--playbooks", default=str(pathlib.Path(__file__).resolve().parent.parent / "playbooks"))
    a = ap.parse_args()
    out, lines, count = pathlib.Path(a.out), [], 0
    pages = sorted(p for p in pathlib.Path(a.playbooks).glob("*/index.html"))
    if not pages:
        print(f"error: no playbook pages under {a.playbooks}", file=sys.stderr); return 1
    root = pathlib.Path(__file__).resolve().parent.parent
    cited = {m for f in (root / "skill-library" / "skills").rglob("*.md") for m in re.findall(re.escape(SITE) + r"/([a-z-]+)/#([\w-]+)", f.read_text(encoding="utf-8"))}
    for page in pages:
        name = page.parent.name
        text = page.read_text(encoding="utf-8")
        title = html.unescape(re.sub(r"\s+", " ", (re.search(r"<title>(.*?)</title>", text, re.S) or [None, name])[1])).strip()
        p = Page(f"{SITE}/{name}/"); p.feed(text); p.close()
        folder = out / name / "md"
        try:
            folder.mkdir(parents=True, exist_ok=True)
            lines.append(f"\n## {title}\n")
            for sid, head, parts in p.sections:
                body = tidy(parts)
                if not body or not head:
                    continue
                (folder / f"{sid}.md").write_text(f"# {head}\n\nFrom {title}: {SITE}/{name}/#{sid}\n\n{body}\n", encoding="utf-8")
                lines.append(f"- [{head}]({SITE}/{name}/md/{sid}.md)"); count += 1
            for sid in sorted(s for n, s in cited if n == name and not (folder / f"{s}.md").exists()):
                whole = folder / f"{p.inside.get(sid, '')}.md"     # a link to a spot inside a section gets that section
                if whole.is_file():
                    (folder / f"{sid}.md").write_text(whole.read_text(encoding="utf-8"), encoding="utf-8")
                else:
                    print(f"error: the skills link to {name}/#{sid}, and it is in no section", file=sys.stderr); return 1
        except OSError as e:
            print(f"error: cannot write under {out}: {e}", file=sys.stderr); return 1
    (out / "llms.txt").write_text("# ADLC playbooks\n\n> A working standard for building, proving and operating AI agents. Each line is one section as Markdown. "
                                  "To read the section a link names, change `<playbook>/#<section>` to `<playbook>/md/<section>.md`.\n" + "\n".join(lines) + "\n", encoding="utf-8")
    print(f"{count} sections from {len(pages)} pages, and llms.txt, written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
