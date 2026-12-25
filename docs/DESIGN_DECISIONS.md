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

**Owner.** [import_libretexts.py](../tools/import_libretexts.py) and [README.md](../README.md)

### Book URL structure

**Decision.** Give each book one short directory directly under `books/`. The biochemistry book
uses `books/biochem/`, which publishes at `/biochem/`; a future genetics book can use
`books/genetics/` and publish at `/genetics/`.

**Why.** Short, stable paths make each book easy to share and let its real contents serve as its
landing page.

**Consequence.** Keep book pages, assets, and generated contents together in the short directory.
Add a directory only when the book has real content.

**Owner.** [mkdocs.yml](../mkdocs.yml) and the per-book Markdown files under [books/](../books/)
