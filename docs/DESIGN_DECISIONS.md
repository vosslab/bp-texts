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

### Build equations as MathML

**Decision.** Write equations in TeX and render them to MathML with local Temml and mhchem
during the Python Pages build.

**Why.** Fractions, simultaneous indices and aligned derivations lose meaning when flattened
into prose. Static MathML works offline, in print and with browser scripting disabled.

**Consequence.** Keep delimiters explicit so concentration brackets and prices survive.
Preview imported equations against the source. A renderer can only typeset the terms that
survived conversion.

**Owner.** [devel/textbook_math.py](../devel/textbook_math.py),
[FILE_FORMATS.md](FILE_FORMATS.md#equations-and-chemical-reactions)

### Python Pages build

**Decision.** Build the MkDocs site with the Python packages in
[pip_requirements.txt](../pip_requirements.txt). Install them with
`source source_me.sh && python3 -m pip install -r pip_requirements.txt`. Run the local preview with
[devel/run_web_server.sh](../devel/run_web_server.sh). The canonical build command is
[devel/build_github_pages.sh](../devel/build_github_pages.sh). It writes the complete site to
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

**Decision.** Maintain *Upper-Level Introductory Biochemistry* in local Markdown and assets.
Host molecular model downloads alongside the corresponding lessons.

**Why.** Editors can revise lessons, check source records, and preview figures and models from the
same source tree. Download links can point directly to the files used in class.

**Consequence.** Edit lessons and exercises in Markdown. Link to a local lesson when it covers the
topic, and cite original authors and editions in the book's source records. Keep model coordinates
and saved views in their documented separate files.

**Owner.** [books/biochem/](../books/biochem/) and [FILE_FORMATS.md](FILE_FORMATS.md).

### Downloadable textbook editions

**Decision.** Compile PDF and EPUB 3 editions locally from the same Markdown, navigation,
illustrations and credits as the website. Publish each edition as versioned
[GitHub Release assets](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).
GitHub Pages serves the reading interface and links to the files.

**Why.** A trial PDF of the complete biochemistry book occupied about 240 MiB. Building once
per edition keeps large binaries out of repository history and the Pages deployment. Students
can download a ready-to-read copy without rendering thousands of illustrations on their devices.

**Consequence.** Keep publication separate from routine site builds. Link each book, unit and
chapter to the corresponding files for a published edition. Preserve earlier releases so an
instructor can keep assigning a particular edition as the web text evolves.

**Owner.** [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md).

### WebP local raster artwork

**Decision.** Use WebP at quality 95 or 90 for local raster illustrations and animations in
`books/`. Use SVG for vector artwork. Store iCn3D coordinates and saved views separately from
the picture.

**Why.** Image conversion can discard the model data that iCn3D appends to an exported PNG.
Students can download the coordinates and restore the view even if the picture changes.

**Consequence.** Each figure serves a teaching purpose. Use a Goodsell illustration for a
structural overview and keep a labeled view when students need to identify specific contacts.
The PDB supplies coordinates for a molecular viewer. Include a saved view only when it helps
students reproduce a particular selection or orientation. A model download can reuse the
lesson's existing illustration.

**Owner.** [FILE_FORMATS.md](FILE_FORMATS.md) and [books/](../books/).

### Interactive molecular views

**Decision.** Open a separate, local JSmol page when a student chooses **Explore in 3D**.
Keep the PDB download and any original iCn3D selection with the lesson.

**Why.** A lesson can include many structures. Students reading it need the figures
immediately and can choose which coordinates to load. A ribbon alone would hide the lipid
and carbohydrate models. Each view selects the relevant parts of the actual PDB.

**Consequence.** The build packages the local HTML5 runtime once. An annotated link
selects a reviewed set of scenes. Authors can change the model, camera or question
independently of the shared controls. The WebP and download remain usable if loading fails.

**Owner.** [JSmol and PDB imaging](JSMOL_AND_PDB_IMAGING.md) and
[the model hook](../devel/textbook_models.py).

### Book URL structure

**Decision.** Use `/bp-texts/` as the catalog. Give each book a short directory under `books/` with
its own pages, assets, and credits. The biochemistry book publishes at `/bp-texts/biochem/`.
Biology Problems remains a separate homework collection. Instructors set course reading sequences.

**Why.** A catalog makes books discoverable. Short, stable book paths are easy to assign and share.

**Consequence.** Give each book its own navigation branch. Add a book directory when its content
is ready. Keep chapter directories alongside unit directories so a chapter move preserves its URLs.

**Owner.** [mkdocs.yml](../mkdocs.yml), [books/index.md](../books/index.md), and [books/](../books/).

### Textbook structure hook

**Decision.** Classify book pages by source path and derive their hierarchy from MkDocs navigation
in one hook. Use chapter-first numbering throughout the book. For example, the breadcrumb
for Buffer Systems reads `Unit 1: Proteins > Ch 2: Chemistry of Water > 2.5: Buffer Systems`.

**Why.** Keeping the hierarchy in one place lets cards, breadcrumbs, and book-level styling use
the same interpretation of a page. Moving a chapter between units leaves its lesson numbers
and URLs stable.

**Consequence.** Use the numbered paths in [FILE_FORMATS.md](FILE_FORMATS.md). Put an overview
first in its branch and order its children in [mkdocs.yml](../mkdocs.yml). Build errors identify
paths and required metadata to fix.

**Owner.** [devel/textbook_structure.py](../devel/textbook_structure.py).

### Protein purification

**Decision.** Organize Chapter 5 around strategy and yield, sample preparation,
chromatography, gel electrophoresis, and assays.

**Why.** The opening defines what counts as a successful purification. Each separation
method belongs with the principles that explain its results. Assays close the chapter
because they let students check how much active protein they recovered.

**Consequence.** Keep individual column and gel methods available as assignable subsections.
Use the [reading and assignment guide](CHAPTER_5_MAP.md) to match the lecture order or
update an older reading list.

**Owner.** [Chapter 5](../books/biochem/ch05/index.md) and [mkdocs.yml](../mkdocs.yml).

### Cards and unit-first breadcrumbs

**Decision.** Give each level a distinct card in the [card stylesheet](../books/assets/textbook-cards.css).
Unit cards pair a large title with a chapter list. Chapter cards put the artwork on the
right and align the chapter label with the section list. Section cards put the artwork on
the left and the number above the title. Each heading links the artwork, number and full
title together. The summary has its own row. A final unpaired section can use the adjacent
column for its summary on wide screens. Subsections use a compact number and optional image.

Place child cards before the lesson text. Start breadcrumbs at the unit on chapter and deeper
pages. Keep unit numbers and names visible and send the book header logo to the book home.

**Why.** Students use the book to look up a topic. Card summaries help them choose a page. The
breadcrumbs and subject index give direct routes among related topics.

**Consequence.** Keep child cards in navigation order and adapt their columns to the viewport.
Use the full page title on cards and a topic-only `short_title` for breadcrumbs. Set thumbnails on unit, chapter,
and section pages. Show each page's `summary` only on its parent card. Inline subsections
start directly with the content. On lessons, put the thumbnail on the right of Learning
Objectives. Use Material's table of contents for headings within each page.
[SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).

**Owner.** [overrides/main.html](../overrides/main.html), [overrides/partials/](../overrides/partials/),
and [books/biochem/](../books/biochem/).

### Book and unit colors

**Decision.** Use `#6B638F` as the book's base purple, with `#A719DB` for small highlights. Use
separate, related unit accents, with light and dark mode values in the shared stylesheet.

**Why.** The palette connects the book to Biochemistry Lecture. Unit accents reinforce the
numbered labels and help students recognize where they are when browsing.

**Consequence.** Change the CSS tokens to revise shared colors and retain readable combinations
in each theme. Keep unit context in the text labels. [REPO_COLOR_PALETTE.md](REPO_COLOR_PALETTE.md).

**Owner.** [books/assets/textbook-colors.css](../books/assets/textbook-colors.css).

### Works registry and item credits

**Decision.** Give each book a works registry of titles, authors, URLs, and documented license
terms. Cite the work and section in page front matter. Record the source section's own
license there when verified, even when it matches the work. Keep standalone
`<!-- credit` comments beside retained figures,
exercises, and other individual items. Collect both forms on the book's Credits and licenses page.

**Why.** Shared work metadata keeps attribution consistent across pages. Section overrides and
local item credits preserve details that can differ within an edition or lesson.

**Consequence.** Record the authors and the terms of the source section or verified edition.
Preserve noncommercial labels and their versions. Record `license not stated` and flag unresolved
terms for review. Retain attribution as long as the source material remains in the book. Keep
teaching references near their scientific discussion. Name artwork for its subject. Scientific
notation and PDB identifiers can appear in artwork names when they describe the content.

Use materials that permit sharing adaptations throughout the repository. For existing
sources with missing or conflicting terms, distinguish the volume notice from the
individual section's status. Keep links to the corresponding LibreTexts pages in the
[source review](active_plans/reports/biochemistry_source_review.md) so instructors can
check them without depending on the former host to read the book.

**Owner.** [devel/textbook_credits.py](../devel/textbook_credits.py),
[books/biochem/sources.yml](../books/biochem/sources.yml), and [FILE_FORMATS.md](FILE_FORMATS.md).
