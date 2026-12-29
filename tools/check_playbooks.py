#!/usr/bin/env python3
"""Check the playbooks in playbooks/ for the things that break when one is edited.

Fails (exit 1) on: figure numbers out of sequence, a caption whose number differs from its id,
a figure missing from the figure index, an index count that is wrong, a link from one playbook
to a section of another that does not exist, a link whose text says "lesson 04" or "section 12" but lands
in a different numbered section, an unbalanced <section>/<figure>/<table>, a page without one <main>, a heading
that is announced more than one level below the one before it, a figure marked as one image that has links in it,
a reading time that the words on the page do not support, a missing edition line, and a licence that is named on
the page but not shipped beside it, a duplicate id, and a same-page link with no target.
Standard library only. Usage: python3 tools/check_playbooks.py [playbooks-dir]
"""
import bisect, html, math, re, sys, pathlib, collections
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HOSTS = {'engineering-playbook': 'engineering-playbook', 'architecture-playbook': 'architecture-playbook',
         'dev-playbook': 'dev-playbook', 'qa-playbook': 'qa-playbook', 'measurement-playbook': 'measurement-playbook',
         'operations-playbook': 'operations-playbook', 'modernise-or-overlay-or-replace': 'modernise-or-overlay-or-replace', 'adlc-audit': 'adlc-audit', 'discovery-playbook': 'discovery-playbook', 'playbook-set': 'playbook-set'}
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
    for host, frag in re.findall(r'https://lksmangai\.github\.io/adlc-playbooks-and-skills/([a-z-]+)/#([\w-]+)', s):
        if host in HOSTS and frag not in ids[HOSTS[host]]:
            f.append(f'link to {host}#{frag}: no such section')
    for m in re.finditer(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', s, re.S):
        href, text = m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
        ext = re.match(r'https://lksmangai\.github\.io/adlc-playbooks-and-skills/([a-z-]+)/#([\w-]+)', href)
        if ext and ext.group(1) in HOSTS: tb, frag = HOSTS[ext.group(1)], ext.group(2)
        elif href.startswith('#'): tb, frag = b, href[1:]
        else: continue
        said = re.search(r'(?:§|[Ll]esson|[Ss]ection)\s*(\d{1,2})\b', text)
        if said and frag in sections[tb] and sections[tb][frag] != int(said.group(1)):
            f.append(f'link "{text.strip()[:40]}" says {said.group(1)} but #{frag} is in section {sections[tb][frag]} of {tb}')
    # what a screen reader, a keyboard and a printer meet
    if len(re.findall(r'<main\b', s)) != 1:
        f.append(f'the page has {len(re.findall("<main", s))} <main> landmarks; it needs exactly one')
    plain = re.sub(r'<(script|svg|template)\b.*?</\1>', ' ', s, flags=re.S)
    prev = 0
    for m in re.finditer(r'<h([1-6])\b([^>]*)>(.*?)</h\1>', plain, re.S):
        a = re.search(r'aria-level="(\d)"', m.group(2)); lvl = int(a.group(1)) if a else int(m.group(1))
        if prev and lvl > prev + 1:
            f.append(f'heading "{html.unescape(re.sub("<[^>]+>", "", m.group(3))).strip()[:40]}" is level {lvl} after level {prev}: set aria-level or change the tag')
        prev = lvl
    for m in re.finditer(r'<svg\b[^>]*role="img"[^>]*>.*?</svg>', s, re.S):
        if '<a ' in m.group(0):
            f.append('a figure marked role="img" has links in it; a reader cannot reach them. Use role="group"'); break
    m = re.search(r'About ([^<]{1,12}?) hours? to read in full', s)
    if m:
        body = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s[s.index('<body'):], flags=re.S)
        words = len(html.unescape(re.sub(r'<[^>]+>', ' ', body)).split())
        need = math.ceil(words / 220 / 60 * 2) / 2
        said = html.unescape(m.group(1)).replace('\u00bd', '.5').strip(); said = float('0' + said if said.startswith('.') else said) if re.fullmatch(r'\d*\.?\d+', said) else None
        if said != need:
            f.append(f'says "{html.unescape(m.group(0))}"; {words:,} words at 220 a minute, rounded up to the half hour, is {need:g}')
    if not re.search(r'Edition \d+\.\d+\.\d+', s):
        f.append('no edition line: a reader of this page alone cannot tell which edition it is')
    if 'href="LICENSE.txt"' in s and not (root / b / 'LICENSE.txt').exists():
        f.append('the page links to LICENSE.txt and the folder does not hold it')
    elif 'href="LICENSE.txt"' not in s:
        f.append('the page does not link to its licence')
    can = re.search(r'<link rel="canonical" href="https://lksmangai\.github\.io/adlc-playbooks-and-skills/([a-z-]+)/"', s)
    if not can or can.group(1) != b:
        f.append(f'the folder is "{b}" and the page says its site is "{can.group(1) if can else "nothing"}": a folder carries the name of the path it is published at')
    stamp = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', s)
    site_map = root / b / 'sitemap.xml'
    foot = re.search(r'<time datetime="(\d{4}-\d{2})">', s)
    if stamp and foot and foot.group(1) != stamp.group(1)[:7]:
        f.append(f'the footer says {foot.group(1)} and the page metadata says it last changed on {stamp.group(1)}: the month in the footer moves with the page')
    if site_map.exists():
        last = re.search(r'<lastmod>([^<]*)</lastmod>', site_map.read_text(encoding='utf-8'))
        if not stamp or not last or stamp.group(1) != last.group(1):
            f.append(f'sitemap.xml says the page last changed on {last.group(1) if last else "no date"} and the page says {stamp.group(1) if stamp else "no date"}: change both when the page changes')
    for tag in ('section', 'figure', 'table', 'svg'):
        o, c = len(re.findall(rf'<{tag}[\s>]', s)), len(re.findall(rf'</{tag}>', s))
        if o != c: f.append(f'<{tag}> opened {o} times, closed {c}')
    dup = sorted(k for k, v in ids[b].items() if v > 1)
    if dup: f.append(f'{len(dup)} duplicate id(s): {", ".join(dup[:6])}')
    dead = sorted({h for h in re.findall(r'href="#([\w-]+)"', s) if h not in ids[b]})
    if dead: f.append(f'{len(dead)} same-page link(s) with no target: {", ".join(dead[:6])}')
    fails += len(f); warns += len(w)
    print(f'{"FAIL" if f else "ok  "}  {b:20} {len(figs):3} figures')
    for x in sorted(set(f)): print(f'        FAIL  {x}')
    for x in w: print(f'        warn  {x}')
print(f'{len(docs)} playbooks checked, {fails} failure(s), {warns} warning(s)')
sys.exit(1 if fails else 0)
