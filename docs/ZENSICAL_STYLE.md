# MkDocs Material and Zensical

> This file is vendored. Local changes can and will be overwritten by propagation.

## Choose the site family

Use `REPO_TYPE=zensical` for MkDocs Material sites. The alias `mkdocs` selects the same family.
Use `zensical,githubpages` for GitHub Pages. This adds the deployment guide and
inactive root seed. Use **MkDocs Material** for production. May 2027 is the target for
reviewing Zensical readiness with the maintainer.

## Set up Material

Keep the reviewed `mkdocs-material` version, its compatible MkDocs dependency and required
plugins in `pip_requirements.txt`. Commit version pins after local testing. Keep public
content separate from repository guidance. For a new site, start with `content/index.md`
and this root `mkdocs.yml` configuration.

```yaml
site_name: Example site
docs_dir: content
site_dir: site
theme:
  name: material
  font: false
nav:
  - Home: index.md
```

- Set `site_url` to the published URL including the project prefix. Use relative links and
  keep established public paths, navigation labels and anchors stable.
- Bundle approved fonts and licenses with site assets. Register their CSS in `extra_css`.
  Check the rendered fonts, contrast, keyboard navigation and mobile layout locally.
- Preserve existing source directories and generation steps. Treat `site/` as generated output.

## Build and review locally

Run these commands from the repository root. The strict build is a local check.

```bash
source source_me.sh && python3 -m pip install -r pip_requirements.txt
source source_me.sh && python3 -m mkdocs build --strict --site-dir site
source source_me.sh && python3 -m mkdocs serve
```

For Pages, keep `deploy-pages.yml` at the root. A human copies it into
`.github/workflows/deploy-pages.yml`. Complete all checks and dependency maintenance locally
before pushing. A push to `main` automatically builds with `python3 -m mkdocs build --site-dir site`
and publishes `site/`.

## Review the Zensical migration

1. Inventory Material features, Markdown extensions, plugins, hooks, overrides and generated
   pages. Check the [Zensical migration guide](https://zensical.org/docs/compatibility/mkdocs/migration/)
   for support in the candidate version.
2. Build the same revision locally in separate working directories. Keep the Material output
   as a reference. Start the Zensical trial with the existing `mkdocs.yml` and `zensical build`.
3. Compare representative URLs, anchors, navigation, search, code blocks, admonitions,
   diagrams, fonts and downloads. Record missing behavior and keep production on Material
   while the site depends on it.
4. After maintainer approval, update dependencies, local commands and the root seed together.
   Have a human update the installed workflow. Retain the known working Material revision
   for rollback. Evaluate `zensical.toml` separately from the builder change.
