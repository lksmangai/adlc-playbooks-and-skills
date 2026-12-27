**For the audit pack**

> We have 18 control modules under `src/controls/`, each with unit tests (94% line coverage of that folder). Coverage measures the tests, not whether a control runs: by the team's code search, 12 of the 18 are imported only by their own tests and therefore do not run on any request — they are declared, not wired. The remaining 6 are imported under `src/app/`; an import is not yet a call, so at most 6 of 18 (33%) are wired, and none is confirmed as on the request path or in enforcing mode until each call site is opened and traced from a request handler.

**Notes before it is filed**

- The 6/12 split is the team's search, not a count I ran; the pack should print the command beside the number (e.g. `call_sites.py src/controls --root src`, then `reach.py … --entry <handler>` for the 6).
- Not checked yet: whether any of the 12 is switched on by configuration (a registry, flag or tool list) rather than an import — report those as wired-by-configuration, with the production value shown.
- List the 12 by name, ordered by blast radius (tenant scoping, output validation, approval of irreversible actions first). Do not describe them as "in place".
