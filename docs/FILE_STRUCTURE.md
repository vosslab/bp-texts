# File structure

## Book source

```text
books/
+- index.md                  Catalog
+- assets/
|  +- icons/
|  +- fonts/
|  `- textbook.css
`- biochem/
   +- index.md               Book overview
   +- unitNN/
   |  +- index.md            Unit overview
   |  `- thumbnails/*.svg
   +- chNN/
   |  +- index.md            Chapter overview
   |  +- NN.NN.md            Section
   |  +- NN.NN_assets/
   |  +- NN.NN.NN.md         Standalone subsection
   |  +- NN.NN.NN_assets/
   |  `- thumbnails/*.svg    Chapter and section thumbnails
   +- front/
   +- back/
   `- credits.md
```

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
  by name. [books/biochem/credits.md](../books/biochem/credits.md) collects source and license
  information and links to historical records in [books/biochem/front/](../books/biochem/front/)
  and [books/biochem/back/](../books/biochem/back/).

## Site and development files

- [mkdocs.yml](../mkdocs.yml) defines the site navigation, build settings, and Markdown extensions.
- [overrides/](../overrides/) contains the Material templates, including the textbook layout and
  breadcrumbs.
- [books/assets/](../books/assets/) contains shared CSS, fonts, and icons.
- [devel/](../devel/) contains build, preview, PDF import, and maintenance scripts.
  [devel/textbook_credits.py](../devel/textbook_credits.py) assembles page credits during the
  site build.
- [tests/](../tests/) contains Python checks and [tests/playwright/](../tests/playwright/) contains
  browser checks. [package.json](../package.json) defines TypeScript and Playwright tooling.
- [source_me.sh](../source_me.sh) initializes the shell for repository Python commands.
  [pip_requirements.txt](../pip_requirements.txt) lists the site dependencies.
- [deploy-pages.yml](../deploy-pages.yml) is the inactive GitHub Pages workflow seed.

## Build and import output

The build writes the static site to `dist/`. The optional PDF importer defaults to
`LOCAL_ONLY/biochemistry-import-review/`. [.gitignore](../.gitignore) lists both output locations
through their top-level directories. Edit the live textbook Markdown and figures under
[books/biochem/](../books/biochem/).

## Documentation

- [FILE_FORMATS.md](FILE_FORMATS.md) gives the Markdown, metadata, and asset conventions for pages.
- [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) explains navigation, rendering, and credits.
- [INSTALL.md](INSTALL.md) covers Python dependencies. [USAGE.md](USAGE.md) covers edits and previews.
- [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md), and
  [CHANGELOG.md](CHANGELOG.md) record project guidance, design decisions, and changes.
