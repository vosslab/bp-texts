# MkDocs Material and Zensical

> This file is vendored. Local changes can and will be overwritten by propagation.

## Choose the site family

Use `REPO_TYPE=zensical` for MkDocs Material sites. The alias `mkdocs` selects the same family.
Use `zensical,githubpages` for GitHub Pages. This adds the deployment guide and
inactive root seed. Use **MkDocs Material** for production. May 2027 is the target for
reviewing Zensical readiness with the maintainer.

## Set up Material

Keep the reviewed `mkdocs-material` version, its compatible MkDocs dependency and required
plugins in `pip_requirements.txt`. Commit version pins after local testing.

For a new site, create `site_docs/index.md` and use this root `mkdocs.yml` configuration.

```yaml
site_name: Example site
docs_dir: site_docs
site_dir: dist
theme:
  name: material
  font: false
nav:
  - Home: index.md
```

- Set `site_url` to the published URL including the project prefix. Use relative links and
  keep established public paths, navigation labels and anchors stable.
- Bundle approved fonts and licenses with site assets. Register their CSS in `extra_css`.
  Follow `docs/WEB_STYLE.md` and `docs/CSS_STYLE.md` for theme overrides. Check the rendered fonts,
  contrast, keyboard navigation and mobile layout locally.
- Give pages descriptive titles, logical headings and meaningful link text. Include alt text
  for informative images. In the generated site, check skip links, keyboard access to search
  and navigation, and focus return when closing the mobile menu.
- Edit public Markdown and assets in `site_docs/`. Keep repository guidance in `docs/`.
  Preserve the configured `docs_dir` and generation steps on existing sites.
- Reserve `dist/` for generated files. Each build can replace its contents. Preview and
  test the built site from `dist/` so the browser sees the files that Pages publishes.

## Build and review locally

Run these commands from the repository root. The strict build is a local check.

```bash
source source_me.sh && python3 -m pip install -r pip_requirements.txt
source source_me.sh && python3 -m mkdocs build --strict --site-dir dist
source source_me.sh && python3 -m mkdocs serve
```

## Build for GitHub Pages

Run `./devel/build_github_pages.sh` locally to produce the same `dist/` directory that
Actions publishes. The script loads `source_me.sh` and builds with MkDocs Material. Add
site-specific generation steps here. Propagation preserves your copy.

Keep `deploy-pages.yml` at the root. A human copies it into
`.github/workflows/deploy-pages.yml`. Complete all checks and dependency maintenance locally
before pushing. Each push to `main` installs the committed requirements, runs the script
and publishes `dist/`.

## Review the Zensical migration

1. Inventory Material features, Markdown extensions, plugins, hooks, overrides and generated
   pages. Check the [Zensical migration guide](https://zensical.org/docs/compatibility/mkdocs/migration/)
   for support in the candidate version.
2. Build the same revision locally in separate working directories. Keep the Material output
   as a reference. Start the Zensical trial with the existing `mkdocs.yml` and `zensical build`.
3. Compare representative URLs, anchors, navigation, search, code blocks, admonitions,
   diagrams, fonts and downloads. Record missing behavior and keep production on Material
   while the site depends on it.
4. After maintainer approval, update dependencies, local commands and the Pages build script.
   If the workflow needs changes, update the root seed and have a human sync the installed
   copy. Retain the working Material revision for rollback. Evaluate `zensical.toml` separately.
