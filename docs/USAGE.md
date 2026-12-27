# Usage

Edit *Upper-Level Introductory Biochemistry* in [books/biochem/](../books/biochem/). Install the
Python dependencies in [INSTALL.md](INSTALL.md) to build and preview changes.

## Find and edit a topic

- Start with the book's [subject_index.md](../books/biochem/back/subject_index.md) to find a topic.
  Use the unit, chapter, and section cards to browse nearby topics. The order comes from
  [mkdocs.yml](../mkdocs.yml).
- Start lesson numbers with the chapter. Buffer Systems is section 2.5 in Unit 1.
  When you change a heading, check its links in the subject index and keep its existing ID.
- Edit lessons and exercises in Markdown. The buffer worked examples in subsection 2.4.4 live in
  [books/biochem/ch02/02.04.04.md](../books/biochem/ch02/02.04.04.md) and use a local titration
  figure in `02.04.04_assets/`.
- When a page's scope changes, update its `description` and check it on the page and its
  parent card. See [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).
- For a written lesson with no child pages, match the opening objectives to the closing
  takeaways. See [LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).
- Cite adapted passages in the page's `sources` list and record the work in
  [books/biochem/sources.yml](../books/biochem/sources.yml). Keep figure and exercise credits
  in standalone `<!-- credit` comments. Check both on the generated Credits and licenses page.
  [FILE_FORMATS.md](FILE_FORMATS.md), [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md).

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
page, artwork, and links open. When you change navigation or page previews, check the parent card
and the breadcrumbs too. Stop the preview with Ctrl+C and restart it to pick up edits.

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

## Check the generated site

After installing the optional browser dependencies in [INSTALL.md](INSTALL.md), run the
repository's browser-test wrapper from the repository root.

```bash
./devel/run_playwright_tests.sh
```

Pass `--build` to force a fresh `dist/` build. Use `--grep` to select a test by title.
This example follows an illustrated section link and returns by breadcrumb.

```bash
./devel/run_playwright_tests.sh --grep thumbnail
```

See [PLAYWRIGHT_USAGE.md](PLAYWRIGHT_USAGE.md) for the general browser-test workflow.

## Refresh documentation screenshots

Start the [local preview](#preview-the-book-locally) with `PORT=8123 ./devel/run_web_server.sh`.
In a second terminal, use the [Chromium setup](INSTALL.md#optional-browser-checks) and
`cwebp` from the WebP tools. Run this command from the repository root.

```bash
node tests/playwright/helper_capture_docs.mjs http://127.0.0.1:8123/
```

[helper_capture_docs.mjs](../tests/playwright/helper_capture_docs.mjs) writes quality-90
WebPs to [screenshots/](screenshots/). Check the Chapter 5 cards, buffer index entry
and titration curve in [README.md](../README.md) and the labeled binding site in
[JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md#explore-the-binding-pocket).

## PDF and EPUB editions

See [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md) for the planned workflow to
build, check and publish downloadable books, units and chapters. The website build does not
produce these download files yet.

## Recover a PDF for review

The optional [PDF converter](../devel/libretexts_pdf.py) recovers Markdown and WebP figures.
The [batch importer](../devel/import_libretexts.py) knows the original biochemistry export's
catalog and numbering. Keep original single PDFs in `LOCAL_ONLY/`. Group split exports,
recovered text, figures and review files by source under `LOCAL_ONLY/extracted/`.
The importer reads `Upper-Level_Introductory_Biochemistry/` there and writes drafts to
`biochemistry-import-review/` alongside it. Run it from the repository root.

```bash
source source_me.sh && python3 devel/import_libretexts.py
```

Use `--pdf-dir` for another export and `--output` for another review folder outside `books/`.
Existing Markdown is preserved. WebP quality defaults to 95. Use `-q 90` for smaller figures.
Check the source authors, terms, illustrations and links before adapting a passage to the
[book's Markdown format](FILE_FORMATS.md). The site builds from the edited pages in `books/`.

## Explore molecular models

Choose **Explore in 3D** in a lesson. Try **Binding site** in the taste lesson or **Scaffold**
in the nanodisc example. Rotate with the mouse or keyboard controls. **Show illustration**
preserves the current angle. Use **Back to lesson** to return to the figure.

The PDB download works independently. For exercises using a saved view, follow the
[iCn3D instructions](../books/biochem/front/interactive_models.md#open-a-saved-model).
To add a model or render a Goodsell WebP, see [JSmol and PDB imaging](JSMOL_AND_PDB_IMAGING.md).
