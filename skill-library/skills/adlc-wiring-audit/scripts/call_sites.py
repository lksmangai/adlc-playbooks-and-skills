#!/usr/bin/env python3
"""Count uses of each control module's public names from outside the module and outside tests.

  call_sites.py <controls-dir> --root <src> [--min N]

Counts the distinct lines (file:line) where a control's name is loaded, found by parsing (not text search), so
comments, docstrings and a bare import do not score, and two uses on one line count once. It does NOT prove a call site is reachable from an entrypoint: open each one.
Python sources only. Exit 2 when any control has fewer than --min uses (default 1).
"""
import argparse, ast, pathlib, sys

SKIP = {"tests", "test", "__pycache__", ".venv", "venv", "node_modules", ".git"}


def public_names(path):
    tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
    return {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
            and not n.name.startswith("_")}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("controls"); ap.add_argument("--root", required=True); ap.add_argument("--min", type=int, default=1)
    a = ap.parse_args()
    cdir = pathlib.Path(a.controls).resolve(); root = pathlib.Path(a.root).resolve()
    controls = {p: public_names(p) for p in sorted(cdir.rglob("*.py")) if p.name != "__init__.py"}
    uses = {p: [] for p in controls}
    for f in sorted(root.rglob("*.py")):
        if SKIP & set(f.relative_to(root).parts) or f.name.startswith("test_") or cdir in f.resolve().parents:
            continue
        try:
            tree = ast.parse(f.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            continue
        imported = {}  # local name -> control module path
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom) and n.module:
                for p, names in controls.items():
                    if n.module.split(".")[-1] == p.stem:
                        for al in n.names:
                            if al.name in names:
                                imported[al.asname or al.name] = p
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for al in n.names:
                    for p in controls:
                        if al.name.split(".")[-1] == p.stem:
                            imported[(al.asname or al.name).split(".")[-1]] = p
        for n in ast.walk(tree):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in imported:
                uses[imported[n.id]].append(f"{f.relative_to(root)}:{n.lineno}")
    low = 0
    for p, sites in uses.items():
        sites = sorted(set(sites))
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
