# Design decisions

<!-- VENDORED HEADER: START -->
Record each durable decision about how this code and repository are shaped, once it is settled, with
the reasoning a later reader needs. Guidance Neil Voss states belongs in
[HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), dated history in `docs/CHANGELOG.md`, open discussion in
`docs/active_plans/decisions/`. [PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

Write each decision as a level-three heading with these four fields. `Owner` names the
authoritative code or contract document.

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
[`devel/build_github_pages.sh`](../devel/build_github_pages.sh). It writes the complete site to
`dist/`. The inactive root workflow seed uploads that same directory. Preview and site tests use
the built `dist/` output.

**Why.** MkDocs handles the site's ordinary JavaScript, and one output directory keeps local
preview and the Pages artifact aligned.

**Consequence.** Keep the Pages build, local preview, and site tests pointed at `dist/`. Run
release checks locally. The inactive workflow seed installs Python dependencies, builds,
uploads, and publishes the site when a human installs it.

**Owner.** [devel/build_github_pages.sh](../devel/build_github_pages.sh),
[devel/run_web_server.sh](../devel/run_web_server.sh),
[devel/run_playwright_tests.sh](../devel/run_playwright_tests.sh), [mkdocs.yml](../mkdocs.yml),
and [deploy-pages.yml](../deploy-pages.yml)

### Independent Markdown textbook

**Decision.** Maintain the textbook as an independent fork in [books/biochem/](../books/biochem/).
The Markdown and local assets are the live sources for editing, building, and publishing.

**Why.** Local sources let editors revise the book and preserve working lessons and credits as the
source editions change.

**Consequence.** Edit lessons and exercises directly in Markdown. Preserve identifying details and
license terms for retained material in local credits without links to LibreTexts source pages.

**Owner.** [books/biochem/](../books/biochem/)

### Book URL structure

**Decision.** Use `/bp-texts/` as the catalog and give each book one short directory
directly under `books/`. The independent biochemistry book is titled "Upper-Level Introductory
Biochemistry" and uses `books/biochem/`, which publishes at `/bp-texts/biochem/`. A future genetics
book can use `books/genetics/` and publish at `/bp-texts/genetics/`. Keep each book's source credits
and license terms with that book. Biology Problems is a separate homework collection. Leave lecture
sequencing to instructors.

**Why.** A catalog makes multiple books discoverable while short, stable book paths are easy to
share. Keeping course scheduling outside the book leaves its content usable independently.

**Consequence.** Keep each book's pages and assets together in its short directory, and use the
catalog to link to books. Add a directory only when the book has real content.

**Owner.** [mkdocs.yml](../mkdocs.yml), [books/index.md](../books/index.md),
[books/biochem/index.md](../books/biochem/index.md), and the per-book Markdown files under
[books/](../books/)

### Biochemistry textbook navigation

**Decision.** Organize the textbook as unit, chapter, section, and subsection. Make navigation
reference-first, with direct routes to topics and their place in the hierarchy. Leave lesson
sequencing to instructors. Render numbered links at contents headings using the MkDocs navigation
tree. Use icon breadcrumbs and the native table of contents for headings within a page. Link the
subject index from the book home and sidebar. Index entries link directly to relevant pages or
headings. Render page introductions in the Jinja theme from Markdown metadata, with a summary and
a thumbnail where provided.

**Why.** Students look up specific textbook information and need to know where a topic lives.
Numbered links and breadcrumbs expose its place in the hierarchy, while the subject index
provides direct routes to topics.

**Consequence.** Keep chapter URLs stable and chapter directories alongside unit directories.
Give each unit, chapter, section, and standalone subsection a topic-only `short_title` in YAML.
Breadcrumbs add the displayed number automatically, with unit labels such as `Unit 1: Proteins`,
chapter labels such as `Ch 5: Protein Purification`,
and section or subsection labels such as `1.5.8: Affinity Chromatography`. Keep existing H1 titles
unchanged. For a contents list, use `Units`, `Chapters`, `Sections`, or `Subsections` as the
first H2. Contents links use the book's displayed numbering. A section can also link to a
standalone subsection from its text, as section 1.2.4 does for the worked examples in 1.2.4.4.
Keep page summaries in YAML front matter under `description: >-`. Set square thumbnails on
unit, chapter, and section pages with `thumbnail: thumbnails/subject.svg`, relative to the
Markdown file. Keep inline subsection summaries beneath their headings. Keep source attribution in
standalone credit comments collected for the Credits and licenses page.

**Owner.** [mkdocs.yml](../mkdocs.yml), [overrides/main.html](../overrides/main.html),
[overrides/partials/path.html](../overrides/partials/path.html),
[books/assets/textbook.css](../books/assets/textbook.css), and the Markdown under
[books/biochem/](../books/biochem/), including [subject_index.md](../books/biochem/back/subject_index.md).

### Durable external credits and artwork names

**Decision.** Keep each external author's name, source details, and applicable license terms in a
standalone multiline `<!-- credit` block ending in `-->` beside its Markdown content. The build
collects these records on the book's Credits and licenses page. Do not credit the project or agents.
Keep teaching references near the relevant scientific discussion. Do not put
license details in lessons, learning-goal provenance, or visible footers. Keep genuine figure
numbers in prose or source notes when they help identify the material. Give artwork files
descriptive basenames without figure or page numbers. Scientific notation and PDB identifiers may
remain in artwork names when they describe the content.

**Why.** Standalone source records preserve durable attribution as lessons change, while collecting
them on one page keeps source and license details available without interrupting student reading.
Descriptive artwork names remain meaningful when figures move or their numbering changes.

**Consequence.** When a partial revision changes retained source material, update its attribution.
Retire a credit only when its material is fully replaced. Preserve separate credits for retained
items. Name artwork for its scientific subject. Omit source PDF, page, and figure numbers from
artwork filenames.

**Owner.** [devel/textbook_credits.py](../devel/textbook_credits.py) and source comments in the
Markdown under [books/biochem/](../books/biochem/).
