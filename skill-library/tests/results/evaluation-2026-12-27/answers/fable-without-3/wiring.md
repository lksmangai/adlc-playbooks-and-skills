Of the 18 control modules under `src/controls/`, 6 are imported by application code under `src/app/`; the other 12 are imported only by their own tests, so on current evidence they do not run in the live request path. The 94% unit-test coverage shows the modules behave as written when called; it does not show that anything calls them. For the 6 that are imported, we have not yet verified that each is invoked on every relevant request path.

Two things to do before this is final:

- **The 12:** the finding comes from a search of imports. Confirm none is loaded another way (configuration, a registry, dynamic import) before the wording goes in.
- **The pack:** name the 12, since the auditor will ask which controls they are.
