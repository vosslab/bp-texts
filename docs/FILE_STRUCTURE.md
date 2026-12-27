# File structure

## Book source

```text
books/
+- index.md                  Catalog
+- assets/
|  +- icons/
|  +- fonts/
|  +- molecules/               Molecular viewer controls and styles
|  +- textbook-cards.css       Unit, chapter, section and subsection cards
|  +- textbook-catalog.css     Book selection
|  +- textbook-colors.css      Themes, unit colors and forced colors
|  +- textbook-navigation.css  Header, search, sidebar and breadcrumbs
|  +- textbook-print.css       Print layout
|  +- textbook-reading.css     Introductions and lesson content
|  `- textbook.css             Shared styles and dimensions
`- biochem/
   +- index.md               Book overview
   +- sources.yml            Works registry
   +- unitNN/
   |  +- index.md            Unit overview
   |  `- thumbnails/*.svg
   +- chNN/
   |  +- index.md            Chapter overview
   |  +- NN.NN.md            Section
   |  +- NN.NN_assets/       Lesson figures and model downloads
   |  +- NN.NN.NN.md         Standalone subsection
   |  +- NN.NN.NN_assets/
   |  `- thumbnails/*.svg    Chapter, section and subsection illustrations
   +- front/
   +- back/
   `- credits.md
```

- Units group chapters in [mkdocs.yml](../mkdocs.yml). The path `ch02/02.05.md` gives
  Buffer Systems its section number, 2.5. See [FILE_FORMATS.md](FILE_FORMATS.md).
- Unit thumbnails live with their overview. The enzyme unit uses
  [books/biochem/unit02/thumbnails/enzyme_catalysis.svg](../books/biochem/unit02/thumbnails/enzyme_catalysis.svg)
  in [books/biochem/unit02/index.md](../books/biochem/unit02/index.md).
- Lesson figures live in a sibling directory formed by adding `_assets` to the page's basename.
  For example, [books/biochem/ch02/02.04.04.md](../books/biochem/ch02/02.04.04.md) links to
  [books/biochem/ch02/02.04.04_assets/titration.svg](../books/biochem/ch02/02.04.04_assets/titration.svg).
  Sections split after publication may keep figures in the original parent section's asset
  directory. The protein analysis subsections still use
  [ch04/04.05_assets/](../books/biochem/ch04/04.05_assets/).
- The [books/biochem/back/subject_index.md](../books/biochem/back/subject_index.md) links to topics
  by name. [books/biochem/sources.yml](../books/biochem/sources.yml) defines each work referenced
  in lesson front matter. The build gathers those references and item credits in
  [books/biochem/credits.md](../books/biochem/credits.md).

## Site and development files

- [mkdocs.yml](../mkdocs.yml) defines the site navigation, build settings, and Markdown extensions.
- [overrides/](../overrides/) contains the Material templates, including the textbook layout and
  breadcrumbs.
- [books/assets/](../books/assets/) contains shared CSS, fonts, and icons.
- [devel/illustrations/](../devel/illustrations/) holds editable Goodsell scenes. Their PDB
  inputs and WebP figures live beside the lessons that use them.
- [devel/textbook_math.py](../devel/textbook_math.py) renders equations and chemical reactions
  with the versioned Temml archive in [devel/vendor/](../devel/vendor/).
- [devel/textbook_models.py](../devel/textbook_models.py) reads
  [molecular_views.yml](../devel/molecular_views.yml) and builds a standalone
  [viewer page](../overrides/partials/molecule.html) beside each annotated PDB.
  [devel/vendor/](../devel/vendor/) holds the versioned JSmol runtime.
- [devel/](../devel/) contains build, preview, and maintenance scripts. The structure hook supplies
  the book hierarchy and card data. The credits hook assembles the credits for each book.
  [devel/textbook_structure.py](../devel/textbook_structure.py),
  [devel/textbook_credits.py](../devel/textbook_credits.py).
- [tests/](../tests/) contains Python checks and [tests/playwright/](../tests/playwright/) contains
  browser checks. [package.json](../package.json) defines TypeScript and Playwright tooling.
- [helper_capture_docs.mjs](../tests/playwright/helper_capture_docs.mjs) refreshes textbook
  views in [screenshots/](screenshots/). See [USAGE.md](USAGE.md#refresh-documentation-screenshots).
- [source_me.sh](../source_me.sh) initializes the shell for repository Python commands.
  [pip_requirements.txt](../pip_requirements.txt) lists the site dependencies.
- [deploy-pages.yml](../deploy-pages.yml) is the inactive GitHub Pages workflow seed.

## Build output

The build writes the static site to `dist/`. Edit the textbook Markdown, source records, and
figures under [books/biochem/](../books/biochem/). `dist/`, `tests/_temp/`, `test-results/`,
`LOCAL_ONLY/` and `node_modules/` are ignored working or generated material. The publication
plan stages PDF and EPUB editions under `LOCAL_ONLY/` for upload to GitHub Releases. See
[GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md).

## Documentation

- [CHAPTER_5_MAP.md](CHAPTER_5_MAP.md) matches previous assignments and lecture topics
  to the current protein purification lessons.
- [gallery.md](gallery.md) shows all textbook thumbnails in book order.
- [THUMBNAIL_ART.md](THUMBNAIL_ART.md) sets the drawing and review standards for thumbnails.
- [FILE_FORMATS.md](FILE_FORMATS.md) gives the Markdown, metadata, and asset conventions for pages.
- [YAML_FILE_FORMAT.md](YAML_FILE_FORMAT.md) maps the configuration and metadata a lesson uses.
- [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md) covers PDF and EPUB editions.
- [JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md) covers protein illustrations and 3D views.
- [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md) covers summaries on navigation cards.
- [LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md)
  shows how to write and review the two lesson cards.
- [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) explains navigation, rendering, and credits.
- [INSTALL.md](INSTALL.md) covers Python dependencies. [USAGE.md](USAGE.md) covers edits and previews.
- [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md), and
  [CHANGELOG.md](CHANGELOG.md) record project guidance, design decisions, and changes.

## Where to add work

- Put textbook pages, their assets and their source records in the relevant book branch under
  [books/](../books/). Follow [FILE_FORMATS.md](FILE_FORMATS.md).
- Put editable illustration inputs in [devel/illustrations/](../devel/illustrations/) and their
  rendered lesson figures beside the page that uses them.
- Put build, conversion and maintenance scripts in [devel/](../devel/). Keep an executable's
  usage in [USAGE.md](USAGE.md).
- Put Python tests in [tests/](../tests/) and browser journeys in
  [tests/playwright/](../tests/playwright/). Keep disposable output in `tests/_temp/`.
- Put documentation in [docs/](./), using the existing topic-specific guide where one applies.
