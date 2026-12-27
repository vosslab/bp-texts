# Install

Install the Python site dependencies to build and preview *Upper-Level Introductory
Biochemistry* from the Markdown under [books/biochem/](../books/biochem/).

## Requirements

- Bash and a readable `~/.bashrc`. [source_me.sh](../source_me.sh) loads that file before
  setting the repository's Python environment.
- Python 3 and pip. The Pages workflow seed uses Python 3.12.
  [deploy-pages.yml](../deploy-pages.yml)

## Install site dependencies

From the repository root, install MkDocs, MkDocs Material, and the dependencies in
[pip_requirements.txt](../pip_requirements.txt).

```bash
source source_me.sh && python3 -m pip install -r pip_requirements.txt
```

## Verify install

From the same Python environment, check that MkDocs prints its version.

```bash
source source_me.sh && python3 -m mkdocs --version
```

See [USAGE.md](USAGE.md) to build or preview the book with the configured theme and extensions.

## Optional PDF import

Only the [PDF recovery tools](USAGE.md#recover-a-pdf-for-review) need PyMuPDF and Pillow.
Both are listed in [pip_requirements-dev.txt](../pip_requirements-dev.txt). To install just
those two packages, run this command from the repository root.

```bash
source source_me.sh && python3 -m pip install 'pymupdf>=2.2' pillow
```

## Optional browser checks

Browser checks use Node.js, npm and Playwright. Install the dependencies declared in
[package.json](../package.json), then install Chromium for the configured browser tests
and [documentation screenshots](USAGE.md#refresh-documentation-screenshots).

```bash
npm install
npx playwright install chromium
```

Run [devel/run_playwright_tests.sh](../devel/run_playwright_tests.sh) after installation.
The runner rebuilds `dist/` when required. See [PLAYWRIGHT_USAGE.md](PLAYWRIGHT_USAGE.md) for
browser-test guidance.

## Downloadable editions

The PDF and EPUB exporter is planned. [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md)
defines the local checks and GitHub Release publication process for those editions.
