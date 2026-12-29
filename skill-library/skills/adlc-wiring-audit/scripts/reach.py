#!/usr/bin/env python3
"""Ask whether each control can be reached from where requests actually enter.

  reach.py <controls-dir> --root <src> --entry <file.py[:function]> [--entry ...] [--json]

call_sites.py shows that a control is used somewhere. This shows whether any use lies on a path from an entry
point: the request handler, the worker loop, the command a person runs. Python sources only.

It builds a graph by parsing, and links a name to every function in the tree with that name. So it
over-connects on purpose (using a class counts as reaching all of its methods): "NO PATH" is the strong answer, and a path it prints is a lead to open and read,
not proof. It cannot see a call made through a string, a registry filled at run time or a framework's own
routing - name those handlers as entries. Tests are not searched.
An --entry may be written relative to the current directory or to --root. An entry that names a file and no
function starts from every function in that file. A name imported under another name (`import x as y`) is followed.
Exit 0 every control has a path, 2 at least one has none or could not be parsed, 1 an entry or directory was
not found, cannot be parsed, or lies outside --root, or the controls directory is outside --root.
"""
import argparse, ast, collections, json, pathlib, re, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

SKIP = {"tests", "test", "__pycache__", ".venv", "venv", "node_modules", ".git"}
DEFS = (ast.FunctionDef, ast.AsyncFunctionDef)


def names_used(nodes):
    out = set()
    for n in nodes:
        for x in ast.walk(n):
            if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load):
                out.add(x.id)
            elif isinstance(x, ast.Attribute):
                out.add(x.attr)
    return out


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("controls"); ap.add_argument("--root", required=True)
    ap.add_argument("--entry", action="append", required=True); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root, cdir = pathlib.Path(a.root).resolve(), pathlib.Path(a.controls).resolve()
    if not root.is_dir() or not cdir.is_dir():
        print("error: --root and the controls directory must both exist", file=sys.stderr); return 1
    if root != cdir and root not in cdir.parents:
        print("error: the controls directory must be inside --root", file=sys.stderr); return 1

    uses, by_name, modules, imports, unparsed, methods, alias = {}, collections.defaultdict(set), {}, {}, set(), {}, {}
    for f in sorted(root.rglob("*.py")):
        rel = f.relative_to(root)
        if SKIP & set(rel.parts) or f.name.startswith("test_"):
            continue
        try:
            tree = ast.parse(f.read_text(encoding="utf-8", errors="replace"))
        except (SyntaxError, ValueError):
            unparsed.add(rel.as_posix()); continue
        mod = (rel.as_posix(), "<module>"); modules[rel.as_posix()] = f
        top, imported = [], set()
        alias[rel.as_posix()] = {al.asname: al.name.split(".")[-1] for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))
                           for al in n.names if al.asname}           # `import x as y`: a use of y is a use of x
        for n in tree.body:
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                imported |= {(al.name if isinstance(n, ast.Import) else (n.module or "")).split(".")[-1] for al in n.names}
                imported |= {al.name for al in n.names} if isinstance(n, ast.ImportFrom) else set()
        stack = [(n, "") for n in tree.body]
        while stack:
            n, prefix = stack.pop()
            if isinstance(n, DEFS):
                node = (rel.as_posix(), prefix + n.name)
                uses[node] = names_used(n.body) | names_used(n.args.defaults)
                by_name[n.name].add(node)
                if n.decorator_list:           # registered by a decorator: reachable from its own module
                    top.append(ast.Name(id=n.name, ctx=ast.Load()))
                    top.extend(n.decorator_list)
                stack += [(c, prefix + n.name + ".") for c in n.body if isinstance(c, DEFS + (ast.ClassDef,))]
            elif isinstance(n, ast.ClassDef):
                cls = (rel.as_posix(), prefix + n.name)          # using a class reaches every method it defines
                uses[cls] = set(); by_name[n.name].add(cls)
                methods[cls] = [(rel.as_posix(), prefix + n.name + "." + c.name) for c in n.body if isinstance(c, DEFS)]
                top += n.decorator_list + n.bases
                stack += [(c, prefix + n.name + ".") for c in n.body]
            else:
                if not prefix:
                    top.append(n)
                # a function may be defined inside if / try / with / for at any level: find it there too
                for field in ("body", "orelse", "finalbody", "handlers"):
                    for c in getattr(n, field, None) or []:
                        if isinstance(c, ast.ExceptHandler):
                            stack += [(x, prefix) for x in c.body if isinstance(x, ast.stmt)]
                        elif isinstance(c, ast.stmt):
                            stack.append((c, prefix))
        uses[mod] = names_used(top); imports[mod] = imported

    stems = collections.defaultdict(set)
    for rel in modules:
        stems[pathlib.PurePath(rel).stem].add((rel, "<module>"))
        if pathlib.PurePath(rel).name == "__init__.py":
            stems[pathlib.PurePath(rel).parent.name].add((rel, "<module>"))

    def out_edges(node):
        t = set()
        for name in uses.get(node, ()):
            real = alias.get(node[0], {}).get(name)
            for nm in (name, real) if real else (name,):
                t |= {x for x in by_name.get(nm, ()) if x in uses}
                t |= stems.get(nm, set()) if nm == real else set()
        for name in imports.get(node, ()):
            t |= stems.get(name, set())
        t |= set(methods.get(node, ()))
        if node[1] != "<module>":
            t.add((node[0], "<module>"))       # a function runs with its module already imported
        return t

    starts = []
    for e in a.entry:
        path, func = e, ""                                    # split on the last colon only: C:\src\api.py has one of its own
        m = re.match(r"^(.*\.py):([A-Za-z_][\w.]*)$", e)
        if m:
            path, func = m.groups()
        given = pathlib.Path(path)
        found = given if given.exists() else root / given          # also accept a path written relative to --root
        try:
            rel = found.resolve().relative_to(root).as_posix() if found.exists() else path
        except ValueError:
            print(f"error: entry is outside --root: {path}", file=sys.stderr); return 1
        if rel in unparsed:
            print(f"error: entry file cannot be parsed as Python: {path}", file=sys.stderr); return 1
        if rel not in modules:
            print(f"error: entry file not found under --root: {path}", file=sys.stderr); return 1
        if func:
            hit = [n for n in uses if n[0] == rel and n[1].split(".")[-1] == func]
            if not hit:
                print(f"error: no function {func} in {path}", file=sys.stderr); return 1
            starts += hit
        else:                                   # a file with no function named: anything in it may be what the framework calls
            starts.append((rel, "<module>"))
            starts += [n for n in uses if n[0] == rel and n[1] != "<module>"]

    parent, queue = {s: None for s in starts}, collections.deque(starts)
    while queue:
        n = queue.popleft()
        for m in sorted(out_edges(n)):
            if m not in parent:
                parent[m] = n; queue.append(m)

    results, missing = [], 0
    for f in sorted(cdir.rglob("*.py")):
        if f.name == "__init__.py":
            continue
        rel = f.relative_to(root).as_posix() if root in f.parents else str(f)
        public = [n for n in uses if n[0] == rel and n[1] != "<module>" and not n[1].split(".")[-1].startswith("_")]
        hit = next((n for n in sorted(public) if n in parent), None)
        chain = []
        while hit is not None:
            chain.append(f"{hit[0]}:{hit[1]}" + ("  (a class: counted as reaching every method it defines)" if hit in methods else ""))
            hit = parent[hit]
        missing += not chain
        results.append({"control": rel, "reachable": bool(chain), "path": list(reversed(chain)), "parsed": rel not in unparsed})

    if a.json:
        print(json.dumps({"entries": a.entry, "controls": results}, indent=2))
    else:
        for r in results:
            print(f"{r['control']}: " + ("on a path - open each step:" if r["reachable"] else "could not be parsed as Python - no answer for it" if not r["parsed"]
                                         else "NO PATH from any entry point   <- used somewhere is not on the path"))
            for step in r["path"]:
                print(f"    {step}")
        print(f"\n{len(results) - missing}/{len(results)} controls have a path from {len(starts)} entry point(s)")
    return 2 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
