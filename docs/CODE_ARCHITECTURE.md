# Code architecture

MkDocs Material builds the catalog and *Upper-Level Introductory Biochemistry* from
[books/](../books/) into `dist/`. [FILE_STRUCTURE.md](FILE_STRUCTURE.md) maps the source
folders. [USAGE.md](USAGE.md) shows how to preview edits.

## Structure and rendering

[mkdocs.yml](../mkdocs.yml) defines the navigation tree, theme, Markdown extensions, and shared
assets. At `on_files`, the structure hook turns `extra.lesson_redirects` into static HTML links
to moved lessons in the same book. It checks for path conflicts and uses relative URLs for
both web and offline builds. These files stay out of navigation and search.

At `on_env`, after MkDocs reads the page metadata, the structure hook classifies pages by
their source paths and walks the navigation tree in order. The path supplies the displayed
number, so `ch02/02.05.md` gives section 2.5. The hook tracks the unit separately through
navigation for grouping, breadcrumbs, and colors. It validates that each numbered
page is in the correct branch and reports the source path when required metadata is missing.
[devel/textbook_structure.py](../devel/textbook_structure.py).

The hook passes each page's book, level, number, unit, breadcrumb trail, children, and presentation
metadata to the templates in `textbook_pages`, keyed by source path.

- At `on_page_content`, the structure hook inserts the lesson thumbnail inside Learning
  Objectives when the page declares artwork. The heading and list come from Markdown.
- [overrides/main.html](../overrides/main.html) renders the title, child cards and lesson
  and supplies the book and unit to the stylesheet. Within a book, the header logo returns
  to its home. The catalog remains in the sidebar.
- [overrides/partials/textbook-cards.html](../overrides/partials/textbook-cards.html) renders
  direct children in navigation order. Unit and chapter cards include images and links to
  every child of the card's page. Section cards reuse the lesson thumbnail inside the
  title link. Subsection cards use the same layout when artwork is available. Every card
  includes the page number, title and summary. The summary appears only on this card.
- [overrides/partials/path.html](../overrides/partials/path.html) renders the unit-first trail
  for chapter, section, and subsection pages.

The sidebar uses the same navigation tree. Material's page table of contents links to headings on
the current page. The [subject_index.md](../books/biochem/back/subject_index.md) offers another
route to pages and headings.

## Textbook styles

[mkdocs.yml](../mkdocs.yml) loads the stylesheets in order through `extra_css`.

- [textbook.css](../books/assets/textbook.css) sets the font, shared dimensions, link
  defaults, thumbnail frame and keyboard focus indicators.
- [textbook-navigation.css](../books/assets/textbook-navigation.css) handles the header,
  search, sidebar and breadcrumbs.
- [textbook-catalog.css](../books/assets/textbook-catalog.css) lays out book covers and descriptions.
- [textbook-reading.css](../books/assets/textbook-reading.css) handles learning cards,
  lesson text, captions and molecular model links.
- [textbook-cards.css](../books/assets/textbook-cards.css) shares the grid and typography
  across levels and groups each level's layout rules together.
- [textbook-colors.css](../books/assets/textbook-colors.css) defines the light, dark and
  unit palettes and applies forced-color overrides after the component styles.
- [textbook-print.css](../books/assets/textbook-print.css) sets print colors and page breaks.

## Equations

The [Arithmatex configuration](../mkdocs.yml) protects explicit TeX from Markdown parsing.
At `on_page_content`, [textbook_math.py](../devel/textbook_math.py) converts its inline
and block wrappers to native MathML. A cached QuickJS context runs Temml and its mhchem
extension during the build. Invalid TeX stops the build with the lesson path and expression.
See the [authoring examples](FILE_FORMATS.md#equations-and-chemical-reactions).

The [vendored package](../devel/vendor/temml-0.14.1.tgz) is the unmodified
[Temml 0.14.1 npm archive](https://registry.npmjs.org/temml/-/temml-0.14.1.tgz).
It contains the MIT license and the upstream mhchem notices. When updating the archive,
verify its SHA-512 digest against the registry integrity field and update the hook's path.
At `on_files` the hook supplies the local stylesheet, font and license under `assets/temml/`.
The browser displays the math directly. The accessibility script makes wide displays
keyboard scrollable when they exceed the available width.

## Molecular models

At `on_files`, [textbook_models.py](../devel/textbook_models.py) validates annotated PDB
links, generates a viewer beside each model and expands the lesson controls before Markdown
resolves links. The [template](../overrides/partials/molecule.html) receives only the named
scenes selected from [molecular_views.yml](../devel/molecular_views.yml). New models can
share a view or supply new selections without changing the browser code.

The [viewer controller](../books/assets/molecules/viewer.js) loads the pinned runtime from
the same site. One HTML5 canvas owns the coordinates for the lifetime of the page. A scene
change resets its camera and representations. Switching to the still hides the canvas and
preserves its current orientation. The static links work without scripting. The viewer
opens at a relative URL and returns to the model anchor in the originating lesson.
[JSmol and PDB imaging](JSMOL_AND_PDB_IMAGING.md).

## Works and credits

[devel/textbook_credits.py](../devel/textbook_credits.py) reads each book's `sources.yml` at `on_nav`
and matches `sources` entries in page front matter to the work keys. It combines each work's
authors, title, and URL with the cited section and applicable license, then adds the page's
multiline item credit comments. The hook follows the book's navigation order and inserts the
result at `<!-- page-credits -->` in [books/biochem/credits.md](../books/biochem/credits.md).
The registry is a build input.
[FILE_FORMATS.md](FILE_FORMATS.md).

## Build and preview

[devel/build_github_pages.sh](../devel/build_github_pages.sh) runs MkDocs and writes `dist/.nojekyll`
after a successful build. [devel/run_web_server.sh](../devel/run_web_server.sh) builds once and serves
that output. The installed [Pages workflow](../.github/workflows/deploy-pages.yml) runs
the same build script and publishes `dist/`. The inactive seed stays at the root.
[deploy-pages.yml](../deploy-pages.yml).

## Testing and verification

[tests/](../tests/) contains Python checks for source layout, textbook navigation, links,
credit records, Markdown links, style rules and developer scripts. The Playwright journeys in
[tests/playwright/](../tests/playwright/) exercise the built book, cards and molecular viewer.
[devel/run_playwright_tests.sh](../devel/run_playwright_tests.sh) starts the static-site
server needed by those browser checks. The project records temporary test reports under
`tests/_temp/`, which is ignored.

The local Pages build checks the artifact before deployment.
[GITHUB_PAGES_STYLE.md](GITHUB_PAGES_STYLE.md) describes the Pages-specific checks.

## Extension points

- Add a book branch and its reading order in [mkdocs.yml](../mkdocs.yml), then give it local
  Markdown, assets and a `sources.yml` registry under [books/](../books/).
- Add a textbook page through the path and front-matter conventions in
  [FILE_FORMATS.md](FILE_FORMATS.md). The structure hook uses these records to supply its card,
  thumbnail and breadcrumb data.
- Add source works and page citations through [books/biochem/sources.yml](../books/biochem/sources.yml)
  and the page's front matter. The credits hook validates and publishes them.
- Add a molecular scene through [devel/molecular_views.yml](../devel/molecular_views.yml) and the
  lesson's annotated PDB link. The model hook produces its viewer page during the build.
- Add an edition download through the release workflow in
  [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md). PDF and EPUB generation and
  download buttons remain planned work.

