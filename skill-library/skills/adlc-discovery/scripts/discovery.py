#!/usr/bin/env python3
"""The discovery record in .adlc/discovery.json: check it, sign it, and write its two outputs.

  discovery.py init [--name N]         write an empty record with the 28 questions and the 6 screen questions
  discovery.py check [--json]          exit 0 nothing stands in the way of a go, 2 gaps listed, 3 no record,
                                       4 record unreadable
  discovery.py playback --with "<person>" [--correction TEXT ...]
                                       record that the findings were read back, against today's key answers
  discovery.py sign --role sponsor|delivery|risk --by "<person>" --verdict go|fix|stop
  discovery.py status                  exit 0 a go signed by all three roles against the record as it is now,
                                       2 anything else (not signed, withdrawn, fix gaps, stop), 3, 4
  discovery.py render                  write .adlc/discovery/internal.md and client-outcome.md, marked DRAFT
                                       unless the verdict is signed against the record as it is now

A sign-off is stored with a fingerprint: a SHA-256 of the whole record apart from the sign-offs themselves.
When any answer changes, the fingerprint changes and earlier sign-offs no longer count. Nobody has to notice.
A fingerprint shows change, not who made it: it is a digest, not a signature.

Exit 1 is a refusal or a command that could not be understood; nothing was written. Any exit other than 0
means stop. The checker counts sources. It cannot tell whether two sources are independent, or whether an
answer is true, and it does not try: those are for the playback and the people who sign.
Run it from anywhere inside the repository: the records are read at its root.
"""
import argparse, atexit, datetime, hashlib, json, os, re, sys, time
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

PATH = os.path.join(".adlc", "discovery.json")

FORMAT = 1


def not_from_later(d):
    """A record written by a later version of this script is not read by guesswork: it is unreadable here."""
    v = d.get("version", FORMAT)
    if type(v) is not int or v > FORMAT:
        raise ValueError(f"it says format version {v!r}, and this script reads up to {FORMAT}. Update the skill; do not edit the number")
OUT = os.path.join(".adlc", "discovery")
GRADES = ("assumed", "said", "documented", "shown", "measured")
SEATS = ("decides", "pays", "does_the_work", "affected", "can_block")
ROLES = ("sponsor", "delivery", "risk")
VERDICTS = {"go": "go", "fix": "fix gaps", "stop": "stop"}
QUESTIONS = [
    ("O1", "Outcome", 1, "What result does the sponsor want, shown by which number, by when?"),
    ("O2", "Outcome", 1, "Who decides go or stop, by name?"),
    ("O3", "Outcome", 0, "What happens if nothing is done for a year?"),
    ("O4", "Outcome", 0, "What has been tried before, and why did it end?"),
    ("W1", "The work", 1, "How is the work done today, step by step, by the people who do it?"),
    ("W2", "The work", 1, "How many cases are there, how long does each take, and how often is the result wrong today?"),
    ("W3", "The work", 0, "Which cases are exceptions, how many are there, and who handles them?"),
    ("W4", "The work", 0, "Where does work wait longest?"),
    ("D1", "Data", 1, "Can we see a real sample of what the agent would read, this month?"),
    ("D2", "Data", 0, "Who owns the data, and what do contracts and consents allow?"),
    ("D3", "Data", 0, "How complete, current and consistent is it?"),
    ("D4", "Data", 0, "Where is the right answer recorded, so a result can be checked?"),
    ("S1", "Systems", 1, "What would the agent write, send or pay, and can each be undone?"),
    ("S2", "Systems", 0, "Which systems of record are involved, and who owns each?"),
    ("S3", "Systems", 0, "Is there a supported way in: an interface, a queue, a file drop?"),
    ("S4", "Systems", 0, "What is changing in these systems in the next eighteen months?"),
    ("R1", "Risk and rules", 1, "Is the use prohibited, or allowed only with duties, where it will run?"),
    ("R2", "Risk and rules", 1, "What is the worst wrong result, who is hurt, and how would anyone find out?"),
    ("R3", "Risk and rules", 0, "Which rules decide the work, and are they written, unwritten or disputed?"),
    ("R4", "Risk and rules", 0, "What personal, confidential or regulated data is touched?"),
    ("P1", "People", 1, "Who answers for a wrong result after go-live, by name?"),
    ("P2", "People", 0, "Whose job changes, and have they been told?"),
    ("P3", "People", 0, "Who will review the output, and do they have the time?"),
    ("P4", "People", 0, "Who can block this, and what would they need to see?"),
    ("M1", "Money", 1, "Who pays to run it each month after the project ends?"),
    ("M2", "Money", 0, "What does the work cost today, and what is at stake when it goes wrong?"),
    ("M3", "Money", 0, "What would a fix without AI cost, and what would it gain?"),
    ("M4", "Money", 0, "What does stopping cost, now and at each later point?"),
]
KEY = [q[0] for q in QUESTIONS if q[2]]
SCREEN = [
    ("SC1", "Is this a use the law forbids where it will run?"),
    ("SC2", "Does it make or shape a decision about a person's job, credit, insurance, education, benefits, health care or legal position?"),
    ("SC3", "Will people talk to it, or receive what it produces, without knowing a machine was involved?"),
    ("SC4", "Does it read or produce personal data, or data about health, belief, origin or other protected matters?"),
    ("SC5", "Is the work in a regulated sector, or does a regulator expect to be told?"),
    ("SC6", "Does a customer contract, a supplier's terms or your own policy restrict AI, or where data may be processed?"),
]
NOT_A_PERSON = {"tbd", "todo", "n/a", "na", "none", "agent", "ai", "claude", "auto", "automatic", "bot", "system", "unknown",
                "tbc", "pending", "the", "team", "nobody", "anyone", "someone", "everyone", "client", "customer", "vendor",
                "lead", "leads", "manager", "management", "owner", "owners", "qa", "qe", "devops", "ops", "oncall", "on", "call",
                "support", "admin", "engineering", "delivery", "product", "security", "risk", "compliance", "legal", "board",
                "committee", "approver", "approvers", "reviewer", "reviewers", "squad", "guild", "chapter", "pod", "group",
                "department", "dept", "office", "function", "architect", "architecture", "head", "of", "and", "sponsor",
                "business", "it", "to", "confirm", "be", "confirmed"}


def names_a_person(by):
    """False when every word is a placeholder or a role: 'TBC', 'the client', 'Risk team'. One other word passes."""
    words = re.findall(r"[^\W\d_]+", str(by).lower())
    return bool(words) and not all(w in NOT_A_PERSON for w in words)


def today():
    return datetime.datetime.now(datetime.timezone.utc).date()


def a_date(v):
    try:
        return datetime.date.fromisoformat(v) if isinstance(v, str) else None
    except ValueError:
        return None


def text(v):
    return v.strip() if isinstance(v, str) else ""


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means "gaps"
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def template(name):
    return {
        "name": name,
        "mandate": {"decision": "", "decider": "", "decide_on": "", "time_box": "", "access": "", "material": ""},
        "seats": [{"seat": s, "who": "", "heard": False, "why_not": ""} for s in SEATS],
        "screen": {"rule_set": "", "read_on": "",
                   "items": [{"id": i, "question": q, "answer": "", "duty": "", "owner": ""} for i, q in SCREEN]},
        "questions": [{"id": i, "area": a, "key": bool(k), "question": q, "status": "", "answer": "", "grade": "", "sources": [],
                       "owner": "", "due": "", "to_close": ""} for i, a, k, q in QUESTIONS],
        "assumptions": [],
        "options": [{"name": "Do nothing", "kind": "do_nothing", "gain": "", "build": "", "run": "", "stop": ""},
                    {"name": "Fix without AI", "kind": "no_ai", "gain": "", "build": "", "run": "", "stop": ""}],
        "measure": {"measure": "", "today": "", "method": "", "target": "", "date": "", "owner": "", "paired": ""},
        "playback": {},
        "next_decision": "",
        "stop": {"reason": "", "material": "", "by": "", "on": "", "reopen_if": ""},
        "signoffs": [],
    }


SHAPE = {"mandate": dict, "seats": list, "screen": dict, "questions": list, "assumptions": list, "options": list,
         "measure": dict, "playback": dict, "stop": dict, "signoffs": list}


def load():
    if not os.path.exists(PATH):
        return None, 3
    try:
        with open(PATH, encoding="utf-8") as f:
            d = json.load(f)
        if not isinstance(d, dict):
            raise ValueError("the record is not an object")
        not_from_later(d)
        for k, t in SHAPE.items():
            d.setdefault(k, t())
            if not isinstance(d[k], t):
                raise ValueError(f"'{k}' is not in the expected shape")
        d["screen"].setdefault("items", [])
        for k in ("seats", "questions", "assumptions", "options", "signoffs"):
            if not all(isinstance(x, dict) for x in d[k]):
                raise ValueError(f"an entry in '{k}' is not an object")
        if not isinstance(d["screen"]["items"], list) or not all(isinstance(x, dict) for x in d["screen"]["items"]):
            raise ValueError("'screen.items' is not in the expected shape")
        for q in d["questions"]:
            q.setdefault("sources", [])
            if not isinstance(q["sources"], list) or not isinstance(q.get("id"), str):
                raise ValueError("a question has no id, or its sources are not a list")
        ids = [q["id"] for q in d["questions"]]
        if len(ids) != len(set(ids)):
            raise ValueError("two questions share an id")
        return d, 0
    except Exception as e:  # unreadable is its own answer, never "proceed"
        print(f"discovery record unreadable: {e}", file=sys.stderr)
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


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def fingerprint(d):
    return digest({k: v for k, v in d.items() if k not in ("signoffs", "version")})   # the format number is not something a person signed


def key_answers(d):
    return digest([[q["id"], text(q.get("status")), text(q.get("answer")), text(q.get("grade")), [text(s) for s in q["sources"]]]
                   for q in d["questions"] if q["id"] in KEY])


def sources(q):
    return [s for s in (text(x) for x in q["sources"]) if s]


def gaps(d):
    """Everything that stands in the way of a go. Returns (gaps, notes, coverage)."""
    g, notes, loose = [], [], []
    def L(msg):                                    # a gap nobody owns: it stands in the way of "fix gaps" too
        g.append(msg); loose.append(msg)
    m = d["mandate"]
    if not text(m.get("decision")): g.append("mandate: the decision this discovery serves is not written")
    if not names_a_person(m.get("decider", "")): g.append("mandate: the decider is not a named person")
    if not a_date(m.get("decide_on")): g.append("mandate: no decision date (YYYY-MM-DD)")
    if not text(m.get("material")): g.append("mandate: nothing says what happens to the client's material")
    seats = {text(s.get("seat")): s for s in d["seats"]}
    for name in SEATS:
        s = seats.get(name)
        if s is None:
            g.append(f"seat '{name}': no entry"); continue
        if s.get("heard") is True:
            if not names_a_person(s.get("who", "")): g.append(f"seat '{name}': marked heard, with no named person")
        elif name in ("decides", "does_the_work"):
            g.append(f"seat '{name}': nobody was heard. This seat cannot be left empty")
        elif not text(s.get("why_not")):
            L(f"seat '{name}': nobody was heard and 'why_not' is blank")
        else:
            notes.append(f"seat '{name}' is an empty chair: {text(s.get('why_not'))}")
    sc = d["screen"]; items = {text(i.get("id")): i for i in sc["items"]}
    if not text(sc.get("rule_set")) or not a_date(sc.get("read_on")):
        g.append("screen: 'rule_set' and 'read_on' say which rules were read and when. One is missing")
    prohibited = False
    for sid, _ in SCREEN:
        i = items.get(sid); ans = text(i.get("answer")) if i else ""
        if ans == "prohibited":
            prohibited = True; g.append(f"screen {sid}: prohibited. The only verdict this record supports is stop")
        elif ans == "duty":
            if not text(i.get("duty")) or not names_a_person(i.get("owner", "")):
                g.append(f"screen {sid}: a duty needs its text and a named owner")
        elif ans != "no":
            g.append(f"screen {sid}: not answered (no | duty | prohibited)")
    present = {q["id"]: q for q in d["questions"]}
    for k in KEY:
        if k not in present: g.append(f"{k}: a key question has been removed from the record")
    strong = 0
    for q in d["questions"]:
        qid, key, st = q["id"], q["id"] in KEY, text(q.get("status"))
        if st == "answered":
            grade, src = text(q.get("grade")), sources(q)
            if not text(q.get("answer")) or grade not in GRADES or not src:
                L(f"{qid}: answered, but the answer, the grade or the source is missing"); continue
            if key and grade == "assumed":
                g.append(f"{qid}: a key question rests on an assumption")
            elif key and grade in ("said", "documented") and len(src) < 2:
                g.append(f"{qid}: a key question rests on one {'person' if grade == 'said' else 'document'}. Show it, measure it, or add a second source")
            elif key and grade in ("said", "documented"):
                notes.append(f"{qid}: closed on {len(src)} sources graded '{grade}'. Check that neither learned it from the other")
            elif key:
                strong += 1
            elif grade == "assumed":
                notes.append(f"{qid}: answered on an assumption")
        elif st == "open":
            due = a_date(q.get("due"))
            if not names_a_person(q.get("owner", "")) or not due or not text(q.get("to_close")):
                L(f"{qid}: open, without a named owner, a date and what will close it")
            elif due < today():
                L(f"{qid}: open and past its date ({due})")
            elif key:
                g.append(f"{qid}: a key question is open (owner {text(q.get('owner'))}, due {due})")
            else:
                notes.append(f"{qid}: open (owner {text(q.get('owner'))}, due {due})")
        elif st == "not_applicable" and not key and text(q.get("answer")):
            notes.append(f"{qid}: marked not applicable: {text(q.get('answer'))}")
        elif st == "not_applicable":
            g.append(f"{qid}: " + ("a key question cannot be marked not applicable. Answer it" if key else "not applicable, with no reason in 'answer'"))
        else:
            L(f"{qid}: blank. A question ends answered with a source, or open with an owner and a date")
    for n, a in enumerate(d["assumptions"], 1):
        label = f"assumption {n} ({text(a.get('text'))[:40] or 'no text'})"
        if a.get("decides") is not True or text(a.get("evidence")) in ("documented", "shown", "measured"):
            continue
        res = text(a.get("result"))
        tested = all(text(a.get(k)) for k in ("test", "passes_if", "stop_line"))
        owned = names_a_person(a.get("owner", "")) and a_date(a.get("due"))
        if res == "passed" and tested: continue
        if res == "failed": g.append(f"{label}: the test reached its stop line")
        elif tested and res in ("", "not_run"): g.append(f"{label}: the test has not been run. Not run is not a pass")
        elif not tested and not owned: L(f"{label}: decides go or stop, on weak evidence, with no test and no owner")
        else: g.append(f"{label}: still open (owner {text(a.get('owner'))}, due {text(a.get('due'))})")
    kinds = [text(o.get("kind")) for o in d["options"] if text(o.get("name"))]
    if len(kinds) < 3: g.append(f"options: {len(kinds)} listed. A decision compares at least three")
    if "do_nothing" not in kinds: g.append("options: 'do nothing' is not on the list")
    if "no_ai" not in kinds: g.append("options: no option without AI is on the list")
    ms = d["measure"]
    missing = [k for k in ("measure", "today", "method", "target", "date", "paired") if not text(ms.get(k))]
    if not names_a_person(ms.get("owner", "")): missing.append("owner (a named person)")
    if missing: g.append("success measure: missing " + ", ".join(missing))
    pb = d["playback"]
    if not names_a_person(pb.get("with", "")) or not a_date(pb.get("date")):
        g.append("playback: the findings have not been read back to a named person")
    elif pb.get("key_answers") != key_answers(d):
        g.append("playback: answers to key questions changed after the playback. Read the changes back")
    return g, notes, {"key": len(KEY), "strong": strong, "prohibited": prohibited, "loose": loose}


def standing(d):
    """Sign-offs that still count: the latest for each role, if made against the record as it is now."""
    fp, latest = fingerprint(d), {}
    for s in d["signoffs"]:
        if text(s.get("role")) in ROLES:
            latest[s["role"]] = s
    live = {r: s for r, s in latest.items() if s.get("fingerprint") == fp and text(s.get("verdict")) in VERDICTS}
    withdrawn = sorted(r for r in latest if r not in live)
    verdicts = {s["verdict"] for s in live.values()}
    decided = verdicts.pop() if len(live) == len(ROLES) and len(verdicts) == 1 else None
    return fp, live, withdrawn, decided


def cmd_check(d, a):
    g, notes, cov = gaps(d)
    fp, live, withdrawn, decided = standing(d)
    if a.json:
        print(json.dumps({"gaps": g, "notes": notes, "key_questions": cov["key"], "key_on_shown_or_measured": cov["strong"],
                          "fingerprint": fp, "verdict": decided, "signed": sorted(live), "withdrawn": withdrawn}, indent=2))
    else:
        for x in g: print(f"GAP   {x}")
        for x in notes: print(f"note  {x}")
        print(f"key-question coverage: {cov['strong']} of {cov['key']} on shown or measured evidence")
        print(f"{len(g)} gap(s). " + ("Nothing stands in the way of a go." if not g else "The verdicts this record supports: fix gaps, or stop."))
    return 2 if g else 0


def cmd_playback(d, a):
    if not names_a_person(a.with_):
        sys.exit("refused: --with must name the person the findings were read back to")
    d["playback"] = {"with": a.with_.strip(), "date": str(today()), "corrections": [c for c in (a.correction or []) if c.strip()],
                     "key_answers": key_answers(d)}
    save(d); print(f"playback recorded with {a.with_.strip()}, {today()}. Sign-offs made before it no longer count."); return 0


def cmd_sign(d, a):
    if not names_a_person(a.by):
        sys.exit("refused: --by must name the person who signs. A role, a team or a placeholder cannot sign")
    g, _, cov = gaps(d)
    fp, live, _, _ = standing(d)
    for r, s in live.items():
        if r != a.role and text(s.get("by")).lower() == a.by.strip().lower():
            sys.exit(f"refused: {a.by.strip()} has already signed as {r}. Three roles are three people")
        if r != a.role and s["verdict"] != a.verdict:
            sys.exit(f"refused: {text(s.get('by'))} signed '{VERDICTS[s['verdict']]}' as {r}. The three signatures carry one verdict")
    if a.verdict == "go" and g:
        for x in g: print(f"GAP   {x}", file=sys.stderr)
        sys.exit(f"refused: {len(g)} gap(s) stand in the way of a go. The verdict available is fix gaps, or stop")
    if a.verdict == "fix":
        if cov["prohibited"]: sys.exit("refused: a screen answer is 'prohibited'. The only verdict is stop")
        if not g: sys.exit("refused: there is no gap to fix. This record supports a go, or a stop")
        if cov["loose"]:
            for x in cov["loose"]: print(f"GAP   {x}", file=sys.stderr)
            sys.exit("refused: 'fix gaps' needs every gap owned and dated. These are not")
        nd = a_date(d.get("next_decision"))
        if not nd or nd < today(): sys.exit("refused: 'fix gaps' needs 'next_decision', a date still to come")
    if a.verdict == "stop":
        st = d["stop"]
        if not text(st.get("reason")) or not text(st.get("reopen_if")):
            sys.exit("refused: a stop records its reason and what would reopen the question ('stop.reason', 'stop.reopen_if')")
        if text(st.get("material")) not in ("returned", "deleted", "retained") or not names_a_person(st.get("by", "")) or not a_date(st.get("on")):
            sys.exit("refused: a stop says what happens to the client's material: 'stop.material' returned|deleted|retained, by whom and on what date")
    d["signoffs"].append({"role": a.role, "by": a.by.strip(), "verdict": a.verdict, "date": str(today()), "fingerprint": fp})
    save(d)
    _, live, _, decided = standing(d)
    print(f"signed: {a.role}, {a.by.strip()}, '{VERDICTS[a.verdict]}', against {fp[:12]}")
    print(f"verdict: {VERDICTS[decided]}" if decided else f"{len(live)} of {len(ROLES)} signatures stand. Still to sign: {', '.join(r for r in ROLES if r not in live)}")
    return 0


def cmd_status(d, a):
    fp, live, withdrawn, decided = standing(d)
    print(f"fingerprint {fp[:12]}")
    for r in withdrawn: print(f"withdrawn: the {r} sign-off was made against an earlier version of this record")
    if decided:
        print(f"verdict: {VERDICTS[decided]}, signed by " + ", ".join(f"{text(live[r].get('by'))} ({r})" for r in ROLES))
        return 0 if decided == "go" else 2
    print(f"no verdict: {len(live)} of {len(ROLES)} signatures stand against this record. Outputs are DRAFT"); return 2


def cmd_render(d, a):
    fp, live, withdrawn, decided = standing(d)
    g, notes, cov = gaps(d)
    draft = "" if decided else "> **DRAFT** - not signed against the record as it is now. Do not act on it.\n\n"
    name = text(d.get("name")) or "this work"
    qs = d["questions"]
    def line(q):
        st = text(q.get("status"))
        if st == "answered": return f"- **{q['id']}**{' (key)' if q['id'] in KEY else ''} {text(q.get('answer'))} _[{text(q.get('grade'))}: {'; '.join(sources(q))}]_"
        if st == "open": return f"- **{q['id']}**{' (key)' if q['id'] in KEY else ''} OPEN - {text(q.get('owner'))}, due {text(q.get('due'))}: {text(q.get('to_close'))}"
        return f"- **{q['id']}** {st or 'blank'} {text(q.get('answer'))}".rstrip()
    verdict = f"**{VERDICTS[decided].capitalize()}**, signed by " + ", ".join(f"{text(live[r].get('by'))} ({r}, {text(live[r].get('date'))})" for r in ROLES) if decided else "No verdict yet."
    head = f"Fingerprint `{fp[:12]}` · key-question coverage {cov['strong']} of {cov['key']} on shown or measured evidence\n"
    internal = [f"# Discovery record: {name}\n", draft + head, f"## Verdict\n\n{verdict}\n"]
    if g: internal.append("## Gaps\n\n" + "\n".join(f"- {x}" for x in g) + "\n")
    internal.append("## Mandate\n\n" + "\n".join(f"- {k}: {text(v)}" for k, v in d["mandate"].items()) + "\n")
    internal.append("## Seats\n\n" + "\n".join(f"- {text(s.get('seat'))}: {text(s.get('who')) or '-'}" + ("" if s.get("heard") is True else f" (not heard: {text(s.get('why_not')) or 'no reason given'})") for s in d["seats"]) + "\n")
    internal.append(f"## Intake screen\n\nRules read: {text(d['screen'].get('rule_set'))}, on {text(d['screen'].get('read_on'))}\n\n" + "\n".join(
        f"- {text(i.get('id'))}: {text(i.get('answer')) or 'blank'}" + (f" - {text(i.get('duty'))} (owner {text(i.get('owner'))})" if text(i.get('answer')) == 'duty' else "") for i in d["screen"]["items"]) + "\n")
    internal.append("## Questions\n\n" + "\n".join(line(q) for q in qs) + "\n")
    if d["assumptions"]:
        internal.append("## Assumptions\n\n" + "\n".join(f"- {text(x.get('text'))} [{text(x.get('evidence')) or 'no evidence'}] test: {text(x.get('test')) or '-'}; passes if: {text(x.get('passes_if')) or '-'}; stop line: {text(x.get('stop_line')) or '-'}; result: {text(x.get('result')) or 'not run'}" for x in d["assumptions"]) + "\n")
    internal.append("## Options\n\n" + "\n".join(f"- {text(o.get('name'))}: gain {text(o.get('gain')) or '-'}; build {text(o.get('build')) or '-'}; run {text(o.get('run')) or '-'}; to stop {text(o.get('stop')) or '-'}" for o in d["options"]) + "\n")
    internal.append("## Success measure\n\n" + "\n".join(f"- {k}: {text(v)}" for k, v in d["measure"].items()) + "\n")
    if notes: internal.append("## Notes\n\n" + "\n".join(f"- {x}" for x in notes) + "\n")
    answered_key = [q for q in qs if q["id"] in KEY and text(q.get("status")) == "answered"]
    still_open = [q for q in qs if text(q.get("status")) == "open"]
    client = [f"# Discovery outcome: {name}\n", draft, f"## What was asked\n\n{text(d['mandate'].get('decision')) or '[not written]'}\n",
              "## What we found\n\n" + ("\n".join(f"- {text(q.get('answer'))} _(how we know: {text(q.get('grade'))})_" for q in answered_key) or "- Nothing is closed yet.") + "\n",
              f"## The decision\n\n{verdict}" + (f" Reason: {text(d['stop'].get('reason'))}" if decided == "stop" else "") + "\n",
              "## Still open\n\n" + ("\n".join(f"- {text(q.get('question'))} - {text(q.get('owner'))}, by {text(q.get('due'))}" for q in still_open) or "- Nothing.") + "\n"]
    if decided == "stop":
        st = d["stop"]; client.append(f"## Your material\n\n{text(st.get('material')).capitalize()} by {text(st.get('by'))} on {text(st.get('on'))}. This question reopens if: {text(st.get('reopen_if'))}\n")
    try:
        os.makedirs(OUT, exist_ok=True)
        for fn, parts in (("internal.md", internal), ("client-outcome.md", client)):
            with open(os.path.join(OUT, fn), "w", encoding="utf-8") as f:
                f.write("\n".join(parts) + (("\n" + draft.strip() + "\n") if draft else ""))
    except OSError as e:
        sys.exit(f"refused: cannot write under {OUT}: {e}")
    print(f"wrote {OUT}/internal.md and {OUT}/client-outcome.md" + (" - both marked DRAFT" if draft else f" - verdict: {VERDICTS[decided]}")); return 0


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
    s = sub.add_parser("init"); s.add_argument("--name", default="")
    s = sub.add_parser("check"); s.add_argument("--json", action="store_true")
    s = sub.add_parser("playback"); s.add_argument("--with", dest="with_", required=True); s.add_argument("--correction", action="append")
    s = sub.add_parser("sign"); s.add_argument("--role", required=True, choices=ROLES); s.add_argument("--by", required=True)
    s.add_argument("--verdict", required=True, choices=list(VERDICTS))
    sub.add_parser("status"); sub.add_parser("render")
    a = p.parse_args()
    if a.cmd == "init" or (a.cmd in ("playback", "sign") and os.path.exists(PATH)):
        hold(PATH)
    if a.cmd == "init":
        if os.path.exists(PATH):
            sys.exit(f"refused: {PATH} exists. A record is never overwritten")
        save(template(a.name.strip())); print(f"wrote {PATH}: {len(QUESTIONS)} questions ({len(KEY)} key), {len(SCREEN)} screen questions"); return 0
    d, code = load()
    if d is None:
        if code == 3: print(f"no discovery record at {PATH} - run 'discovery.py init'")
        return code
    return {"check": cmd_check, "playback": cmd_playback, "sign": cmd_sign, "status": cmd_status, "render": cmd_render}[a.cmd](d, a)


if __name__ == "__main__":
    sys.exit(main())
