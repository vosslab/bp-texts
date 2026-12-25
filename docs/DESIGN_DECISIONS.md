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
[pip_requirements.txt](../pip_requirements.txt). The canonical build command is
[devel/build_github_pages.sh](../devel/build_github_pages.sh); it writes the complete site to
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

### Optional LibreTexts importer

**Decision.** Keep [devel/import_libretexts.py](../devel/import_libretexts.py) as an optional,
one-time draft tool for the original import. The live textbook is edited in its Markdown source;
building or publishing the site does not invoke the importer or regenerate textbook content.

**Why.** The importer helped create the initial editable conversion, while later textbook work
needs direct editorial control over those source files.

**Consequence.** Treat generated drafts as material for review and move accepted edits into the
book's Markdown sources. Keep the importer out of the Pages build and routine content workflow.

**Owner.** [devel/import_libretexts.py](../devel/import_libretexts.py) and the Markdown sources
under [books/biochem/](../books/biochem/)

### Book URL structure

**Decision.** Use `/bp-texts/` as the BP Texts catalog and give each book one short directory
directly under `books/`. The independent biochemistry book is titled "Upper-Level Introductory
Biochemistry" and uses `books/biochem/`, which publishes at `/bp-texts/biochem/`; a future genetics
book can use `books/genetics/` and publish at `/bp-texts/genetics/`. Biology Problems is a separate
homework collection, with each question stored alongside its corresponding chapter. Course slides
direct students to textbook readings; neither resource organizes its content by lecture order.

**Why.** A catalog makes multiple books discoverable while short, stable book paths are easy to
share. Keeping course scheduling outside the book leaves its content usable independently.

**Consequence.** Keep each book's pages and assets together in its short directory, and use the
catalog to link to books. Add a directory only when the book has real content.

**Owner.** [mkdocs.yml](../mkdocs.yml), [books/index.md](../books/index.md),
[books/biochem/index.md](../books/biochem/index.md), and the per-book Markdown files under
[books/](../books/)

### Biochemistry chapter structure

**Decision.** Match biochemistry textbook chapters with BPW chapters as follows: Unit 1, Proteins,
has chapters 1-5; Unit 2, Enzymes, has chapters 6-9; Unit 3, Macromolecules, has chapters 10-13;
and Unit 4, Other, includes chapter 14, Cell Signaling and the Senses. Enzymes includes 2.8 Enzyme
Inhibition and 2.9 Enzyme Allostery. Display references as unit.chapter.section.subsection,
omitting trailing levels when a reference points to a chapter or section; chapter 14 is displayed
as `4.14`.

**Why.** Continuous chapter numbers and matched homework chapters make both independent resources
easy to assign together while unit numbers make the four broader groups clear.

**Consequence.** Keep chapter pages under stable `ch01` through `ch14` directories. Pad each
numeric component in page and asset paths to two digits, such as `ch08/08.02.md`,
`ch07/07.02.03.md`, and their matching `_assets/` directories; keep displayed labels unpadded.
Unit membership stays in navigation and display labels rather than the URL path.

**Owner.** [devel/import_libretexts.py](../devel/import_libretexts.py),
[books/biochem/index.md](../books/biochem/index.md)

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
