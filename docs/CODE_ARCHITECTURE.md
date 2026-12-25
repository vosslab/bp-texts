# Code architecture

MkDocs Material builds the catalog and *Upper-Level Introductory Biochemistry* from
[books/](../books/) into `dist/`. [FILE_STRUCTURE.md](FILE_STRUCTURE.md) maps the source
directories. [USAGE.md](USAGE.md) shows how to preview edits.

## Textbook pages

- [mkdocs.yml](../mkdocs.yml) sets the source and output directories, defines the navigation tree,
  and configures the theme, Markdown extensions, and shared assets.
- [overrides/main.html](../overrides/main.html) renders introductions for the biochemistry book
  index and pages under `biochem/unit*` and `biochem/ch*`. It uses the page's `description` and
  `thumbnail` front matter. Thumbnail paths resolve relative to the page.
- [overrides/partials/path.html](../overrides/partials/path.html) renders breadcrumbs from the
  navigation tree and the page's topic-only `short_title` metadata.
- [books/assets/textbook.css](../books/assets/textbook.css) styles the lessons.

## Navigation and contents

The book's [subject_index.md](../books/biochem/back/subject_index.md) links to individual pages
and headings. The sidebar follows the navigation tree in [mkdocs.yml](../mkdocs.yml).

On pages handled by the biochemistry template, the first heading under the title can generate
a contents list. It must be an H2 named `Units`, `Chapters`, `Sections`, or `Subsections`. The
page must be the first child of its navigation branch, and the branch must have at least one
more child. The list appears after the H2 and links to the other children, using the first page
of a nested branch as its link. The book index lists units with their chapters. The Material
table of contents links to headings within the current page.
[overrides/main.html](../overrides/main.html)

## Credits

At build time, [devel/textbook_credits.py](../devel/textbook_credits.py) collects standalone
credit comments from local Markdown. The opening `<!-- credit` and closing `-->` each go on their
own line. It follows the biochemistry navigation tree and inserts the records at
`<!-- page-credits -->` in the rendered [books/biochem/credits.md](../books/biochem/credits.md),
where each page's records appear with a link to that page. The comments stay hidden in lessons.
Historical source and license records also live in the book.

## Build and preview

[devel/build_github_pages.sh](../devel/build_github_pages.sh) runs MkDocs and writes
`dist/.nojekyll` after a successful build. [devel/run_web_server.sh](../devel/run_web_server.sh)
builds once and serves the same output directory. The installed Pages workflow uses the build
script to publish that output. Its seed is [deploy-pages.yml](../deploy-pages.yml).
