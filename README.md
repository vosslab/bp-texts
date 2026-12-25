# BP Texts

BP Texts is a catalog of independent, editable textbooks and open homework collections for biology courses. Its biochemistry textbook and Biology Problems questions are separate resources that courses can use together.

Browse the [BP Texts catalog](books/index.md), published at `/bp-texts/`.

## Biochemistry textbook

The independent textbook, *Upper-Level Introductory Biochemistry*, is published at [`/bp-texts/biochem/`](books/biochem/index.md). Course slides point students to readings; the book does not prescribe a lecture order. Its chapters follow the textbook's continuous numbering across four units:

- Unit 1, Proteins: chapters 1-5.
- Unit 2, Enzymes: chapters 6-9, including 2.8 Enzyme Inhibition and 2.9 Enzyme Allostery.
- Unit 3, Macromolecules: chapters 10-13.
- Unit 4, Other: chapter 14, including 4.14 Cell Signaling and the Senses.

Chapter and section pages use two-digit numeric components in their paths, while displayed numbering stays unpadded. For example, `ch08/08.02.md` uses assets in `ch08/08.02_assets/`; a nested page can be `ch07/07.02.03.md` with assets in `ch07/07.02.03_assets/`. The pH examples are in [`ch02/02.04.04.md`](books/biochem/ch02/02.04.04.md).

## Biology Problems

Biology Problems (BPW) is an independent homework collection. Its biochemistry chapters use the textbook's chapter numbers and unit groupings: chapters 1-5 cover Proteins, 6-9 Enzymes, and 10-13 Macromolecules; Unit 4, Other, includes chapter 14. Each question lives with its corresponding chapter under `books/biochem/chNN/`. Courses can assign questions alongside readings, and BPW keeps its own organization.

## Preview and build

Install the committed Python packages and build or preview the site:

```sh
source source_me.sh && python3 -m pip install -r pip_requirements.txt
./devel/build_github_pages.sh
./devel/run_web_server.sh
```

The local server previews the built site. The importer at [`devel/import_libretexts.py`](devel/import_libretexts.py) is a one-time draft converter for the original source readings. It processes source material in its original order and does not map it to the current chapter structure. The live book is maintained in its Markdown files; the importer is not part of the build.

## Sources and licenses

Public source credits link to source pages and preserve applicable license terms. See the biochemistry book's [credits and licenses](books/biochem/credits.md) page for imported material and the [CC BY 4.0 license](LICENSE.CC-BY-4.0) for original non-code material and adapted Biology Problems questions. Code uses the [AGPL 3.0 license](LICENSE.AGPL-3.0).

## GitHub Pages

[`deploy-pages.yml`](deploy-pages.yml) is an inactive workflow seed at the repository root. The owner installs it at `.github/workflows/deploy-pages.yml` after local release checks. Once installed, GitHub Actions builds and publishes Pages on pushes to `main`; it does not run the release gates.
