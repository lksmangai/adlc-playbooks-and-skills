# Reference implementation

One small capability, built the way the playbooks describe, that you can run in a minute. It exists to answer one
question a reader asks after the playbooks: *what does this look like as code?*

| Folder | What it is |
|---|---|
| [`invoice-match/`](invoice-match/) | An agent that matches a supplier invoice to its purchase order and proposes to post, hold or reject. Posting money cannot be undone, so it waits for a person |

It is deliberately not the renewal check used as the worked example in the playbooks. A second capability, in a
different domain, shows that the method carries over.

```bash
cd reference/invoice-match
python3 walk.py                              # stops where a person's approval is owed
python3 walk.py --approver "Your Name"       # the whole walk: 18 steps, about two seconds
python3 walk_failures.py --approver "Your Name"   # nine things going wrong, each caught: 36 steps
python3 prove_runtime.py                     # twenty forbidden cases sent in through three ways; each refused, with evidence
```

Python 3.9 or later. Nothing to install. See [`invoice-match/README.md`](invoice-match/README.md).
