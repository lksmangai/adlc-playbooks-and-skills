#!/usr/bin/env python3
"""Compare the nine published playbook sites with the copies in this repository.

  check_live.py [--timeout 30]

Needs the network, so it is not part of the ordinary checks. For each site it reports whether the page being
served is the page in `playbooks/`, and lists every section a skill or document links to that the live page does
not have - a link that would land at the top of the page. Reads only.
Exit 0 every site serves the repository's page, 2 a site is behind or a linked section is missing,
1 a site could not be fetched.
"""
import argparse, hashlib, pathlib, re, sys, urllib.request
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITES = {"engineering-playbook": "engineering-playbook", "architecture-playbook": "architecture-playbook", "dev-playbook": "dev-playbook",
         "qa-playbook": "qa-playbook", "operations-playbook": "operations-playbook", "measurement-playbook": "measurement-playbook",
         "modernise-or-overlay-or-replace": "modernise-or-overlay-or-replace", "adlc-audit": "adlc-audit", "discovery-playbook": "discovery-playbook", "playbook-set": "playbook-set"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--timeout", type=int, default=30)
    a = ap.parse_args()
    wanted = {h: set() for h in SITES}                    # sections that skills and documents link to
    for p in list((ROOT / "skill-library").rglob("*.md")) + list((ROOT / "docs").glob("*.md")) + [ROOT / "README.md"]:
        if "dist" in p.parts:
            continue
        for host, frag in re.findall(r"https://lksmangai\.github\.io/adlc-playbooks-and-skills/([a-z-]+)/#([\w-]+)", p.read_text(encoding="utf-8")):
            if host in wanted:
                wanted[host].add(frag)
    behind = missing = failed = 0
    for host, folder in SITES.items():
        url = f"https://lksmangai.github.io/adlc-playbooks-and-skills/{host}/"
        local = (ROOT / "playbooks" / folder / "index.html").read_bytes()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "adlc-check-live"}), timeout=a.timeout) as r:
                live = r.read()
        except Exception as e:                            # any network failure is the same answer: could not check
            failed += 1; print(f"{host:22} could not be fetched: {type(e).__name__}: {e}"); continue
        same = hashlib.sha256(live).digest() == hashlib.sha256(local).digest()
        ids = set(re.findall(r'\sid="([^"]+)"', live.decode("utf-8", errors="replace")))
        gone = sorted(wanted[host] - ids)
        behind += not same; missing += len(gone)
        print(f"{host:22} " + ("serves the repository's page" if same else f"DIFFERS from the repository ({len(live)} bytes live, {len(local)} here) - deploy playbooks/{folder}")
              + (f"; linked sections missing live: {', '.join('#' + g for g in gone)}" if gone else ""))
    print(f"\n{len(SITES) - behind - failed} of {len(SITES)} sites serve the repository's page; {missing} linked section(s) missing live; {failed} not fetched")
    return 1 if failed else 2 if behind or missing else 0


if __name__ == "__main__":
    sys.exit(main())
