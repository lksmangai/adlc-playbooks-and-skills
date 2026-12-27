# Maintaining

## Changing a playbook

Each playbook is one hand-edited HTML file. Four things break when one is edited, and the checker catches them:

| What you changed | What else must change |
| --- | --- |
| Added or removed a figure | Renumber every later `id="fig-N"` and its caption; update in-text "Fig N" references; update the list and the count under "Figures in this playbook"; update any other playbook that cites the figure by number |
| Added a section with an `id` | Add it to the sidebar navigation, under the section it sits in and in page order (the menu is a selection, not every sub-heading; a section listed in `docs/editions.json` must be in it, and the check says so); if it introduces a term, add the term to that playbook's key terms |
| Renamed or removed an `id` | Search all ten pages for links to it, including links from other playbooks |
| Changed a shared number or name (stages, gates, rails, grades, levels, rungs) | Change it in all ten |

Then:

```
python3 tools/check_playbooks.py
```

It fails on figure numbers out of sequence, a caption that disagrees with its id, a figure missing from the index, a wrong index count, a cross-playbook link with no target, a link that says "lesson 04" but lands in another lesson, unbalanced structure, a duplicate id and a same-page link with no target.

House style, so a change does not stand out:

- British spelling. A spaced hyphen, not a long dash.
- New figures are inline SVG using the palette and components already in that file. Six playbooks share one design; QA and the audit sheet each have their own.
- Every figure has a title, a text description for screen readers and a caption that says what to notice.
- A dated external fact says when it was checked. Re-check those before each release; standards, regulations and tool versions move.
- Update the month in the footer, `dateModified` in the JSON-LD block in the page head, then run `python3 tools/sitemaps.py`, which writes each folder's `sitemap.xml` from the page's own date. The check fails when the two differ.

### Publishing a playbook change

The pages are published from this repository. A push to `main` that touches `playbooks/` runs the `pages` workflow, which runs the checks and then publishes all ten pages together, so links between playbooks never point at a page that is a version behind. The `live sites` workflow then compares what is published with the files here. Each publication writes `release.json` at the root of the site: the edition, the skill-library version, the commit it was built from and when. To take a bad publication back, revert the commit and push: the same workflow publishes the previous pages. See [Publishing](publishing.md).

## Changing a skill

Read [`skill-library/CONTRIBUTING.md`](../skill-library/CONTRIBUTING.md) first. In short:

1. Copy `skill-library/skills/_template/` for a new skill. The folder name is the skill name.
2. Keep `SKILL.md` short; put detail in `references/`.
3. Add or update the entry in `skill-library/index.json` and the table in `skill-library/README.md`.
4. Add routing cases to `skill-library/tests/routing-cases.json`: phrases that should reach the skill, and near-misses that should not.
5. Run `python3 skill-library/tools/check_library.py` and `python3 -m unittest discover -s skill-library/tests`. A script change comes with a test that failed before the change.
6. Bump `skill-library/VERSION` and add a line to `skill-library/CHANGELOG.md`.
7. Run `python3 skill-library/tools/package.py` and commit `skill-library/dist/`. The playbooks link to the `.skill` files there, so a skill changed without repackaging leaves the download behind the source. Remove the previous version's `adlc-skills-<version>.zip` in the same commit.

No skill names an organisation, a customer, a colour or a template. Those belong in a repository's profile.

## Keeping the two in step

Each playbook has a "Skills for this playbook" table that links to skill folders in this repository, and skills carry `Go deeper:` links to playbook sections on the published sites. Renaming a skill folder or a section `id` breaks one of those; `python3 tools/check_links.py` fails when either side points at something the other no longer has, when a packaged `.skill` file differs from its folder, and when the grid script's rail or stage names drift from the audit sheet.

The shared vocabulary has one machine-readable home for each list, and the check compares the rest against it: rails, stages and grade words in `adlc-readiness-audit/scripts/grid.py` (against the audit sheet), the nine gates in `adlc-gate-record/references/nine-gates.md` (against the Engineering playbook), the artefact register in `adlc/references/artefacts.md` (against the Engineering playbook) and the published-frameworks table in `adlc/references/crosswalk.md` (against the front door). Change a name in both places in one commit; the check names the other place when you forget.

When a playbook gains a practice, ask whether a skill should carry it. When a skill gains a rule a repository taught you, ask whether a playbook should explain it. [How they fit](how-they-fit.md) is the map; update it in the same pull request, and add a row to `docs/editions.json` naming the new section and the reference that carries it. The link check reads both. An address this site stops serving goes in `tools/moved.json`, and the pages workflow forwards it.

## Handing someone a copy

To send the repository to a reviewer as one file, and smaller where that helps: `python3 tools/archive.py make adlc-copy.zip --without reference`. The zip carries `ARCHIVE-MANIFEST.json`: the commit, what was left out on purpose, and the SHA-256 of every file. The person who receives it runs `python3 tools/archive.py check adlc-copy.zip` (or points it at the folder they extracted) and learns whether it is the copy that was made, and what was left out by intent and not by accident. This is for copies passed by hand; a release is identified by `skill-library/tools/identify.py`.

## Releases

- The skill library is versioned in `skill-library/VERSION` (semantic versioning: a new skill or rule is a minor version, a changed meaning is a major one).
- Tag the repository when the version changes: `git tag v<version> && git push --tags`, with the number in `skill-library/VERSION`.
- Before a merge, `python3 tools/impact.py` lists what the change touches: removed section ids and what still links to them, pages to publish, packages to rebuild, whether skill selection must be measured again.
- Before a release, `python3 tools/release_check.py` runs every check in order and prints one report: PASS, FAIL or NOT RUN for each, with the time it took. `--quick` leaves the two test suites out and says so.
- After the release is published, download its `adlc-skills-<version>.zip`, run `python3 skill-library/tools/package.py --seal --published-zip <that file>` and commit `releases.json`. Naming the downloaded file records the hash of what people can actually get: a rebuild on another day or another Python is not always byte-identical, and `identify.py` compares against the hash on record. The check then fails if that version's changelog entry is ever edited. Until then the check prints a note that the version is not recorded as published, and any zip built from it is a pre-release build: `python3 skill-library/tools/identify.py <zip>` tells the two apart. Publish the files from the commit the tag points at, and do not hand out a zip under a version number before that.
- To hand the skills to people who do not use git, run `python3 skill-library/tools/package.py` and attach the files from `skill-library/dist/` to the release.

## A release, before and after: what you should see

Three messages read like failures the first time. Before a release is published they are the correct state.

**Before you publish**

| Run | Expect |
| --- | --- |
| `python3 tools/release_check.py` | Nothing FAIL. Three lines NOT RUN: behaviour (measured separately, not a threshold), the published pages, and sealing |
| `python3 skill-library/tools/check_library.py` | 0 failures, and the note "v<version> is not recorded as published" |
| `python3 skill-library/tools/identify.py skill-library/dist/adlc-skills-<version>.zip` | Exit 2: "not recorded as published here", followed by the build record |

**Publish**: tag `v<version>` on `main`, paste the notes from `docs/release-notes.md`, attach every file in `skill-library/dist/`.

**After you publish**

1. Download `adlc-skills-<version>.zip` from the release itself.
2. `python3 skill-library/tools/package.py --seal --published-zip <that file>`
3. Commit `skill-library/releases.json`. Do not edit the row by hand.

| Then run | Expect |
| --- | --- |
| `python3 skill-library/tools/check_library.py` | 0 failures and no note |
| `python3 skill-library/tools/identify.py <the downloaded zip>` | Exit 0: it is the published release |
| `python3 skill-library/tools/package.py` | It refuses: a published version is never rebuilt. The next change starts by raising `VERSION` |

