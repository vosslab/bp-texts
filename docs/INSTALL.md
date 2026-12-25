# Install

Install the Python site dependencies to build and preview *Upper-Level Introductory
Biochemistry* from the Markdown under [books/biochem/](../books/biochem/).

## Requirements

- Bash and a readable `~/.bashrc`. [source_me.sh](../source_me.sh) loads that file before
  setting the repository's Python environment.
- Python 3 and pip. The Pages workflow seed uses Python 3.12.
  [deploy-pages.yml](../deploy-pages.yml)

## Install site dependencies

From the repository root, use the pinned MkDocs, MkDocs Material, and Markdown extension
versions in [pip_requirements.txt](../pip_requirements.txt).

```bash
source source_me.sh && python3 -m pip install -r pip_requirements.txt
```

## Verify install

From the same Python environment, check that MkDocs prints its version.

```bash
source source_me.sh && python3 -m mkdocs --version
```

See [USAGE.md](USAGE.md) to build or preview the book with the configured theme and extensions.

## Optional PDF import dependencies

Install the PDF packages from [pip_requirements-dev.txt](../pip_requirements-dev.txt) if you
plan to run the importer. [devel/import_libretexts.py](../devel/import_libretexts.py) imports
PyMuPDF. Full conversion also uses Pillow for WebP encoding through
[devel/libretexts_pdf.py](../devel/libretexts_pdf.py).
