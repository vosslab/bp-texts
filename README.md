# BP Texts

BP Texts is an editable biochemistry textbook and course reading site for BCHM 355/455, with integrated practice questions and original visual explanations.

## Edit the book

Prose and headings in the Markdown files under `books/` are editable. The published biochemistry readings preserve source figures and equations as named artwork where they need image form; captions and item-specific terms stay with them. Number images are converted to text. The [course map](books/biochem/reading_map.md) links 12 lecture blocks to the local 13-chapter edition, and the [text contents](books/biochem/index.md) links the imported readings at [vosslab.github.io/bp-texts/biochem/](https://vosslab.github.io/bp-texts/biochem/).

The [pH and buffers lesson](books/biochem/ph.md) is the pilot for original textbook prose, an animated titration SVG, and embedded practice questions in [practice.html](books/biochem/practice.html). Edit each source directly. Keep shared reading styles in `books/reading.css` and site behavior in `books/main.js`; the build copies it to `dist/main.js`.

## Optional PDF import

The editable Markdown edition was imported from the complete LibreTexts PDF export. To review a conversion, place the source PDFs in `LOCAL_ONLY/Upper-Level_Introductory_Biochemistry/`, then install the import-only packages and run:

```sh
source source_me.sh && python3 -m pip install pymupdf pillow
source source_me.sh && python3 devel/import_libretexts.py
```

By default, the importer writes a draft to `LOCAL_ONLY/biochemistry-import-review/`. Use `--output PATH` to choose a different review directory. Review the generated content, check it locally, and publish only the working content in `books/biochem/`. The importer preserves existing Markdown and refuses to overwrite existing asset directories in its output. Keep source PDFs and review material in `LOCAL_ONLY/` or another untracked location; do not add them to the site. The importer is not part of the site build.

## Build and preview

Install the committed MkDocs packages from `pip_requirements.txt`, then build or preview the site:

```sh
source source_me.sh && python3 -m pip install -r pip_requirements.txt
./devel/build_github_pages.sh
./run_web_server.sh
```

Both scripts build the site into `dist/`; `run_web_server.sh` also serves it locally for preview. To check the content locally with strict MkDocs warnings, run `source source_me.sh && python3 -m mkdocs build --strict`.

The [deploy-pages.yml](deploy-pages.yml) file is a workflow seed, not an active GitHub Actions workflow. After review, I manually place it at `.github/workflows/deploy-pages.yml`. Once installed, it builds on pushes to `main`; its `workflow_dispatch` trigger does not select a branch, so a manual run uses the branch selected in GitHub Actions. Review the local build before pushing to `main` to publish.

## Sources and credits

The [credits and licenses](books/credits.md) page records original material, imported source terms, and gaps in the local license evidence. The bundled Atkinson Hyperlegible Next font uses the SIL Open Font License; see [OFL.txt](books/assets/fonts/OFL.txt).

## License

Code: [LICENSE.AGPL-3.0](LICENSE.AGPL-3.0). Original non-code material and adapted Biology Problems questions: [LICENSE.CC-BY-4.0](LICENSE.CC-BY-4.0). Imported material follows its recorded page terms; see [credits and licenses](books/credits.md). Font: [SIL Open Font License 1.1](books/assets/fonts/OFL.txt).
