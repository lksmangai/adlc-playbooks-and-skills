#!/usr/bin/env python3
"""Check the pages under poems/.

Fails (exit 1) when a page: gives an address for itself that is not its own path, links to a poem that is not here,
refers to a file that is not beside it, still carries an address the collection has left, or lacks the line that
says whose it is. Also fails when the folder has no statement of rights, or the list of poems omits a page.
Reads only. Standard library only. Usage: python3 tools/check_poems.py [poems-dir]
"""
import pathlib, re, sys, urllib.parse

BASE = "https://lksmangai.github.io/adlc-playbooks-and-skills/poems/"
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "poems")
fails = []
pages = sorted(p.parent.name for p in root.glob("*/index.html"))
if not pages:
    fails.append("no poems found")
lic = root / "LICENSE.md"
if not lic.exists() or "All rights reserved" not in lic.read_text(encoding="utf-8") or "MIT licence" not in lic.read_text(encoding="utf-8"):
    fails.append("LICENSE.md must say that all rights are reserved and that the MIT licence does not apply here")
index = (root / "index.html").read_text(encoding="utf-8") if (root / "index.html").exists() else ""
for d in pages:
    s = urllib.parse.unquote((root / d / "index.html").read_text(encoding="utf-8"))
    can = re.search(r'rel="canonical" href="([^"]+)"', s)
    if not can or can.group(1) != BASE + d + "/":
        fails.append(f"{d}: the page says its address is {can.group(1) if can else 'nothing'}; it is published at {BASE}{d}/")
    if re.search(r"netlify", s, re.I):
        fails.append(f"{d}: still carries an address the collection has left")
    if "All rights reserved" not in s:
        fails.append(f"{d}: the page does not say whose it is (the rights line is missing)")
    for other, rest in set(re.findall(re.escape(BASE) + r"([a-z0-9-]+)/([^\"\'\s<>)&]*)", s)):
        if other not in pages:
            fails.append(f"{d}: links to poems/{other}/, which is not here")
        elif rest and not rest.startswith("#") and not (root / other / rest).exists():
            fails.append(f"{d}: links to poems/{other}/{rest}, which is not here")
    for rel in set(re.findall(r'(?:src|href|srcset)="([^"#:]+)"', s)):
        if not (root / d / rel).resolve().exists():
            fails.append(f"{d}: refers to {rel}, which is not beside the page")
    if f'href="{d}/"' not in index:
        fails.append(f"{d}: the list of poems (index.html) does not include it")
for x in fails:
    print("FAIL  " + x)
print(f"{len(pages)} poems checked, {len(fails)} failure(s)")
sys.exit(1 if fails else 0)
