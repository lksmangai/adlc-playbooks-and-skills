#!/usr/bin/env python3
"""Check the playbooks in playbooks/ for the things that break when one is edited.

Fails (exit 1) on: figure numbers out of sequence, a caption whose number differs from its id,
a figure missing from the figure index, an index count that is wrong, a link from one playbook
to a section of another that does not exist, a link whose text says "lesson 04" or "section 12" but lands
in a different numbered section, an unbalanced <section>/<figure>/<table>.
Warns (exit 0) on: duplicate ids and same-page links with no target.
Standard library only. Usage: python3 tools/check_playbooks.py [playbooks-dir]
"""
import bisect, html, re, sys, pathlib, collections

HOSTS = {'engineering-playbook': 'engineeringplaybook', 'architecture-playbook': 'archplaybook',
         'dev-playbook': 'devplaybook', 'qa-playbook': 'qaplybook', 'measurement-playbook': 'measurementbook',
         'operations-playbook': 'opsplaybook', 'modernise-or-overlay': 'modernize', 'adlc-audit': 'adlcchecklist', 'discovery-playbook': 'discoveryplaybook', 'playbook-set': 'playbookset'}
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / 'playbooks')
docs = {}
for name in HOSTS.values():
    p = root / name / 'index.html'
    if not p.exists():
        print(f'FAIL  {name}: index.html not found'); sys.exit(1)
    docs[name] = p.read_text(encoding='utf-8')
ids = {b: collections.Counter(re.findall(r'\sid="([^"]+)"', s)) for b, s in docs.items()}


def section_of(s):
    """id -> the number of the numbered section that contains it (None where the section has no number)."""
    starts = [m.start() for m in re.finditer(r'<section[^>]*>', s)]
    nums = []
    for k, p in enumerate(starts):
        nxt = starts[k + 1] if k + 1 < len(starts) else len(s)
        m = re.search(r'class="(?:secnum|sec-num)"[^>]*>([^<]+)<', s[p:min(nxt, p + 1500)])
        d = re.search(r'(\d{1,2})\s*$', html.unescape(m.group(1)).strip()) if m else None
        nums.append(int(d.group(1)) if d else None)
    out = {}
    for m in re.finditer(r'\sid="([^"]+)"', s):
        k = bisect.bisect_right(starts, m.start()) - 1
        out.setdefault(m.group(1), nums[k] if k >= 0 else None)
    return out


sections = {b: section_of(s) for b, s in docs.items()}
fails = warns = 0
for b, s in docs.items():
    f, w = [], []
    figs = [int(x) for x in re.findall(r'id="fig-(\d+)"', s)]
    if figs != list(range(1, len(figs) + 1)):
        f.append(f'figure ids are not 1..{len(figs)} in order')
    for n in figs:
        pos = s.index(f'id="fig-{n}"')
        m = re.compile(r'Fig(?:</span>)? ?(\d+)(?:</span>)? - ').search(s, pos - 50)
        if not m or int(m.group(1)) != n:
            f.append(f'caption after fig-{n} is numbered {m.group(1) if m else "nothing"}')
    m = re.search(r'Figures in this playbook \((\d+)\)</summary>.*?<ol class="figidx">(.*?)</ol>', s, re.S)
    if m:
        listed = [int(x) for x in re.findall(r'href="#fig-(\d+)"', m.group(2))]
        if int(m.group(1)) != len(figs): f.append(f'index says {m.group(1)} figures, page has {len(figs)}')
        if listed != figs: f.append(f'index omits or misorders: {sorted(set(figs) ^ set(listed))}')
    elif figs:
        f.append('figures present but no figure index')
    # the side menu lists sections in the order they come on the page
    menus = [(m.start(), m.end()) for m in re.finditer(r'<(nav|aside)\b[^>]*>.*?</\1>', s, re.S)]
    if menus:
        a0, z0 = max(menus, key=lambda r: s.count('href="#', r[0], r[1]))
        page, high = s[:a0] + ' ' * (z0 - a0) + s[z0:], -1
        for m in re.finditer(r'<a[^>]*href="#([^"]+)"[^>]*>(.*?)</a>', s[a0:z0], re.S):
            t = re.search(r'\sid="%s"' % re.escape(m.group(1)), page)
            label = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
            if not t:
                f.append(f'menu entry "{label}" points at #{m.group(1)}, which is not on the page')
            elif t.start() < high:
                f.append(f'menu entry "{label}" is listed after a section that comes later on the page')
            high = max(high, t.start() if t else high)
    for host, frag in re.findall(r'https://agentic-ai-([a-z-]+)\.netlify\.app/#([\w-]+)', s):
        if host in HOSTS and frag not in ids[HOSTS[host]]:
            f.append(f'link to {host}#{frag}: no such section')
    for m in re.finditer(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', s, re.S):
        href, text = m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
        ext = re.match(r'https://agentic-ai-([a-z-]+)\.netlify\.app/#([\w-]+)', href)
        if ext and ext.group(1) in HOSTS: tb, frag = HOSTS[ext.group(1)], ext.group(2)
        elif href.startswith('#'): tb, frag = b, href[1:]
        else: continue
        said = re.search(r'(?:§|[Ll]esson|[Ss]ection)\s*(\d{1,2})\b', text)
        if said and frag in sections[tb] and sections[tb][frag] != int(said.group(1)):
            f.append(f'link "{text.strip()[:40]}" says {said.group(1)} but #{frag} is in section {sections[tb][frag]} of {tb}')
    for tag in ('section', 'figure', 'table', 'svg'):
        o, c = len(re.findall(rf'<{tag}[\s>]', s)), len(re.findall(rf'</{tag}>', s))
        if o != c: f.append(f'<{tag}> opened {o} times, closed {c}')
    dup = sorted(k for k, v in ids[b].items() if v > 1)
    if dup: w.append(f'{len(dup)} duplicate id(s): {", ".join(dup[:6])}')
    dead = sorted({h for h in re.findall(r'href="#([\w-]+)"', s) if h not in ids[b]})
    if dead: w.append(f'{len(dead)} same-page link(s) with no target: {", ".join(dead[:6])}')
    fails += len(f); warns += len(w)
    print(f'{"FAIL" if f else "ok  "}  {b:20} {len(figs):3} figures')
    for x in sorted(set(f)): print(f'        FAIL  {x}')
    for x in w: print(f'        warn  {x}')
print(f'{len(docs)} playbooks checked, {fails} failure(s), {warns} warning(s)')
sys.exit(1 if fails else 0)
