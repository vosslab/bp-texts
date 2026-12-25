# Usage

Edit *Upper-Level Introductory Biochemistry* in [books/biochem/](../books/biochem/). Install the
Python dependencies in [INSTALL.md](INSTALL.md) to build and preview changes.

## Find and edit a topic

- Start with the book's [subject_index.md](../books/biochem/back/subject_index.md) to find a topic.
  The [mkdocs.yml](../mkdocs.yml) navigation shows how the pages fit under units and chapters.
- Edit lessons and exercises in Markdown. For example, the buffer worked examples live in
  [books/biochem/ch02/02.04.04.md](../books/biochem/ch02/02.04.04.md) and use a local titration
  figure in `02.04.04_assets/`.
- Use the local Markdown, figures, and source records to maintain the fork. Keep source details and
  license terms in standalone `<!-- credit` blocks. The build collects these on the book's Credits
  page. See [FILE_FORMATS.md](FILE_FORMATS.md) for page and asset conventions and
  [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) for credit collection.

## Preview the book locally

From the repository root, run the preview script.
[devel/run_web_server.sh](../devel/run_web_server.sh)

```bash
./devel/run_web_server.sh
```

The script builds once, then serves `dist/` on a random port from 8000 through 8999. Use
`PORT=8123 ./devel/run_web_server.sh` to choose a port. With an interactive terminal and the
`open` command available, the script opens the local URL in a browser. You can also visit
`http://localhost:<port>/biochem/` using the port printed by the server. Check that your edited
page, artwork, and links open, then stop the preview with Ctrl+C. Restart it to pick up edits.

## Build the static site

Run the standalone build when you only need the generated files.
[devel/build_github_pages.sh](../devel/build_github_pages.sh)

```bash
./devel/build_github_pages.sh
```

A successful build prints `Built dist/ for GitHub Pages.` Look for the catalog at
`dist/index.html`, the book at `dist/biochem/index.html`, and the Pages marker at
`dist/.nojekyll`. The build output also includes the generated credits at
`dist/biochem/credits/index.html`.

## Optional local PDF import

The repository owner can run the optional importer from the checkout with Git and the PDF
dependencies in [INSTALL.md](INSTALL.md). The importer uses Git to locate the checkout and
converts the local PDFs in `LOCAL_ONLY/Upper-Level_Introductory_Biochemistry/` into a draft under
`LOCAL_ONLY/biochemistry-import-review/`. [devel/import_libretexts.py](../devel/import_libretexts.py)

```bash
source source_me.sh && python3 devel/import_libretexts.py
```

Use `--output PATH` to choose another review directory or `--index-only` to create only the
contents page. The importer preserves existing Markdown. Review the draft before carrying
material into [books/biochem/](../books/biochem/).
