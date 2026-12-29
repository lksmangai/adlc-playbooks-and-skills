#!/usr/bin/env python3
"""Write routing results in the shape routing_score.py reads, so the results file is produced by a program.

  record_routing.py --list [--cases tests/routing-cases.json]
        print every prompt, numbered, in the order to send them
  record_routing.py results.jsonl --prompt "<the prompt as sent>" --selected <skill | none>
        append one run
  record_routing.py results.jsonl --from pairs.tsv
        append many: one run per line, the prompt, a tab, then the skill that loaded (or none)

A prompt that is not in the cases file, or a skill the cases file does not know, is refused and nothing is
appended. Prompts are compared without case or extra spaces and written as the cases file spells them.
Exit 0 written or listed, 1 refused.
"""
import argparse, json, pathlib, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results", nargs="?"); ap.add_argument("--cases", default=str(pathlib.Path(__file__).parent / "routing-cases.json"))
    ap.add_argument("--list", action="store_true"); ap.add_argument("--prompt"); ap.add_argument("--selected"); ap.add_argument("--from", dest="src")
    a = ap.parse_args()
    norm = lambda p: " ".join(str(p).split()).lower()
    try:
        whole = json.loads(pathlib.Path(a.cases).read_text(encoding="utf-8"))
        cases = whole["cases"]
        prompts = {}
        for skill, c in cases.items():
            for p in list(c.get("must_select", [])) + [pair[0] for pair in c.get("near_miss", [])]:
                prompts.setdefault(norm(p), p)
        for p in whole.get("no_skill", []):
            prompts.setdefault(norm(p), p)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e:
        print(f"error: cannot read the cases file ({type(e).__name__}: {e})", file=sys.stderr); return 1
    if a.list:
        for n, p in enumerate(prompts.values(), 1):
            print(f"{n:3}  {p}")
        return 0
    if not a.results or bool(a.src) == bool(a.prompt):
        ap.error("give a results file and either --prompt with --selected, or --from")
    pairs = []
    if a.src:
        try:
            for n, line in enumerate(pathlib.Path(a.src).read_text(encoding="utf-8").splitlines(), 1):
                if line.strip():
                    if "\t" not in line:
                        print(f"error: {a.src} line {n}: expected the prompt, a tab, then the skill", file=sys.stderr); return 1
                    pairs.append(tuple(x.strip() for x in line.rsplit("\t", 1)))
        except (OSError, UnicodeDecodeError) as e:
            print(f"error: cannot read {a.src}: {e}", file=sys.stderr); return 1
    else:
        if a.selected is None:
            ap.error("--prompt needs --selected (the skill that loaded, or none)")
        pairs.append((a.prompt, a.selected.strip()))
    rows = []
    for p, sel in pairs:
        if norm(p) not in prompts:
            print(f"error: not a prompt in the cases file: {p!r} - nothing was written", file=sys.stderr); return 1
        if sel.lower() in ("none", "null", ""):
            sel = None
        elif sel not in cases:
            print(f"error: {sel!r} is not a skill in the cases file - nothing was written", file=sys.stderr); return 1
        rows.append({"prompt": prompts[norm(p)], "selected": sel})
    try:
        with open(a.results, "a", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    except OSError as e:
        print(f"error: cannot write {a.results}: {e}", file=sys.stderr); return 1
    print(f"{len(rows)} run(s) appended to {a.results}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
