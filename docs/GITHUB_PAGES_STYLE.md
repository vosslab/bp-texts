# GitHub Pages style

> This file is vendored. Local changes can and will be overwritten by propagation.

## Manager responsibilities

Pair `githubpages` with the site's builder in `REPO_TYPE`. Use `typescript,githubpages`
or `zensical,githubpages`. For a site marked only `githubpages`, add its builder so
propagation supplies the matching seed. Keep the existing site on its chosen builder.

Keep the inactive `deploy-pages.yml` seed at the repository root throughout site work,
including after activation. Assign agents the root seed and local build scripts. Reserve
installation and changes to the active workflow for a human.

A human selects GitHub Actions as the Pages source and manually copies the root seed to
`.github/workflows/deploy-pages.yml`. Keep both files. For an existing installation, compare
the two copies and have the human apply reviewed changes while preserving site-specific build
steps, schedules and artifact paths. Propagation supplies a missing seed and refreshes this guide.

## Keep actions current

Always use the latest stable major tag for every GitHub Action in the workflow.

- Before pushing, check each `uses:` entry against the action's official GitHub Releases
  page. Review changes to inputs and runner requirements locally.
- Advance each tag as soon as the new stable major is available. For example, when GitHub
  publishes [deploy-pages v6 as a stable release](https://github.com/actions/deploy-pages/releases),
  change `actions/deploy-pages@v5` to `actions/deploy-pages@v6`.
- Update the root seed locally. A human applies the same version updates to the installed
  workflow, preserving site-specific steps. Keep version checks and updates local.

## Before every push

**All gates run locally before pushing.** The manager confirms the following work is complete
on the revision being pushed.

- Update dependencies locally, run audits and commit the reviewed versions and lockfiles.
- Run applicable type checks, lint, unit tests, browser tests and font checks locally.
- Build the production site locally with the committed dependencies. Inspect the generated
  entry page, links, fonts and assets at the published base path. Resolve failures locally.
- Trace the workflow through build scripts, package hooks and generator settings. Keep checks
  such as `tsc --noEmit`, `check_codebase.sh` and strict warning enforcement in local commands.

## Publish automatically from main

Once installed, GitHub Actions automatically updates GitHub Pages on every push to `main`.
Actions only installs the committed dependencies, builds the site, uploads the generated
directory and publishes it. Keep that same scope in every command Actions calls.

| Site | REPO_TYPE | Install and build | Upload |
| --- | --- | --- | --- |
| TypeScript | `typescript,githubpages` | `npm ci --no-audit` then `./build_github_pages.sh` | `dist/` |
| MkDocs Material | `zensical,githubpages` | Install `pip_requirements.txt` then build with Material | `site/` |

For TypeScript, run `./update_dependencies.sh`, `./check_codebase.sh`, `./build_github_pages.sh`
and the project's browser suite (`./run_playwright_tests.sh`) locally. Review `package.json`
and `package-lock.json` together. Validate Node changes locally. Check that `dist/index.html`
loads `main.js` as a module and that `dist/.nojekyll` is present.

For MkDocs Material, follow `docs/ZENSICAL_STYLE.md`. Use `theme.name: material` in
`mkdocs.yml` and the reviewed `mkdocs-material` dependency. Keep Material as the production
builder until the maintainer approves migration.
