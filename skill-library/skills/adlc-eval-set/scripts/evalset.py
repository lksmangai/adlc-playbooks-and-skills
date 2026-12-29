#!/usr/bin/env python3
"""The answer key in .adlc/evalset.json: check it, record its approval, lock what must never shrink.

  evalset.py init                      write an empty key
  evalset.py check [--json]            exit 0 the key is sound, 2 gaps listed, 3 no key, 4 key unreadable
  evalset.py approve --by "<person>"   record that a named person approved the expected results as they stand
  evalset.py lock                      record the regression cases present now; from here one leaves only by a
                                       retirement with a reason and a named person. Exit 2, nothing locked, when a
                                       retirement has neither
  evalset.py claim --passed N --of M   say what a result supports, in words. Exit 0; 1 if the numbers make no sense

A case is one input with the result a person agreed is right. Each case names its sets: smoke (every change),
regression (every merge), full (before the gate), adversarial (before the gate, and on a calendar).

The approval is stored with a digest of the cases. When an input or an expected result changes, the approval
no longer counts, and check says so. A digest shows change, not who made it.

Exit 1 is a refusal or a command that could not be understood; nothing was written. Any exit other than 0
means stop. The checker reads the shape of the key. It cannot tell whether an expected result is right:
that is what the approval is for.
Run it from anywhere inside the repository: the records are read at its root.
"""
import argparse, atexit, datetime, hashlib, json, math, os, re, sys, time
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

PATH = os.path.join(".adlc", "evalset.json")

FORMAT = 1


def not_from_later(d):
    """A record written by a later version of this script is not read by guesswork: it is unreadable here."""
    v = d.get("version", FORMAT)
    if type(v) is not int or v > FORMAT:
        raise ValueError(f"it says format version {v!r}, and this script reads up to {FORMAT}. Update the skill; do not edit the number")
SETS = ("smoke", "regression", "full", "adversarial")
KINDS = ("outcome", "path", "must_not")
SMOKE_MAX = 30
NOT_A_PERSON = {"tbd", "todo", "n/a", "na", "none", "agent", "ai", "claude", "auto", "automatic", "bot", "system", "unknown", "tbc",
                "pending", "the", "team", "nobody", "anyone", "someone", "everyone", "client", "customer", "lead", "manager",
                "owner", "qa", "qe", "ops", "support", "admin", "engineering", "product", "security", "risk", "compliance",
                "legal", "reviewer", "reviewers", "approver", "squad", "group", "department", "domain", "business", "of", "and"}


def names_a_person(by):
    words = re.findall(r"[^\W\d_]+", str(by).lower())
    return bool(words) and not all(w in NOT_A_PERSON for w in words)


def text(v):
    return v.strip() if isinstance(v, str) else ""


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means "gaps"
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def load():
    if not os.path.exists(PATH):
        return None, 3
    try:
        with open(PATH, encoding="utf-8") as f:
            d = json.load(f)
        if not isinstance(d, dict):
            raise ValueError("the key is not an object")
        not_from_later(d)
        for k, t in (("cases", list), ("retired", list), ("approval", dict), ("locked", list)):
            d.setdefault(k, t())
            if not isinstance(d[k], t):
                raise ValueError(f"'{k}' is not in the expected shape")
        for c in d["cases"] + d["retired"]:
            if not isinstance(c, dict) or not isinstance(c.get("id"), str) or not c["id"].strip():
                raise ValueError("a case has no id")
        for c in d["cases"]:
            c.setdefault("sets", [])
            if not isinstance(c["sets"], list):
                raise ValueError(f"case {c['id']}: 'sets' is not a list")
        if not all(isinstance(x, str) for x in d["locked"]):
            raise ValueError("'locked' is not a list of case ids")
        return d, 0
    except Exception as e:  # unreadable is its own answer, never "sound"
        print(f"answer key unreadable: {e}", file=sys.stderr)
        return None, 4


def hold(path):
    """One writer at a time. The scripts read a record, change it and replace the file whole, so without this the later of
    two writers silently undoes the earlier. Taken before the read and released on exit. A lock nobody releases is
    refused, never broken: only a person knows whether its writer is still running."""
    lock = path + ".lock"
    try:
        wait = float(os.environ.get("ADLC_LOCK_SECONDS", "15"))
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    except (OSError, ValueError) as e:
        sys.exit(f"refused: cannot write {path}: its lock could not be taken: {e}")
    end = time.monotonic() + wait
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except OSError as e:
            if not isinstance(e, FileExistsError) and not (os.name == "nt" and isinstance(e, PermissionError)):   # Windows says this for a lock being removed
                sys.exit(f"refused: cannot write {path}: its lock could not be taken: {e}")
            if time.monotonic() >= end:
                sys.exit(f"refused: {lock} is held by another writer ({e.__class__.__name__}). Nothing was written. If no other run is going, remove it and try again")
            time.sleep(0.02)
    os.write(fd, str(os.getpid()).encode()); os.close(fd)

    def release():
        try:
            os.remove(lock)
        except OSError:
            pass
    atexit.register(release)


def save(d):
    try:
        os.makedirs(".adlc", exist_ok=True)
        tmp = PATH + ".tmp"
        d["version"] = FORMAT
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=2, ensure_ascii=False); f.write("\n")
        os.replace(tmp, PATH)
    except OSError as e:
        sys.exit(f"refused: cannot write {PATH}: {e}")


def digest(d):
    body = sorted([c["id"], c.get("input"), c.get("expected"), c.get("path"), text(c.get("kind"))] for c in d["cases"])
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()


def gaps(d):
    g, notes, count = [], [], {s: 0 for s in SETS}
    ids = [c["id"].strip() for c in d["cases"]]
    for i in sorted({x for x in ids if ids.count(x) > 1}):
        g.append(f"{i}: two cases share this id")
    for c in d["cases"]:
        cid, kind = c["id"].strip(), text(c.get("kind"))
        sets = [s for s in c["sets"] if isinstance(s, str)]
        if kind not in KINDS: g.append(f"{cid}: 'kind' is not one of {', '.join(KINDS)}")
        if c.get("input") in (None, "", [], {}): g.append(f"{cid}: no input")
        if kind == "path" and not (isinstance(c.get("path"), list) and c["path"]):
            g.append(f"{cid}: a path case lists the steps it expects, in 'path'")
        elif kind != "path" and c.get("expected") in (None, "", [], {}):
            g.append(f"{cid}: no expected result" + (" (for must_not: what must not happen)" if kind == "must_not" else ""))
        if not text(c.get("source")): g.append(f"{cid}: no source. A case comes from a requirement, a watched case or an incident")
        bad = [s for s in sets if s not in SETS]
        if bad or not sets: g.append(f"{cid}: " + (f"unknown set {bad[0]!r}" if bad else "in no set") + f". Sets are {', '.join(SETS)}")
        if "smoke" in sets and c.get("held_out") is True: g.append(f"{cid}: held out and in the smoke set. Whoever builds sees the smoke set")
        for s in set(sets) & set(SETS): count[s] += 1
    present = set(ids); retired = {c["id"].strip(): c for c in d["retired"]}
    for cid in d["locked"]:
        if cid in present and "regression" in next(c for c in d["cases"] if c["id"].strip() == cid)["sets"]: continue
        r = retired.get(cid)
        if not r: g.append(f"{cid}: was in the locked regression set and is gone. The regression set only grows; retire a case with a reason")
        elif not text(r.get("reason")) or not names_a_person(r.get("by", "")): g.append(f"{cid}: retired without a reason and a named person")
    if d["cases"]:
        if count["smoke"] == 0: g.append("smoke set: empty. Nothing runs on every change")
        if count["smoke"] > SMOKE_MAX: g.append(f"smoke set: {count['smoke']} cases. Over {SMOKE_MAX} it stops being run on every change")
        must = [c for c in d["cases"] if text(c.get("kind")) == "must_not"]
        if must and not any("smoke" in c["sets"] for c in must): g.append("smoke set: no must-not-happen case in it")
        if count["full"] == 0: g.append("full key: empty. Nothing stands behind the release gate")
        if count["adversarial"] == 0: notes.append("adversarial set: empty")
        if not must: notes.append("no must-not-happen case anywhere in the key")
    ap = d["approval"]
    if not ap: g.append("approval: no named person has approved the expected results")
    elif not names_a_person(ap.get("by", "")) or ap.get("digest") != digest(d):
        g.append("approval: a case changed after the key was approved. Ask for the approval again" if names_a_person(ap.get("by", "")) else "approval: not by a named person")
    return g, notes, count


def claim(passed, of):
    """What a result supports. No failures: the rule of three. Otherwise a 95% Wilson interval."""
    if of < 1 or passed < 0 or passed > of:
        return None
    if passed == of:
        low = max(0.0, 1 - 3 / of)
        return f"{passed} of {of} passed. With no failures in {of} runs this supports a pass rate of about {low:.0%} or better, and no more. Report it as \"{passed} of {of}\"."
    p, z = passed / of, 1.96
    mid = (p + z * z / (2 * of)) / (1 + z * z / of); half = z * math.sqrt(p * (1 - p) / of + z * z / (4 * of * of)) / (1 + z * z / of)
    return f"{passed} of {of} passed ({p:.0%}). The 95% range is roughly {max(0, mid - half):.0%} to {min(1, mid + half):.0%}. A second result inside that range is not a change."


def to_root():
    """The records live in .adlc/ at the repository root. Run from a sub-folder, read the same records: move to the
    nearest folder at or above this one that holds .adlc, or failing that .git. With neither, stay where we are."""
    start = os.getcwd()
    for marker in (".adlc", ".git"):
        d = start
        while True:
            if os.path.exists(os.path.join(d, marker)):
                os.chdir(d); return
            up = os.path.dirname(d)
            if up == d:
                break
            d = up


def main():
    to_root()
    p = Parser(description=__doc__.split("\n")[0]); sub = p.add_subparsers(dest="cmd", required=True, parser_class=Parser)
    sub.add_parser("init"); sub.add_parser("lock")
    s = sub.add_parser("check"); s.add_argument("--json", action="store_true")
    s = sub.add_parser("approve"); s.add_argument("--by", required=True)
    s = sub.add_parser("claim"); s.add_argument("--passed", type=int, required=True); s.add_argument("--of", type=int, required=True)
    a = p.parse_args()
    if a.cmd == "claim":
        line = claim(a.passed, a.of)
        if line is None: sys.exit("refused: --of is at least 1, and --passed is between 0 and --of")
        print(line); return 0
    if a.cmd == "init" or (a.cmd in ("approve", "lock") and os.path.exists(PATH)):
        hold(PATH)
    if a.cmd == "init":
        if os.path.exists(PATH): sys.exit(f"refused: {PATH} exists. A key is never overwritten")
        save({"name": "", "cases": [], "retired": [], "locked": [], "approval": {}}); print(f"wrote {PATH}"); return 0
    d, code = load()
    if d is None:
        if code == 3: print(f"no answer key at {PATH} - run 'evalset.py init'")
        return code
    g, notes, count = gaps(d)
    if a.cmd == "check":
        if a.json:
            print(json.dumps({"gaps": g, "notes": notes, "cases": len(d["cases"]), "sets": count, "digest": digest(d)}, indent=2))
        else:
            for x in g: print(f"GAP   {x}")
            for x in notes: print(f"note  {x}")
            print(f"{len(d['cases'])} cases: " + ", ".join(f"{count[s]} {s}" for s in SETS) + f". {len(g)} gap(s).")
        return 2 if g else 0
    if a.cmd == "approve":
        if not names_a_person(a.by): sys.exit("refused: --by must name the person who approved the expected results")
        other = [x for x in g if not x.startswith("approval:")]
        if other or not d["cases"]:
            for x in other: print(f"GAP   {x}", file=sys.stderr)
            sys.exit("refused: an empty key or a key with gaps is not approved. Close the gaps first")
        d["approval"] = {"by": a.by.strip(), "on": str(datetime.datetime.now(datetime.timezone.utc).date()), "digest": digest(d)}
        save(d); print(f"approved by {a.by.strip()}: {len(d['cases'])} cases, digest {d['approval']['digest'][:12]}"); return 0
    if a.cmd == "lock":
        good = {c["id"].strip() for c in d["retired"] if text(c.get("reason")) and names_a_person(c.get("by", ""))}
        bad = sorted({c["id"].strip() for c in d["retired"]} - good)
        if bad:                                     # a retirement nobody answers for does not take a case out of the lock
            print("refused: retired without a reason and a named person: " + ", ".join(bad) + ". Nothing was locked", file=sys.stderr); return 2
        now = sorted(({c["id"].strip() for c in d["cases"] if "regression" in c["sets"]} | set(d["locked"])) - good)
        d["locked"] = now; save(d); print(f"locked {len(now)} regression case(s). From here a case leaves only by a retirement with a reason and a name"); return 0


if __name__ == "__main__":
    sys.exit(main())
