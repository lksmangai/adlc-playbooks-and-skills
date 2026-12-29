#!/usr/bin/env python3
"""Score a recorded routing run against tests/routing-cases.json. Makes no model calls.

  routing_score.py results.jsonl [--cases tests/routing-cases.json] [--min-runs 3] [--verbose] [--stamp]

results.jsonl: one line per run of one prompt, written by whatever harness you used:
  {"prompt": "This run is stuck in running", "selected": "adlc-debug"}
"selected" is the skill that loaded; use null when none did.

A must-select prompt passes only when its skill loaded on every run. A near-miss prompt passes only when the
named other skill loaded on every run. A no_skill prompt (the top-level "no_skill" list: requests that use this
library's words and are not its work) passes only when nothing loaded on every run. Exit 0 all pass, 2 any prompt failed or was run fewer than --min-runs
times, 1 unreadable input, a prompt that is not in the cases file, or a prompt the cases file lists twice.
--verbose also lists every prompt that passed, so a results row can be filled in from the output alone.
--stamp writes tests/results/measured.json: the score with a hash of the cases file and of every skill
description as they stand, so the library check can say when either has changed since.
"""
import argparse, collections, json, pathlib, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results")
    ap.add_argument("--cases", default=str(pathlib.Path(__file__).resolve().parent / "routing-cases.json"))
    ap.add_argument("--min-runs", type=int, default=3); ap.add_argument("--verbose", action="store_true"); ap.add_argument("--stamp", action="store_true")
    a = ap.parse_args()
    try:
        whole = json.loads(pathlib.Path(a.cases).read_text(encoding="utf-8"))
        cases, nothing = whole["cases"], whole.get("no_skill", [])
        runs = [json.loads(l) for l in pathlib.Path(a.results).read_text(encoding="utf-8").splitlines() if l.strip()]
        expected, shown = {}, {}  # prompt, compared without case or outer spaces -> (owning skill, kind, skill that should load)
        norm = lambda p: " ".join(str(p).split()).lower()
        if not isinstance(cases, dict) or not all(isinstance(c, dict) for c in cases.values()):
            raise ValueError("'cases' must map each skill to its must_select and near_miss lists")
        if not isinstance(nothing, list) or not all(isinstance(p, str) for p in nothing):
            raise ValueError("'no_skill' must be a list of prompts")
        for skill, c in list(cases.items()) + [("(no skill)", {"no_skill": nothing})]:
            for p, kind, want in [(p, "must_select", skill) for p in c.get("must_select", [])] + \
                                 [(p, "near_miss", other) for p, other in c.get("near_miss", [])] + \
                                 [(p, "no_skill", None) for p in c.get("no_skill", [])]:
                if norm(p) in expected:
                    print(f"error: the cases file lists the prompt {p!r} twice ({expected[norm(p)][0]} and {skill}); "
                          "one expectation would be dropped", file=sys.stderr); return 1
                expected[norm(p)] = (skill, kind, want); shown[norm(p)] = p
        got = collections.defaultdict(list)
        for r in runs:
            if norm(r["prompt"]) not in expected:
                print(f"error: not a prompt in the cases file: {r['prompt']!r}", file=sys.stderr); return 1
            got[norm(r["prompt"])].append(r.get("selected"))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"error: cannot read the input ({type(e).__name__}: {e})", file=sys.stderr); return 1

    tally = collections.defaultdict(lambda: [0, 0])  # (skill, kind) -> [passed, total]
    bad, good = [], []
    for key, (skill, kind, want) in expected.items():
        sel, prompt = got.get(key, []), shown[key]
        ok = len(sel) >= a.min_runs and all(s == want for s in sel)
        tally[(skill, kind)][1] += 1; tally[(skill, kind)][0] += ok
        if ok:
            good.append(f"  pass {kind:11} {skill}: {prompt!r} - {len(sel)}/{len(sel)} runs loaded {want or 'nothing'}")
        if not ok:
            why = f"run {len(sel)} time(s), need {a.min_runs}" if len(sel) < a.min_runs else \
                  f"{sum(s == want for s in sel)}/{len(sel)} runs loaded {want or 'nothing'}; others loaded " + ", ".join(sorted({str(s) for s in sel if s != want}))
            bad.append(f"  {kind:11} {skill}: {prompt!r} - {why}")
    print(f"{'skill':28} must_select  near_miss")
    for skill in cases:
        m, n = tally[(skill, "must_select")], tally[(skill, "near_miss")]
        print(f"{skill:28} {m[0]}/{m[1]:<10} {n[0]}/{n[1]}")
    if nothing:
        z = tally[("(no skill)", "no_skill")]
        print(f"{'should load nothing':28} {z[0]}/{z[1]}")
    wrong = sum(1 for k, (sk, kind, want) in expected.items() for x in got.get(k, []) if x != want and x is not None and want is not None)
    missed = sum(1 for k, (sk, kind, want) in expected.items() for x in got.get(k, []) if x is None and want is not None)
    needless = sum(1 for k, (sk, kind, want) in expected.items() for x in got.get(k, []) if x is not None and want is None)
    print(f"\nof {sum(len(v) for v in got.values())} runs: {wrong} loaded the wrong skill, {missed} loaded none where one was due, {needless} loaded one where none was due")
    tot = [sum(v[i] for v in tally.values()) for i in (0, 1)]
    print(f"\n{tot[0]}/{tot[1]} prompts passed on every one of at least {a.min_runs} runs")
    for line in (good if a.verbose else []) + bad:
        print(line)
    if a.stamp:
        import datetime, hashlib, re
        lib = pathlib.Path(__file__).resolve().parent.parent
        h = hashlib.sha256()
        for d in sorted(p for p in (lib / "skills").iterdir() if p.is_dir() and not p.name.startswith("_")):
            m = re.search(r"^description:\s*(.*)$", (d / "SKILL.md").read_text(encoding="utf-8"), re.M)
            h.update((d.name + "\n" + (m.group(1) if m else "") + "\n").encode("utf-8"))
        out = lib / "tests" / "results" / "measured.json"; out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps({"date": datetime.date.today().isoformat(), "results": pathlib.Path(a.results).name, "passed": tot[0], "total": tot[1],
                                   "runs_per_prompt": a.min_runs, "cases_sha256": hashlib.sha256(pathlib.Path(a.cases).read_bytes().replace(b"\r\n", b"\n")).hexdigest(),
                                   "descriptions_sha256": h.hexdigest()}, indent=2) + "\n", encoding="utf-8")
        print(f"stamped {out.relative_to(lib)}")
    never = [k for k in expected if not got.get(k)]
    if never and len(never) < len(expected):
        print(f"\nnote: {len(never)} prompt(s) in the cases file have no run at all in these results. If every other prompt has its runs, "
              "the results were probably recorded against an earlier cases file: score them with that file (--cases).")
    return 2 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
