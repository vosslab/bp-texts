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

### Python-only Pages build

**Decision.** Build the MkDocs site with `pip_requirements.txt`. MkDocs publishes `books/main.js`;
Node utilities remain optional maintainer tools.

**Why.** MkDocs handles ordinary JavaScript files. The site needs no Node dependency installation.

**Consequence.** Local tests, lint, and strict checks stay separate from the Pages build.

**Owner.** [pip_requirements.txt](../pip_requirements.txt) and
[build_github_pages.sh](../build_github_pages.sh)

### PDF imports write to review storage

**Decision.** The LibreTexts importer writes to `LOCAL_ONLY/biochemistry-import-review/` by
default. An explicit `--output` selects another draft destination. Importing is one-way: it creates
new files and leaves existing Markdown and asset directories protected.

**Why.** PDF conversions need local review before their content enters the editable, published
textbook.

**Consequence.** Reviewers check the draft locally and move only working content into
`books/biochem/` for publication.

**Why.** The importer depends on the checkout's fixed chapter tree and snippets, so it is a
repository-specific maintainer command rather than a standalone user utility.

**Owner.** [devel/import_libretexts.py](../devel/import_libretexts.py) and [README.md](../README.md)

### Book URL structure

**Decision.** Give each book one short directory directly under `books/`. The biochemistry book
uses `books/biochem/`, which publishes at `/bp-texts/biochem/`; a future genetics book can use
`books/genetics/` and publish at `/bp-texts/genetics/`.

**Why.** Short, stable paths make each book easy to share and let its real contents serve as its
landing page.

**Consequence.** Keep book pages, assets, and generated contents together in the short directory.
Add a directory only when the book has real content.

**Owner.** [mkdocs.yml](../mkdocs.yml), [books/biochem/index.md](../books/biochem/index.md), and
the per-book Markdown files under [books/](../books/)

### Biochemistry unit and chapter numbering

**Decision.** Use continuous chapter numbers across four units: Unit 1, Proteins, has chapters
1-5; Unit 2, Enzymes, has chapters 6-8; Unit 3, Macromolecules, has chapters 9-12; and Unit 4,
Other, temporarily contains chapter 13, Biochemistry of Our Senses. Display local references as
unit.chapter.section.subsection, omitting trailing levels when a reference points to a chapter or
section.

**Why.** Continuous chapter numbers preserve the source edition's organization while unit numbers
make the course's four broader groups clear.

**Consequence.** Use the unit and chapter numbers in chapter labels and include the unit prefix in
section and subsection references. Store chapter pages under stable `ch01` through `ch13`
directories, with section files such as `ch13/13.6.md`; unit membership stays in navigation and
display labels rather than the URL path.

**Owner.** [devel/import_libretexts.py](../devel/import_libretexts.py),
[books/biochem/reading_map.md](../books/biochem/reading_map.md), and
[books/biochem/index.md](../books/biochem/index.md)

### Imported source names

**Decision.** Keep each imported reading's original PDF filename and source figure names in its
source references.

**Why.** The original names connect the editable Markdown to its source PDF and identify artwork
without relying on local file order.

**Consequence.** Retain source filenames and figure identifiers when editing converted readings.

**Owner.** Imported reading source references under [books/biochem/](../books/biochem/)
