#!/usr/bin/env python3
"""Count uses of each control module's public names from outside the module and outside tests.

  call_sites.py <controls-dir> --root <src> [--min N]

Counts the distinct lines (file:line) where a control's name is loaded, found by parsing (not text search), so
comments, docstrings and a bare import do not score, and two uses on one line count once. It does NOT prove a call site is reachable from an entrypoint: open each one.
Every import form is followed: `from controls.gate import check`, `from controls import gate`, `import controls.gate`,
`import controls.gate as g` and `from controls.gate import *`. A dotted import is matched against the control's path, so `from utils.validator import check` does not score
for `controls/validator.py`; a relative or bare import (`from .validator import check`) is matched by file name.
Python sources only. Exit 2 when any control has fewer than --min uses (default 1) or cannot be parsed,
1 when a directory does not exist or the controls directory is outside --root.
"""
import argparse, ast, pathlib, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

SKIP = {"tests", "test", "__pycache__", ".venv", "venv", "node_modules", ".git"}


def public_names(path):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    except (SyntaxError, ValueError):
        return None                                # cannot be read as Python: reported, never counted as wired
    return {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
            and not n.name.startswith("_")}


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("controls"); ap.add_argument("--root", required=True); ap.add_argument("--min", type=int, default=1)
    a = ap.parse_args()
    cdir = pathlib.Path(a.controls).resolve(); root = pathlib.Path(a.root).resolve()
    if not cdir.is_dir() or not root.is_dir():
        print("error: the controls directory and --root must both exist", file=sys.stderr); return 1
    try:
        dotted = lambda p: p.relative_to(root).with_suffix("").parts
        [dotted(p) for p in cdir.rglob("*.py")]
    except ValueError:
        print("error: the controls directory must be inside --root", file=sys.stderr); return 1

    def same_module(module, p):
        """`from a.b.gate import x` names control .../b/gate.py only if every part it gives agrees with the path."""
        given, have = module.split("."), dotted(p)
        return given[-1] == p.stem and all(g == h for g, h in zip(reversed(given), reversed(have)))
    controls = {p: public_names(p) for p in sorted(cdir.rglob("*.py")) if p.name != "__init__.py"}
    uses = {p: [] for p in controls}
    for f in sorted(root.rglob("*.py")):
        if SKIP & set(f.relative_to(root).parts) or f.name.startswith("test_") or cdir in f.resolve().parents:
            continue
        try:
            tree = ast.parse(f.read_text(encoding="utf-8", errors="replace"))
        except (SyntaxError, ValueError):
            continue
        imported, chains = {}, {}                  # local name -> control; dotted name (import a.b.c) -> control
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom):
                for p, names in controls.items():
                    if n.module and same_module(n.module, p):           # from pkg.control import name | *
                        for al in n.names:
                            if al.name == "*":
                                imported.update({x: p for x in (names or ())})
                            elif al.name in (names or ()):
                                imported[al.asname or al.name] = p
                    for al in n.names:                                  # from pkg import control
                        whole = f"{n.module}.{al.name}" if n.module else al.name
                        if al.name != "*" and same_module(whole, p):
                            imported[al.asname or al.name] = p
            elif isinstance(n, ast.Import):
                for al in n.names:
                    for p in controls:
                        if same_module(al.name, p):
                            if al.asname or "." not in al.name:
                                imported[al.asname or al.name] = p
                            else:
                                chains[al.name] = p                     # import a.b.control: used as a.b.control.name
        def dotted_name(n):
            parts = []
            while isinstance(n, ast.Attribute):
                parts.append(n.attr); n = n.value
            return ".".join([n.id] + parts[::-1]) if isinstance(n, ast.Name) else None
        for n in ast.walk(tree):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in imported:
                uses[imported[n.id]].append(f"{f.relative_to(root).as_posix()}:{n.lineno}")
            elif chains and isinstance(n, ast.Attribute) and dotted_name(n) in chains:
                uses[chains[dotted_name(n)]].append(f"{f.relative_to(root).as_posix()}:{n.lineno}")
    low = 0
    for p, sites in uses.items():
        sites = sorted(set(sites))
        if controls[p] is None:
            low += 1; print(f"{p.relative_to(cdir)!s:32}   ? could not be parsed as Python - not counted as wired"); continue
        flag = "" if len(sites) >= a.min else "   <- declared, not wired"
        low += len(sites) < a.min
        print(f"{p.relative_to(cdir)!s:32} {len(sites):3} use(s){flag}")
        for s in sites[:8]:
            print(f"    {s}")
    wired = len(uses) - low
    print(f"\nwiring coverage: {wired}/{len(uses)}" + (f" = {100 * wired // len(uses)}%" if uses else ""))
    return 2 if low else 0


if __name__ == "__main__":
    sys.exit(main())
