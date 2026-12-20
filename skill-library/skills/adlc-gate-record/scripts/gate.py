#!/usr/bin/env python3
"""Gate state for .adlc/gates.json. Exit: 0 passed, 2 open, 3 missing, 4 unreadable, 1 usage.

Every `set` is appended to that gate's `history`, so an earlier decision is never overwritten.
"""
import argparse, datetime, json, os, re, sys

PATH = os.path.join(".adlc", "gates.json")
NOT_A_PERSON = {"tbd", "todo", "n/a", "na", "none", "agent", "ai", "claude", "auto", "automatic", "bot", "system", "unknown"}


def names_a_person(by):
    """False when every word of --by is a placeholder: 'TBD.', 'Agent (auto)', 'n/a'."""
    words = re.findall(r"[a-z/]+", by.lower())
    return bool(words) and not all(w in NOT_A_PERSON for w in words)


def load():
    if not os.path.exists(PATH):
        return None, 3
    try:
        with open(PATH, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or not isinstance(data.get("gates"), dict):
            raise ValueError("no 'gates' object")
        return data, 0
    except Exception as e:  # unreadable is its own answer, never "proceed"
        print(f"gate record unreadable: {e}", file=sys.stderr)
        return None, 4


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("set")
    s.add_argument("gate"); s.add_argument("--status", required=True, choices=["open", "passed"])
    s.add_argument("--by", required=True); s.add_argument("--evidence", required=True)
    s.add_argument("--blocking", type=int, default=0)
    c = sub.add_parser("check"); c.add_argument("gate")
    l = sub.add_parser("list"); l.add_argument("--open-only", action="store_true"); l.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    if a.cmd == "set":
        if a.status == "passed" and a.blocking != 0:
            sys.exit("refused: 'passed' with blocking findings outstanding")
        if not names_a_person(a.by):
            sys.exit("refused: --by must name the person who decided")
        data, code = load()
        if code == 4:
            sys.exit(4)
        data = data or {"gates": {}}
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
        entry = {"status": a.status, "by": a.by, "evidence": a.evidence, "blocking": a.blocking,
                 "date": now.date().isoformat(), "at": now.isoformat()}
        prev = data["gates"].get(a.gate) or {}
        earlier = prev.get("history") or ([{k: v for k, v in prev.items() if k != "history"}] if prev else [])
        data["gates"][a.gate] = {**entry, "history": earlier + [entry]}
        os.makedirs(".adlc", exist_ok=True)
        tmp = PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, sort_keys=True); f.write("\n")
        os.replace(tmp, PATH)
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
        if g.get("status") == "passed" and g.get("blocking", 1) == 0:
            print(f"{a.gate}: passed {g.get('date')} by {g.get('by')}"); return 0
        print(f"{a.gate}: OPEN (blocking {g.get('blocking')}) - stop. Evidence: {g.get('evidence')}"); return 2

    if code == 4:
        return 4
    gates = (data or {"gates": {}})["gates"]
    opened = [k for k, v in gates.items() if not (v.get("status") == "passed" and v.get("blocking", 1) == 0)]
    if not a.quiet:
        for k in sorted(gates):
            v = gates[k]
            if a.open_only and k not in opened:
                continue
            print(f"{k:18} {v.get('status'):7} blocking={v.get('blocking')} {v.get('date')} {v.get('by')}")
    return 2 if (a.open_only and opened) else 0


if __name__ == "__main__":
    sys.exit(main())
