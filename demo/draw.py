#!/usr/bin/env python3
"""Draw what demo/run.py prints as demo/output.svg, the picture on the front page.

  python3 demo/draw.py

Run it again when the output changes; a test fails until you do. Exit 0 written, 1 the demo failed.
"""
import html, pathlib, subprocess, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent


def picture(text):
    lines = ["$ python3 demo/run.py", ""] + text.rstrip().splitlines()
    height, rows = 40 + 22 * len(lines) + 16, []
    for i, l in enumerate(lines):
        bad = "not wired" in l or "refunds.pay order-17" in l
        colour = "#ff9e8a" if bad else "#8fd6a5" if l.endswith("OK") else "#ffffff" if l[:1].isdigit() or l.startswith("$") else "#b9c4d0"
        rows.append(f'<text x="24" y="{58 + 22 * i}" fill="{colour}"{" font-weight=" + chr(34) + "700" + chr(34) if bad or l[:1].isdigit() else ""} xml:space="preserve">{html.escape(l)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}" width="760" height="{height}" role="img" aria-label="Terminal output of demo/run.py">'
            f'<rect width="760" height="{height}" rx="10" fill="#14202b"/><circle cx="24" cy="20" r="5" fill="#53626f"/><circle cx="42" cy="20" r="5" fill="#53626f"/><circle cx="60" cy="20" r="5" fill="#53626f"/>'
            f'<g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5">{"".join(rows)}</g></svg>\n')


if __name__ == "__main__":
    r = subprocess.run([sys.executable, "-B", str(HERE / "run.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.stderr.write(r.stdout + r.stderr); sys.exit(1)
    (HERE / "output.svg").write_text(picture(r.stdout), encoding="utf-8")
