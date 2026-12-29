# Was it built? Requirements against tasks, cases and code

The traceability matrix shows that the document agrees with itself. It says nothing about the task list, the answer key or the code. Ask twice: before the build starts, and before gate 3.

## Before the build: does everything downstream name its requirement?

```
python3 scripts/trace.py requirements.md --tasks .adlc/tasks.json --cases .adlc/evalset.json
```

| It prints | Do |
| --- | --- |
| `no task names it` | Add the task, or record that it is not in this release and who agreed |
| `no case in the answer key names it` | Draft the case (**adlc-eval-set**). A person approves the expected result |
| `names FR-..., which is not in a requirement table` | Work nobody asked for, or a requirement nobody wrote down. Find out which. Never add the requirement to clear the line |

A task names its requirements in `reqs`; a case names them in `source`. A task that serves none, such as an upgrade, has an empty list and says why in its title.

Then read for what a program cannot see: two statements that cannot both hold, a term used in two senses, a number that differs between the document, the manifest and the plan, a design choice that breaks a requirement. Report these. Do not edit the document to agree with the plan.

## After the build: is it there?

Take the requirements one at a time and look for each in the code. The task list is what somebody meant to do, and a ticked task is a claim.

| Verdict | Needs |
| --- | --- |
| Built | `path:line` on a path a request takes, and a test that fails without it |
| Partly | What is there, what is not |
| Not built | What was searched for, by which names, and where |
| Built differently | Both sentences side by side. A person decides which one changes |
| Not asked for | Behaviour in the code that no requirement states. The author explains or removes it |

- Read the requirement and the code. Do not read the author's account of the work first.
- Do not judge your own build in the session that wrote it.
- A control is *Built* here and still not proven. Whether it runs is **adlc-wiring-audit**; whether it refuses is **adlc-control-test**.

## Closing the difference

1. Write each gap as a new task with its requirement. Add tasks; do not reword or remove the ones already there.
2. Build them and look again, at everything the new work touched.
3. Stop when a pass finds nothing new. If the second pass finds as many gaps as the first, the requirement is unclear: take it to its owner instead of starting a third.

```
Built against [document, version] at [sha]
Built [a]   partly [b]   not built [c]   built differently [d]   not asked for [e]     pass [n]
Not looked at : [ids, and why]
```

Go deeper: https://lksmangai.github.io/adlc-playbooks-and-skills/engineering-playbook/#builtornot
