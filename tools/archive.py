#!/usr/bin/env python3
"""Make a copy of this repository to hand to someone, and let them check that it is the copy that was meant.

  archive.py make <out.zip> [--without <top-level folder> ...]
        zip every file git tracks, leaving out the folders named, with ARCHIVE-MANIFEST.json at the top:
        the commit, what was left out on purpose, and the SHA-256 of every file that is in.
  archive.py check <zip or extracted folder>
        compare what is there with its manifest. Says what was left out on purpose.

A copy with a folder removed looks the same as a copy that lost a folder by accident; the manifest tells them apart.
Reads only, except that `make` writes the one zip it is asked for. Exit 0 made, or the copy matches its manifest;
2 it does not match (each difference is listed); 1 it has no manifest, cannot be read, or the command was not understood.
"""
import argparse, hashlib, json, pathlib, subprocess, sys, zipfile
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

NAME = "ARCHIVE-MANIFEST.json"
ROOT = pathlib.Path(__file__).resolve().parent.parent


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def git(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "git failed")
    return r.stdout


def make(out, without):
    try:
        files = [f for f in git("ls-files", "-z").split("\0") if f]
        commit = git("rev-parse", "HEAD").strip()
        dirty = bool(git("status", "--porcelain").strip())
    except (RuntimeError, OSError) as e:
        print(f"error: this needs the git checkout the copy is made from ({e})", file=sys.stderr); return 1
    tops = {f.split("/")[0] for f in files}
    unknown = [w for w in without if w.strip("/") not in tops]
    if unknown:
        print(f"error: not a top-level folder or file of this repository: {', '.join(unknown)}", file=sys.stderr); return 1
    left = sorted(w.strip("/") for w in without)
    keep = [f for f in files if f.split("/")[0] not in left and (ROOT / f).is_file()]
    listed = {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in keep}
    manifest = {"repository": "adlc-playbooks-and-skills", "commit": commit, "uncommitted_changes": dirty, "left_out_on_purpose": left,
                "files": listed, "how_to_check": "python3 tools/archive.py check <this zip, or the folder it was extracted to>"}
    try:
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(NAME, json.dumps(manifest, indent=1) + "\n")
            for f in keep:
                z.write(ROOT / f, f)
    except OSError as e:
        print(f"error: cannot write {out}: {e}", file=sys.stderr); return 1
    print(f"{out}: {len(keep)} files from commit {commit[:7]}" + (f", left out on purpose: {', '.join(left)}" if left else "")
          + ("; the working tree had uncommitted changes" if dirty else ""))
    return 0


def check(target):
    p = pathlib.Path(target)
    try:
        if p.is_dir():
            roots = [p] + [d for d in p.iterdir() if d.is_dir()]
            base = next((d for d in roots if (d / NAME).is_file()), None)
            if base is None:
                print(f"error: no {NAME} in {target}: this copy was not made with archive.py, so nothing says what it should hold", file=sys.stderr); return 1
            m = json.loads((base / NAME).read_text(encoding="utf-8"))
            have = {f.relative_to(base).as_posix(): f for f in base.rglob("*") if f.is_file() and f.name != NAME and "__pycache__" not in f.parts}
            digest = lambda k: hashlib.sha256(have[k].read_bytes()).hexdigest()
        else:
            z = zipfile.ZipFile(p); names = [n for n in z.namelist() if not n.endswith("/")]
            top = next((n for n in names if n == NAME or n.endswith("/" + NAME) and n.count("/") == 1), None)
            if top is None:
                print(f"error: no {NAME} in {target}: this copy was not made with archive.py, so nothing says what it should hold", file=sys.stderr); return 1
            prefix = top[:-len(NAME)]
            m = json.loads(z.read(top).decode("utf-8"))
            have = {n[len(prefix):]: n for n in names if n.startswith(prefix) and n != top}
            digest = lambda k: hashlib.sha256(z.read(have[k])).hexdigest()
        want = m["files"]
        if not isinstance(want, dict):
            raise ValueError("the manifest's 'files' is not a list of files")
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as e:
        print(f"error: {target} cannot be read as a copy with a manifest ({e or type(e).__name__})", file=sys.stderr); return 1
    bad = [f"missing   {k}" for k in sorted(want) if k not in have]
    bad += [f"changed   {k}" for k in sorted(want) if k in have and digest(k) != want[k]]
    bad += [f"not listed {k}" for k in sorted(have) if k not in want]
    for line in bad:
        print(line)
    left = m.get("left_out_on_purpose") or []
    print(f"{len(want)} files listed, from commit {str(m.get('commit'))[:7]}; {len(bad)} difference(s)."
          + (f" Left out on purpose: {', '.join(left)}." if left else " Nothing was left out.")
          + (" The copy was made from a working tree with uncommitted changes." if m.get("uncommitted_changes") else ""))
    return 2 if bad else 0


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True, parser_class=Parser)
    a = sub.add_parser("make"); a.add_argument("out"); a.add_argument("--without", nargs="*", default=[])
    c = sub.add_parser("check"); c.add_argument("target")
    args = ap.parse_args()
    return make(args.out, args.without) if args.cmd == "make" else check(args.target)


if __name__ == "__main__":
    sys.exit(main())
