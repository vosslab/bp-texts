# BP Texts

Open biology textbooks pair scientific explanations with figures, worked examples, and practice questions. Readers can check answers as they go. Editors can revise chapters in Markdown.

## Explore the books

- [Browse the book catalog](books/index.md) for the available biology texts.
- [Read Upper-Level Introductory Biochemistry](books/biochem/index.md), an editable text whose 14 chapters match topics 1-14 in Biology Problems.
- [Work through pH and buffer examples](books/biochem/ch02/02.04.04.md): pH 5.2 has about 32 times as much hydronium as pH 6.7.
- [View the myoglobin heme animation](books/biochem/ch04/04.06_assets/myoglobin_heme_animation.webp) from the protein chapter.

Biology Problems is a separate homework collection with questions embedded in their corresponding textbook chapters. For example, the [hydrophobic molecules question](books/biochem/ch01/bpw/hydrophobic_molecules.html) appears with the first chapter.

## Build and preview

With Python 3 available, install the site's packages and start a local preview:

```sh
source source_me.sh && python3 -m pip install -r pip_requirements.txt
./devel/run_web_server.sh
```

The script builds the site and serves it locally; the server output shows its address. To create the static site in `dist/` for Pages deployment, run `./devel/build_github_pages.sh`.

## Editing the textbook

The biochemistry chapters use continuous numbering across units. Chapter and section paths use two-digit numeric components, while displayed numbering stays unpadded. For example, `ch08/08.02.md` uses assets in `ch08/08.02_assets/`; a nested page can be `ch07/07.02.03.md` with assets in `ch07/07.02.03_assets/`.

The Markdown files are the maintained book. The one-time draft importer at [devel/import_libretexts.py](devel/import_libretexts.py) processes the original source documents in their original order; it does not map them to the current chapter structure and is not part of the build.

## Sources and licenses

The book credits imported material and records applicable terms on its [credits and licenses](books/biochem/credits.md) page. Original non-code material and adapted Biology Problems questions use the [CC BY 4.0 license](LICENSE.CC-BY-4.0); code uses the [AGPL 3.0 license](LICENSE.AGPL-3.0).

## GitHub Pages

[`deploy-pages.yml`](deploy-pages.yml) is an inactive workflow seed at the repository root. The owner installs it at `.github/workflows/deploy-pages.yml` after local release checks. Once installed, GitHub Actions builds and publishes Pages on pushes to `main`; it does not run the release gates.
