#!/usr/bin/env python3
"""Write each playbook folder's sitemap.xml from the page itself, so the date is kept in one place.

  python3 tools/sitemaps.py [playbooks-folder] [--check]

The date is the page's own `dateModified` (the JSON-LD block in its head) and the address is its canonical link.
Change `dateModified` when you change a page, then run this. --check writes nothing and exits 1 when a sitemap
would change. Standard library only.
"""
import pathlib, re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

args = [a for a in sys.argv[1:] if not a.startswith("--")]
root = pathlib.Path(args[0]) if args else pathlib.Path(__file__).resolve().parent.parent / "playbooks"
check, stale = "--check" in sys.argv, 0
for page in sorted(root.glob("*/index.html")):
    s = page.read_text(encoding="utf-8")
    date = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', s)
    site = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not date or not site:
        print(f"skipped {page.parent.name}: no dateModified or no canonical link in the page"); stale += 1; continue
    want = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f'  <url><loc>{site.group(1)}</loc><lastmod>{date.group(1)}</lastmod></url>\n</urlset>\n')
    out = page.parent / "sitemap.xml"
    if not out.exists() or out.read_text(encoding="utf-8") != want:
        stale += 1
        if check:
            print(f"{page.parent.name}/sitemap.xml is out of date")
        else:
            out.write_text(want, encoding="utf-8"); print(f"wrote {page.parent.name}/sitemap.xml ({date.group(1)})")
print(f"{stale} sitemap(s) {'out of date' if check else 'written'}")
sys.exit(1 if check and stale else 0)
