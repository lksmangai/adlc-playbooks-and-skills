#!/usr/bin/env python3
"""Gate state for .adlc/gates.json.

  gate.py set <gate> --status open|passed --by "<person>" --evidence <path or link> [--blocking N]
  gate.py waive <gate> --by "<person>" --reason R --measure M --until YYYY-MM-DD
  gate.py check <gate>                 exit 0 passed (or waived and not expired), 2 open, 3 not reviewed,
                                       4 record unreadable
  gate.py list [--open-only] [--require-record] [--quiet | --json]
                                       with --open-only: exit 2 when any gate is open. With --require-record:
                                       exit 3 when there is no record or it holds no gate (use both in a hook)
  gate.py verify [<gate>]              exit 0 evidence files unchanged since each decision, 2 changed or missing

A waiver is the one way round an open gate, and it is a record: who, why, the compensating measure and the
date it ends. After that date the gate reads as open again. A gate listed in .adlc/no-waiver (one name per
line) cannot be waived. `set` stores a SHA-256 of the evidence when it is a file, so `verify` can tell whether
the evidence was edited after the decision. That is a digest, not a signature: it shows change, not who.

Exit 1 is a refusal or a command that could not be understood; nothing was written. Any exit other than 0
means stop. Every `set` is appended to that gate's `history`, so an earlier decision is never overwritten.
A record with an entry that is not in the expected shape is unreadable as a whole (4): one bad entry is a
reason to distrust the file, not to skip the entry. An entry that is readable but names no person and date, or
a waiver with no reason, measure or readable end date, is read as open (2): nobody can be asked about it.
`set` and `waive` hold .adlc/gates.json.lock while they work, so two at once are both recorded.
Run it from anywhere inside the repository: the records are read at its root.
"""
import argparse, atexit, datetime, json, os, re, sys, hashlib, time
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

PATH = os.path.join(".adlc", "gates.json")

FORMAT = 1


def not_from_later(d):
    """A record written by a later version of this script is not read by guesswork: it is unreadable here."""
    v = d.get("version", FORMAT)
    if type(v) is not int or v > FORMAT:
        raise ValueError(f"it says format version {v!r}, and this script reads up to {FORMAT}. Update the skill; do not edit the number")
NOT_A_PERSON = {"tbd", "todo", "n/a", "na", "none", "agent", "ai", "claude", "auto", "automatic", "bot", "system", "unknown",
                "assistant", "copilot", "codex", "gemini", "gpt", "llm", "model", "x", "xx", "xxx", "me", "self", "user", "name",
                "tbc", "pending", "the", "team", "nobody", "anyone", "someone", "everyone",
                # a role or a group can be asked nothing: a decision names the person who holds the role
                "lead", "leads", "manager", "management", "owner", "owners", "qa", "qe", "devops", "ops", "oncall", "on", "call",
                "support", "admin", "engineering", "delivery", "product", "security", "risk", "compliance", "legal", "board",
                "committee", "approver", "approvers", "reviewer", "reviewers", "squad", "guild", "chapter", "pod", "group",
                "department", "dept", "office", "function", "lead/manager", "architect", "architecture", "head", "of", "and"}


def names_a_person(by):
    """False when every word of --by is a placeholder or a role: 'TBD.', 'Agent (auto)', 'Team Lead', 'QA'.

    'R. Iyer (risk owner)' and 'Agent Smith' pass: one word that is not on the list is taken as a name. This
    refuses placeholders and roles; it cannot tell a real name from a plausible one, and does not try."""
    words = re.findall(r"[^\W\d_]+(?:/[^\W\d_]+)*", by.lower())   # letters in any script, so a name need not be Latin
    return bool(words) and not all(w in NOT_A_PERSON for w in words)


def today():
    return datetime.datetime.now(datetime.timezone.utc).date()


def said(g, *fields):
    """A decision somebody can be asked about: each field is words, not a blank, a number or nothing."""
    return all(isinstance(g.get(f), str) and g[f].strip() for f in fields)


def waiver_live(g):
    try:                                           # a waiver with no person, reason, measure or readable end date is not a waiver
        return (g.get("status") == "waived" and said(g, "by", "reason", "measure", "until")
                and datetime.date.fromisoformat(g["until"]) >= today())
    except ValueError:
        return False


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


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


def save(data):
    try:
        os.makedirs(".adlc", exist_ok=True)
        tmp = PATH + ".tmp"
        data["version"] = FORMAT
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, sort_keys=True); f.write("\n")
        os.replace(tmp, PATH)
    except OSError as e:
        sys.exit(f"refused: cannot write {PATH}: {e}")


def is_passed(g):
    return g.get("status") == "passed" and type(g.get("blocking")) is int and g["blocking"] == 0 and said(g, "by", "date")


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means "open"
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def load():
    if not os.path.exists(PATH):
        return None, 3
    try:
        with open(PATH, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or not isinstance(data.get("gates"), dict):
            raise ValueError("no 'gates' object")
        not_from_later(data)
        for k, v in data["gates"].items():
            if not isinstance(v, dict) or not isinstance(v.get("history", []), list) or not all(isinstance(h, dict) for h in v.get("history", [])):
                raise ValueError(f"the entry for gate {k!r} is not in the expected shape")
        return data, 0
    except Exception as e:  # unreadable is its own answer, never "proceed"
        print(f"gate record unreadable: {e}", file=sys.stderr)
        return None, 4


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
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("set")
    s.add_argument("gate"); s.add_argument("--status", required=True, choices=["open", "passed"])
    s.add_argument("--by", required=True); s.add_argument("--evidence", required=True)
    s.add_argument("--blocking", type=int, default=0)
    c = sub.add_parser("check"); c.add_argument("gate")
    l = sub.add_parser("list"); l.add_argument("--open-only", action="store_true"); l.add_argument("--quiet", action="store_true"); l.add_argument("--require-record", action="store_true"); l.add_argument("--json", action="store_true")
    w = sub.add_parser("waive"); w.add_argument("gate"); w.add_argument("--by", required=True); w.add_argument("--reason", required=True)
    w.add_argument("--measure", required=True); w.add_argument("--until", required=True)
    v = sub.add_parser("verify"); v.add_argument("gate", nargs="?")
    a = ap.parse_args()

    if a.cmd == "waive":
        if not names_a_person(a.by):
            sys.exit("refused: --by must name the person who accepts the risk")
        if not (a.gate.strip() and a.reason.strip() and a.measure.strip()):
            sys.exit("refused: the gate, --reason and --measure (what reduces the risk meanwhile) cannot be empty")
        try:
            until = datetime.date.fromisoformat(a.until)
        except ValueError:
            sys.exit("refused: --until is a date, YYYY-MM-DD")
        if until < today():
            sys.exit("refused: --until is already past; a waiver ends on a date still to come")
        try:
            with open(os.path.join(".adlc", "no-waiver"), encoding="utf-8") as f:
                barred = {l.strip() for l in f if l.strip() and not l.strip().startswith("#")}
        except FileNotFoundError:
            barred = set()
        except (OSError, UnicodeDecodeError) as e:
            sys.exit(f"refused: .adlc/no-waiver cannot be read ({e}), so no gate can be shown to be waivable")
        if a.gate in barred:
            sys.exit(f"refused: {a.gate} is listed in .adlc/no-waiver; it is decided, never waived")
        hold(PATH)
        data, code = load()
        if code == 4:
            sys.exit(4)
        data = data or {"gates": {}}
        prev = data["gates"].get(a.gate) or {}
        if prev and is_passed(prev):
            sys.exit(f"refused: {a.gate} has passed; there is nothing to waive")
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
        entry = {"status": "waived", "by": a.by, "reason": " ".join(a.reason.split()), "measure": " ".join(a.measure.split()),
                 "until": until.isoformat(), "blocking": prev.get("blocking", 1), "evidence": prev.get("evidence", ""),
                 "date": now.date().isoformat(), "at": now.isoformat()}
        if prev.get("evidence_sha256"):
            entry["evidence_sha256"] = prev["evidence_sha256"]
        earlier = prev.get("history") or ([{k: x for k, x in prev.items() if k != "history"}] if prev else [])
        data["gates"][a.gate] = {**entry, "history": earlier + [entry]}
        save(data)
        print(f"{a.gate}: WAIVED until {entry['until']} by {a.by} - {entry['reason']} (meanwhile: {entry['measure']})")
        return 0

    if a.cmd == "verify":
        data, code = load()
        if code:
            print("no gate record" if code == 3 else "gate record unreadable"); return code
        bad = seen = 0
        for k in sorted(data["gates"]):
            g = data["gates"][k]
            if (a.gate and k != a.gate) or not g.get("evidence_sha256"):
                continue
            seen += 1
            try:
                same = digest(g.get("evidence", "")) == g["evidence_sha256"]
            except OSError:
                same = None
            bad += same is not True
            print(f"{k:18} {g.get('evidence')}: " + ("unchanged since the decision" if same else "MISSING" if same is None else "CHANGED since the decision"))
        if a.gate and a.gate not in data["gates"]:
            print(f"{a.gate}: not reviewed"); return 3
        if not seen:
            print("no gate has a file as its evidence, so there is nothing to compare")
        return 2 if bad else 0

    if a.cmd == "set":
        if a.status == "passed" and a.blocking != 0:
            sys.exit("refused: 'passed' with blocking findings outstanding")
        if not names_a_person(a.by):
            sys.exit("refused: --by must name the person who decided (a personal name, not a role, a team or the agent)")
        if not a.gate.strip() or not a.evidence.strip():
            sys.exit("refused: the gate and --evidence cannot be empty")
        if a.blocking < 0:
            sys.exit("refused: --blocking is a count and cannot be negative")
        hold(PATH)
        data, code = load()
        if code == 4:
            sys.exit(4)
        data = data or {"gates": {}}
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
        entry = {"status": a.status, "by": a.by, "evidence": a.evidence, "blocking": a.blocking,
                 "date": now.date().isoformat(), "at": now.isoformat()}
        if a.status == "passed" and "://" not in a.evidence and not os.path.isfile(a.evidence) and re.search(r"[/\\]|\.\w{1,5}$", a.evidence.strip()):
            sys.exit(f"refused: the evidence {a.evidence} is written as a file and is not there. Give the path from the repository root, a link, or a record id")
        if os.path.isfile(a.evidence):
            try:
                entry["evidence_sha256"] = digest(a.evidence)
            except OSError as e:
                sys.exit(f"refused: the evidence file {a.evidence} cannot be read: {e}")
        prev = data["gates"].get(a.gate) or {}
        earlier = prev.get("history") or ([{k: v for k, v in prev.items() if k != "history"}] if prev else [])
        data["gates"][a.gate] = {**entry, "history": earlier + [entry]}
        save(data)
        print(f"{a.gate}: {a.status} (blocking {a.blocking}) by {a.by}")
        return 0

    data, code = load()
    if a.cmd == "check":
        if code:
            print(f"{a.gate}: {'not reviewed (no gate record)' if code == 3 else 'gate record unreadable'} - stop")
            return code
        g = data["gates"].get(a.gate)
        if g is None:
            print(f"{a.gate}: not reviewed - stop"); return 3
        if is_passed(g):
            print(f"{a.gate}: passed {g.get('date')} by {g.get('by')}"); return 0
        if waiver_live(g):
            print(f"{a.gate}: WAIVED until {g.get('until')} by {g.get('by')} - {g.get('reason')} (meanwhile: {g.get('measure')}). "
                  "Proceed, and say so in the report"); return 0
        if g.get("status") == "waived":
            print(f"{a.gate}: OPEN - the waiver by {g.get('by')} ended {g.get('until')} - stop"); return 2
        print(f"{a.gate}: OPEN (blocking {g.get('blocking')}) - stop. Evidence: {g.get('evidence')}"); return 2

    if code == 4:
        return 4
    gates = (data or {"gates": {}})["gates"]
    if a.require_record and not gates:
        print("no gate has been recorded: missing means not reviewed", file=sys.stderr); return 3
    opened = [k for k, v in gates.items() if not is_passed(v) and not waiver_live(v)]
    if a.json:
        rows = []
        for k in sorted(gates):
            v = gates[k]; hist = [h for h in v.get("history", []) if isinstance(h, dict)]
            rows.append({"gate": k, "status": v.get("status"), "open": k in opened, "blocking": v.get("blocking"), "by": v.get("by"),
                         "date": v.get("date"), "until": v.get("until"), "waiver_live": waiver_live(v),
                         "waivers": sum(h.get("status") == "waived" for h in hist),
                         "reopened": sum(a_.get("status") == "passed" and b_.get("status") == "open" for a_, b_ in zip(hist, hist[1:])),
                         "decisions": len(hist)})
        rows = [r for r in rows if r["open"]] if a.open_only else rows
        print(json.dumps(rows, indent=2))
    elif not a.quiet:
        for k in sorted(gates):
            v = gates[k]
            if a.open_only and k not in opened:
                continue
            print(f"{k:18} {str(v.get('status')):7} blocking={v.get('blocking')} {v.get('date')} {v.get('by')}"
                  + (f"  until {v.get('until')}" + ("" if waiver_live(v) else " (ended)") if v.get("status") == "waived" else ""))
    return 2 if (a.open_only and opened) else 0


if __name__ == "__main__":
    sys.exit(main())
