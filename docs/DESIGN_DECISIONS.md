# Design decisions

<!-- VENDORED HEADER: START -->
Record each durable decision about how this code and repository are shaped, once it is settled, with
the reasoning a later reader needs. Guidance Neil Voss states belongs in
[HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), dated history in `docs/CHANGELOG.md`, open discussion in
`docs/active_plans/decisions/`. [PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

Write each decision as a level-three heading with these four fields. `Owner` names the
authoritative code or contract document, rather than a person.

```markdown
### <decision title>

**Decision.** <the durable direction>

**Why.** <the reason it was chosen>

**Consequence.** <the constraint a future change preserves>

**Owner.** <the authoritative code or contract doc>
```

### Python Pages build

**Decision.** Build the MkDocs site with the Python packages in
[pip_requirements.txt](../pip_requirements.txt). Install them with
`source source_me.sh && python3 -m pip install -r pip_requirements.txt`. Run the local preview with
[`devel/run_web_server.sh`](../devel/run_web_server.sh). The canonical build command is
[`devel/build_github_pages.sh`](../devel/build_github_pages.sh); it writes the complete site to
`dist/`. The inactive root workflow seed uploads that same directory. Preview and site tests use
the built `dist/` output.

**Why.** MkDocs handles the site's ordinary JavaScript, and one output directory keeps local
preview and the Pages artifact aligned.

**Consequence.** Keep the Pages build, local preview, and site tests pointed at `dist/`. Run
release checks locally; the inactive workflow seed only installs Python dependencies, builds,
uploads, and publishes the site when a human installs it.

**Owner.** [devel/build_github_pages.sh](../devel/build_github_pages.sh),
[devel/run_web_server.sh](../devel/run_web_server.sh),
[devel/run_playwright_tests.sh](../devel/run_playwright_tests.sh), [mkdocs.yml](../mkdocs.yml),
and [deploy-pages.yml](../deploy-pages.yml)

### Direct Markdown textbook editing

**Decision.** Treat the Markdown under [books/biochem/](../books/biochem/) as the live textbook
source. Keep [devel/import_libretexts.py](../devel/import_libretexts.py) as an optional one-time
draft tool; building or publishing the site does not invoke it or regenerate textbook content.

**Why.** The importer helped create the initial editable conversion, while later textbook work
needs direct editorial control over those source files.

**Consequence.** Make textbook edits directly in Markdown and keep the importer out of the Pages
build and routine content workflow.

**Owner.** [devel/import_libretexts.py](../devel/import_libretexts.py) and the Markdown sources
under [books/biochem/](../books/biochem/)

### Book URL structure

**Decision.** Use `/bp-texts/` as the BP Texts catalog and give each book one short directory
directly under `books/`. The independent biochemistry book is titled "Upper-Level Introductory
Biochemistry" and uses `books/biochem/`, which publishes at `/bp-texts/biochem/`; a future genetics
book can use `books/genetics/` and publish at `/bp-texts/genetics/`. Keep each book's source credits
and license terms with that book. Biology Problems is a separate homework collection, with each
question stored alongside its corresponding chapter. Neither resource organizes its content by
lecture order.

**Why.** A catalog makes multiple books discoverable while short, stable book paths are easy to
share. Keeping course scheduling outside the book leaves its content usable independently.

**Consequence.** Keep each book's pages and assets together in its short directory, and use the
catalog to link to books. Add a directory only when the book has real content.

**Owner.** [mkdocs.yml](../mkdocs.yml), [books/index.md](../books/index.md),
[books/biochem/index.md](../books/biochem/index.md), and the per-book Markdown files under
[books/](../books/)

### Biochemistry chapter structure

**Decision.** Group the book into four units with icons. Each unit page, such as
[`books/biochem/unit01/index.md`](../books/biochem/unit01/index.md), is an independent entry point.
Chapter directories remain siblings of unit directories so chapter URLs stay stable.

**Why.** Unit pages provide clear navigation entry points while sibling chapter directories keep
chapter links stable as navigation changes.

**Consequence.** Keep chapter directories outside unit directories. Breadcrumbs follow the navigation
in [mkdocs.yml](../mkdocs.yml) through [overrides/partials/path.html](../overrides/partials/path.html).
Each list shows direct children. Numbered four-part H2 headings in a section supply its collapsible
Subsections menu through [overrides/main.html](../overrides/main.html). When a section mixes in-page
and standalone subsections, one explicit `.bp-subsections` list replaces that automatic menu, as in
[section 1.2.4](../books/biochem/ch02/02.04.md). Do not duplicate lists.

**Owner.** [mkdocs.yml](../mkdocs.yml), [overrides/main.html](../overrides/main.html),
[overrides/partials/path.html](../overrides/partials/path.html), and the unit and chapter files
under [books/biochem/](../books/biochem/)

### Chapter-local homework HTML

**Decision.** Store embedded BPW HTML in each chapter's `chNN/bpw/` directory. Reference each file
from Markdown using its path relative to the `books/` include base, such as
`biochem/ch07/bpw/michaelis_menten.html`.

**Why.** Chapter-local paths keep each question with its corresponding chapter, while a shared
include base lets the book's Markdown refer to the embedded files consistently.

**Consequence.** Keep HTML paths valid and check them locally with
[`tests/test_embedded_html.py`](../tests/test_embedded_html.py) using pytest.

**Owner.** [`tests/test_embedded_html.py`](../tests/test_embedded_html.py), [mkdocs.yml](../mkdocs.yml),
and the chapter Markdown and HTML files under [books/biochem/](../books/biochem/)

### Public source credits and artwork names

**Decision.** Credit readings with source-page links and their applicable license terms, without
putting PDF filenames in public credits. Keep genuine figure numbers in prose or source notes when
they help identify the material; give artwork files descriptive basenames without figure or page
numbers. Scientific notation and PDB identifiers may remain in artwork names when they describe
the content.

**Why.** Source-page links give readers a useful path to the material and its terms. Descriptive
artwork names remain meaningful when figures move or their numbering changes.

**Consequence.** Keep source links and license terms with each reading. Name artwork for its
scientific subject, not its source PDF, page, or figure number.

**Owner.** Source references in the Markdown files under [books/biochem/](../books/biochem/) and
their artwork directories.
