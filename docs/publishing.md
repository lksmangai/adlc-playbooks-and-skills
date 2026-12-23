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
git commit -m "ADLC playbooks and skill library 1.8.0"
git remote add origin https://github.com/<owner>/adlc-playbooks-and-skills.git
git push -u origin main
git tag v1.8.0 && git push --tags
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
- **Releases > Create a new release:** tag `v1.8.0`, title and notes from [`release-notes.md`](release-notes.md). Attach the packaged skills from `python3 skill-library/tools/package.py` for people who do not use git.
- **Settings > General > Features:** keep Issues on; turn Discussions on if you want questions kept out of Issues.
- **Settings > Code security:** turn on private vulnerability reporting (so `SECURITY.md` works as written) and secret scanning.
- **Labels:** create `correction`, `skill` and `proposal`, which the issue templates use.
- **Branch protection** as in step 4, so outside pull requests cannot merge without the check and a review.

## Before you ever make it public

A private repository can be made public later; a public one cannot be made un-seen. Before changing visibility:

- Confirm the licence. This repository is MIT-licensed (see `LICENSE`); change it before going public if that is not what you want, because a licence already granted cannot be withdrawn from copies people have taken.
- Re-read the playbooks and `skill-library/` for anything internal. Repository profiles are already kept out.
- Remember the git history becomes public too, not only the current files.

## After deploying the playbooks

Each folder carries the name of its site: the folder `qa-playbook` is published to `agentic-ai-qa-playbook`, and so on for all ten. The check fails if a folder and its page disagree.

Each folder holds `index.html`, `og-card.png`, `LICENSE.txt`, `robots.txt` and `sitemap.xml`. Deploy the folder as it is.

There are ten sites: the nine documents and the front door, `playbook-set`, which goes to `agentic-ai-playbook-set`. Deploy the front door last, because its search and glossary are built from the other nine.

Deploy the Discovery playbook first, or together with the others: the other eight pages and six skill references link to it, and until it is live those links open an error page.

Run the **live sites** workflow from the Actions tab (or `python3 tools/check_live.py` on a machine with network access). It says which of the nine sites still serve an older page than this repository holds, and lists any section a skill links to that the live page does not have.

## Showing the playbooks from GitHub

The playbooks are already published on their own sites and link to each other there, so nothing more is needed. GitHub can also serve HTML through GitHub Pages, but for a private repository that depends on your plan and a Pages site is normally visible to anyone who has the address. Check both before turning it on.
