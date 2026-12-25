# BP Texts

BP Texts is an editable biochemistry textbook and course reading site for BCHM 355/455, with integrated practice questions and original visual explanations.

## Edit the book

Prose and headings in the Markdown files under `books/` are editable. Imported illustrations, complex tables, and some equations remain WebP crops named `pNNN_NN`, where `NNN` is the source PDF page; captions and item-specific terms stay with them. The [course map](books/biochemistry/index.md) links 12 lecture blocks to the local 13-chapter edition, and the [text contents](books/biochemistry/text/index.md) links the imported readings. The import was automated, so review scientific notation before relying on it.

The [pH and buffers lesson](books/biochemistry/ph.md) is the pilot for original textbook prose, an animated titration SVG, and embedded practice questions in [practice.html](books/biochemistry/practice.html). Edit each source directly. Keep shared reading styles in `books/reading.css` and site behavior in `books/main.js`.

## Optional PDF import

The editable Markdown edition was imported from the complete LibreTexts PDF export. To repeat or review the conversion, place the source PDFs in `LOCAL_ONLY/Upper-Level_Introductory_Biochemistry/`, then install the import-only packages and run:

```sh
source source_me.sh && python3 -m pip install pymupdf pillow
source source_me.sh && python3 tools/import_libretexts.py --output /tmp/biochemistry-import-review
```

Review the generated files in the output directory before copying any into `books/biochemistry/text/`. Without `--output`, the importer writes to the book directory, but it skips existing Markdown and refuses to overwrite existing asset directories. Keep source PDFs and review material in `LOCAL_ONLY/` or another untracked location; do not add them to the site. The importer is not part of the site build.

## Build and preview

Install the site dependencies and build locally:

```sh
source source_me.sh && python3 -m pip install -r pip_requirements.txt
./build_github_pages.sh
./run_web_server.sh
```

The build writes to `dist/`. GitHub Actions builds on pushes to `main` and supports manual runs; deployment occurs for `main`. Review the local build before pushing changes to `main` to publish them. See [.github/workflows/deploy-pages.yml](.github/workflows/deploy-pages.yml) for the workflow.

## Sources and credits

The [credits and licenses](books/credits.md) page records original material, imported source terms, and gaps in the local license evidence. The bundled Atkinson Hyperlegible Next font uses the SIL Open Font License; see [OFL.txt](books/assets/fonts/OFL.txt).

## License

Code: [LICENSE.AGPL-3.0](LICENSE.AGPL-3.0). Original non-code material and adapted Biology Problems questions: [LICENSE.CC-BY-4.0](LICENSE.CC-BY-4.0). Imported material follows its recorded page terms; see [credits and licenses](books/credits.md). Font: [SIL Open Font License 1.1](books/assets/fonts/OFL.txt).
