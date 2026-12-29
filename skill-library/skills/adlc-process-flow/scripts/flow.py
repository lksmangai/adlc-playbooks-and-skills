#!/usr/bin/env python3
"""Check a process-flow description and write it as a Mermaid flowchart.

  flow.py flow.json [-o flow.mmd]        exit 0 clean, 2 when a check fails (the chart is still written)
                                       or the file cannot be read (nothing is written),
                                       1 the command could not be understood

flow.json:
{"title": "Renewal intake", "tracks": ["Email", "Portal"], "agents": ["Intake agent"],
 "steps": [{"id": "a1", "track": "Email", "kind": "source",   "text": "Renewal email arrives"},
           {"id": "a2", "track": "Email", "kind": "agent",    "text": "Extract the reference", "owner": "Intake agent", "can_fail": true},
           {"id": "a3", "track": "Email", "kind": "decision", "text": "Reference matches an account?"},
           {"id": "a4", "track": "Email", "kind": "system",   "text": "Open the renewal", "owner": "Policy system"},
           {"id": "x1", "track": "Email", "kind": "exception", "text": "Review queue"}],
 "edges": [["a1", "a2"], ["a2", "a3"], ["a3", "a4", {"label": "Yes"}], ["a3", "x1", {"label": "No", "type": "exception"}]],
 "exceptions": [{"from": "a2", "route": "Unreadable email goes to the review queue"}]}
kind: source | agent | system | person | decision | document | exception | hub.  edge type: flow | handoff | exception.
Step ids and track names are yours; the chart is written with ids of its own, so any name is safe to draw.
"""
import argparse, json, sys
for _s in (sys.stdout, sys.stderr):                 # piped output on Windows is not UTF-8 unless asked: a name in another script must not crash
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="backslashreplace")

KINDS = {"source", "agent", "system", "person", "decision", "document", "exception", "hub"}
SHAPE = {"decision": ("{{", "}}"), "document": ("[/", "/]"), "hub": ("((", "))"), "source": ("([", "])")}
STYLE = {"source": "fill:#FBEFD5,stroke:#9A6B1C", "agent": "fill:#FFFFFF,stroke:#3B4A9C", "system": "fill:#DDEFEA,stroke:#1F6F6A",
         "person": "fill:#E3F1DE,stroke:#3C7A3A", "decision": "fill:#FAF3DC,stroke:#8A7A2E", "document": "fill:#E9ECF1,stroke:#56627A",
         "exception": "fill:#F9E0DE,stroke:#B03A2E", "hub": "fill:#ECE8F8,stroke:#5B4BA8"}


class Parser(argparse.ArgumentParser):
    def error(self, message):                      # argparse would exit 2, which here means a finding
        self.print_usage(sys.stderr); print(f"error: {message}", file=sys.stderr); sys.exit(1)


def main():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("flow"); ap.add_argument("-o", "--out", default="flow.mmd")
    a = ap.parse_args()
    f = json.load(open(a.flow, encoding="utf-8"))
    steps = {s["id"]: s for s in f["steps"]}
    edges = [(e[0], e[1], e[2] if len(e) > 2 else {}) for e in f["edges"]]
    P = []
    if len(steps) != len(f["steps"]): P.append("duplicate step id")
    for s in f["steps"]:
        if s.get("kind") not in KINDS: P.append(f"{s['id']}: unknown kind {s.get('kind')!r}")
        if s.get("track") and s["track"] not in f.get("tracks", []): P.append(f"{s['id']}: track {s['track']!r} is not declared")
        if s.get("kind") == "agent":
            if not s.get("owner"): P.append(f"{s['id']}: an agent step names no agent")
            elif s["owner"] not in f.get("agents", []): P.append(f"{s['id']}: agent {s['owner']!r} is not in the agent list")
        if s.get("kind") in ("person", "system") and not s.get("owner"): P.append(f"{s['id']}: names no owner")
    for x, y, o in edges:
        for n in (x, y):
            if n not in steps: P.append(f"edge {x}->{y}: unknown step {n}")
        if o.get("type", "flow") not in ("flow", "handoff", "exception"):
            P.append(f"edge {x}->{y}: unknown line kind {o.get('type')!r}; there are three: flow, handoff, exception")
    outs = {i: [e for e in edges if e[0] == i] for i in steps}
    ins = {i: [e for e in edges if e[1] == i] for i in steps}
    for i, s in steps.items():
        if s.get("kind") == "decision":
            labs = [e[2].get("label") for e in outs[i]]
            if len(outs[i]) < 2 or not all(labs): P.append(f"{i}: a decision needs two or more labelled branches")
        if not ins[i] and s.get("kind") != "source": P.append(f"{i}: nothing leads to it")
        if not outs[i] and s.get("kind") not in ("exception", "document", "person", "system", "hub"): P.append(f"{i}: leads nowhere")
    routed = {x["from"] for x in f.get("exceptions", [])}
    flagged = {i for i, s in steps.items() if s.get("can_fail")}
    for i in sorted(flagged - routed): P.append(f"{i}: can fail, with no exception route listed")
    for i in sorted(routed - flagged): P.append(f"{i}: has an exception route but is not marked can_fail")
    unused = [g for g in f.get("agents", []) if g not in {s.get("owner") for s in f["steps"]}]
    for g in unused: P.append(f"agent {g!r} is listed and performs no step")

    L = ["flowchart TD"]
    by_track = {}
    for s in f["steps"]:
        by_track.setdefault(s.get("track") or "", []).append(s)
    clean = lambda x: str(x).replace('"', "'").replace("<", "(").replace(">", ")").replace("|", "/").replace("\n", " ")
    nid = {s["id"]: f"n{k}" for k, s in enumerate(f["steps"])}        # ids of our own: a step called 'end', or a track with brackets, would not parse
    def node(s):
        a, b = SHAPE.get(s["kind"], ("[", "]"))
        t = clean(s["text"]) + (f"<br/><i>{clean(s['owner'])}</i>" if s.get("owner") else "") + (" ⚠" if s.get("can_fail") else "")
        return f'    {nid[s["id"]]}{a}"{t}"{b}:::{s["kind"] if s.get("kind") in KINDS else "system"}'
    for k, (tr, ss) in enumerate(by_track.items()):
        if tr:
            L.append(f'  subgraph t{k}["{clean(tr)}"]'); L += [node(s) for s in ss]; L.append("  end")
        else:
            L += [node(s) for s in ss]
    for x, y, o in edges:
        if x not in nid or y not in nid:
            continue
        arrow = {"handoff": "-.->", "exception": "==>"}.get(o.get("type", "flow"), "-->")
        L.append(f'  {nid[x]} {arrow}' + (f'|"{clean(o["label"])}"|' if o.get("label") else "") + f' {nid[y]}')
    L += [f"  classDef {k} {v}" for k, v in STYLE.items()]
    open(a.out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    summary = f'{len(f.get("tracks", []))} tracks · {len(f.get("agents", []))} agents · {len(flagged)} steps that can fail · {len(f.get("exceptions", []))} exception routes'
    print(json.dumps({"summary": summary, "steps": len(steps), "edges": len(edges), "problems": P}, indent=2))
    return 2 if P else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e:
        print(f"error - nothing written: the flow file is missing, not JSON or not in the documented shape ({type(e).__name__}: {e})", file=sys.stderr)
        sys.exit(2)
