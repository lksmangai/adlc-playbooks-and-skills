# Publishing this repository on GitHub

One-time set-up for whoever owns the repository. About fifteen minutes.

## 1. Create the repository

On github.com: **New repository**. Name it (this folder assumes `adlc-playbooks-and-skills`), choose **Private**, and do not add a README, licence or .gitignore - they are already here.

Create it under the organisation account rather than a personal one if a team will maintain it. Ownership is awkward to move later, and organisation repositories keep working when a person leaves.

## 2. Push

From the unpacked folder:

```
git init -b main
git add .
git commit -m "ADLC playbooks and skill library <version>"
git remote add origin https://github.com/<owner>/adlc-playbooks-and-skills.git
git push -u origin main
git tag v<version> && git push --tags        # the number in skill-library/VERSION
```

With the GitHub command-line tool, steps 1 and 2 are one command after the commit:

```
gh repo create <owner>/adlc-playbooks-and-skills --private --source . --push
```

## 3. Give people access

**Settings > Collaborators and teams.** Give the delivery team **Write** and everyone else **Read**. Keep **Admin** to two or three named people - more than one, so that a single absence does not block a change.

## 4. Protect the main branch

**Settings > Branches > Add rule** (or **Rules > Rulesets**) for `main`:

- Require a pull request before merging, with at least one approval.
- Require the `check` status to pass. It appears in the list after the workflow has run once.
- Do not allow force pushes.

Some of these options depend on your GitHub plan for private repositories. If one is missing, the plan is the reason.

## 5. Add code owners (optional, recommended)

Create `.github/CODEOWNERS` so the right people are asked to review:

```
/playbooks/        @<owner>/playbook-editors
/skill-library/    @<owner>/skill-maintainers
/.github/          @<owner>/repo-admins
```

Name teams, not one person.

## 6. Check it worked

- The **Actions** tab shows a green `check` run on the first push.
- Open a small pull request that breaks a figure number in a copy of a playbook; the check should fail. Close it without merging.

## Going public: the usual checklist

- **About box** (top right of the repository page): add a one-line description and topics such as `agentic-ai`, `ai-agents`, `playbook`, `agent-skills`, `ai-governance`.
- **Releases > Create a new release:** tag `v<version>`, title and notes from [`release-notes.md`](release-notes.md). Attach the packaged skills from `python3 skill-library/tools/package.py` for people who do not use git. After publishing, record the release: [maintaining.md](maintaining.md#releases) has the one command.
- **Settings > General > Features:** keep Issues on; turn Discussions on if you want questions kept out of Issues.
- **Settings > Code security:** turn on private vulnerability reporting (so `SECURITY.md` works as written) and secret scanning.
- **Labels:** create `correction`, `skill`, `proposal`, `field-report` and `good first issue`, which the issue templates use.
- **Branch protection** as in step 4, so outside pull requests cannot merge without the check and a review.

## Before you ever make it public

A private repository can be made public later; a public one cannot be made un-seen. Before changing visibility:

- Confirm the licence. This repository is MIT-licensed (see `LICENSE`); change it before going public if that is not what you want, because a licence already granted cannot be withdrawn from copies people have taken.
- Re-read the playbooks and `skill-library/` for anything internal. Repository profiles are already kept out.
- Remember the git history becomes public too, not only the current files.

## How the playbooks are published

The ten pages are published by GitHub Pages from the `playbooks/` folder, at https://lksmangai.github.io/adlc-playbooks-and-skills/. Each page is at the path of its folder: `playbooks/qa-playbook/` is `.../qa-playbook/`. The root address sends a visitor to the front door, `playbook-set`.

Nothing is uploaded by hand. A push to `main` that changes anything under `playbooks/` runs the **pages** workflow, which publishes the folder as it is. To publish again without a change, run that workflow from the Actions tab.

To switch this on in a new copy of the repository, once: **Settings > Pages > Build and deployment > Source: GitHub Actions**.

Each folder holds `index.html`, `og-card.png`, `LICENSE.txt`, `robots.txt` and `sitemap.xml`. The check fails if a folder's name and the address its page gives for itself disagree.

After a publish, run the **live sites** workflow from the Actions tab (or `python3 tools/check_live.py` on a machine with network access). It says which pages still serve an older copy than this repository holds, and lists any section a skill links to that the live page lacks.

A fork publishes at its own address. The pages, the skills and the checks all carry this repository's address, so a fork that wants its own must replace it throughout; `tools/check_links.py` will name anything missed.
