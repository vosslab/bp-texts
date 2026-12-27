# Biochemistry textbook workstream ledger

These dated results describe earlier builds. Use the [current milestones and local checks](../active/student_first_independent_textbook.md)
for new work.

## Chapter 5 consolidation on 2026-12-26

The December 25 split grouped the material inside 5.1 into an introduction, gels,
chromatography and sample preparation. It left twelve sections in Chapter 5. The
[assignment map](../../CHAPTER_5_MAP.md) covers the whole chapter, including the four
former 5.1 subsections. It also records the different reading order for Lecture 04B-H.

- The five sections follow a sample from the initial purification strategy to the final
  assays. Chromatography and gel electrophoresis each have their own section. The fifth
  section ties assay results to yield and specific activity with a worked example.
- Compared the 16 earlier lesson files with the revised pages. All 62 Markdown images,
  19 item credit blocks and 62 heading IDs survive at their mapped destinations.
  The introduction and 5.1 shared one source, now cited once on the combined page.
- Checked the 353 subject-index links and the numbering, breadcrumbs and search entries
  for 141 pages below units. In each strict build, checked 4,205 local references and
  517 fragments from Chapter 5, back matter and credits. Chromium followed all eleven
  retired URLs and the old 5.5 isoelectric focusing link to the lesson in 5.4.2.
- Compared phone and laptop screenshots at baseline, after grouping the cards, after
  revising the titles and after tightening the previews. The first card is the first
  lesson link. The laptop now fits the whole chapter list. Both widths retained the
  original type size and had no horizontal overflow.

| Viewport | First card and link, all passes | Complete cards, baseline to final | Persistent navigation |
| --- | --- | --- | --- |
| 390 x 844 | 274 px (32%) | 3 / 3 / 3 / 3 | 5.7% |
| 1366 x 768 | 220 px (29%) | 8 / 5 / 5 / 5 | 21.1% to 21.0% |

## Chapter numbering on 2026-12-26

- Units organize chapters. The lesson number comes from its path, so Buffer Systems is
  [2.5](../../../books/biochem/ch02/02.05.md) in Unit 1. Existing lesson URLs and heading
  IDs still work. Source figures and exercises retain their own identifiers.
- Checked the titles, breadcrumbs and search entries for 141 pages, all 407 renumbered
  headings, 345 subject-index links and the 14 chapter links into the artwork gallery.
- Compared the earlier labels with three passes shortening chapter, section and subsection
  labels in turn. On the Chapter 2 page the first card title is also the first lesson link.
  The shorter numbers fit the existing layout at both sizes.

| Viewport | First card and link | Complete cards | Persistent navigation |
| --- | --- | --- | --- |
| 390 x 844 | 274 px (32%) | 3 | 5.7% |
| 1366 x 768 | 220 px (29%) | 6 | 21.1% |

## Local fork cleanup on 2026-12-25

- Removed 15 broken Biology Problems embeds and the HTML snippets, JavaScript, and CSS that
  supported them. Chapter indexes introduce and link to sections. Existing Markdown exercises
  remain in the lessons, and Biology Problems remains a separate homework collection.
- References to the Roosevelt University LibreTexts course use local textbook links where
  available. Credit comments preserve source titles, available page IDs, authorship, and
  applicable license terms. The optional LibreTexts importer and editing guides follow this format.
- The Playwright preflight checks for the built textbook stylesheet. The textbook link regression
  test replaces the missing-include check and guards against upstream course URLs throughout the
  book and BPW HTML in chapter indexes. The counts below predate this cleanup.

## Earlier closeout for 2026-12-25

- The instructor adoption guide shows the subject index and buffer example in WebP screenshots.
  Its walkthrough matches the acetate practice question. Supporting guides cover classroom use,
  related projects, local setup, editing, architecture, file layout, formats, troubleshooting, and
  instructor questions. News and release history remain drafts. The human guidance bullets were
  split to fit the required format.
- Credits and licenses collected external source records from 158 Markdown files and 15 practice
  snippets under all 159 other book pages. Lesson search excluded the credits. The source audit
  verified retention of URLs and 2,041 image uses, with four damaged URLs repaired. It added
  missing figure and model links, restored the source for Figure 4.5.11, corrected the X-ray caption
  for Figure 4.5.18, and identified the authors and editor separately for Figures 5.1.20 and 5.1.21.
  The final correction restores the source for 6SDZ and corrects the HET-s model links. The
  optional LibreTexts importer records the license origin, such as a PDF footer, in the same credit
  comment as the source.
- Sections 4.5 and 5.1 originally had four topic pages each. The split preserved 96 figures, summaries,
  and learning goals. Both builds preserved all 32 saved fragments. In desktop Chromium, two
  sample bookmarks highlighted their corresponding topic links.
- The book home, 145 numbered pages, and 475 inline headings have summaries. The inline headings
  include 266 numbered and 209 unnumbered headings. The hierarchy uses 115 thumbnails. The index
  has 213 terms and 345 links, of which 276 lead to headings and 69 lead to page tops.
- After the final model credit corrections, strict production and offline builds passed. The
  verifier checked 33,176 local `href` and `src` references and 2,640 fragments in each build.
  Filesystem-discovery pytest reported 4,063 passed, one empty parametrization skipped, and no
  warnings. Ordinary pytest discovery invokes Git.
- The final credits check found 841 records and 1,167 links, counting each destination once per
  page, with zero mismatches. The original external destinations were retained, with four
  damaged URLs repaired.
- The Chapter 5 consolidation resolved the isoelectric focusing correction in 5.4.1.
  Proteins have a net negative charge above their pI.
- One helper ran `git status --short` in violation of the owner-only Git instruction. No staging,
  commit, or publication occurred.

### Documentation report

- `docset-updater` added [FAQ.md](../../FAQ.md), [FILE_FORMATS.md](../../FILE_FORMATS.md), and
  [TROUBLESHOOTING.md](../../TROUBLESHOOTING.md). `see-also-docs` added
  [RELATED_PROJECTS.md](../../RELATED_PROJECTS.md).
- `setup-install-usage-docs` added [INSTALL.md](../../INSTALL.md) and [USAGE.md](../../USAGE.md).
  `arch-docs` added [CODE_ARCHITECTURE.md](../../CODE_ARCHITECTURE.md) and
  [FILE_STRUCTURE.md](../../FILE_STRUCTURE.md). `news-release-docs` added unreleased drafts in
  [NEWS.md](../../NEWS.md) and [RELEASE_HISTORY.md](../../RELEASE_HISTORY.md).
- `readme-docs` updated [README.md](../../../README.md). The instructor editorial review score
  rose from 69/100 to 92/100, with the largest gain from the worked example and screenshots. The
  README prompt now matches the practice question. `screenshot-docs` added
  [bp_subject_index.webp](../../screenshots/bp_subject_index.webp) and
  [bp_buffer_example.webp](../../screenshots/bp_buffer_example.webp).
- `agents-md-fixer` updated [AGENTS.md](../../../AGENTS.md). The documentation pass also updated
  [HUMAN_GUIDANCE.md](../../HUMAN_GUIDANCE.md), [DESIGN_DECISIONS.md](../../DESIGN_DECISIONS.md),
  [CHANGELOG.md](../../CHANGELOG.md), and this ledger. The review flagged no documents to move or
  delete.

## Earlier import and review

The textbook catalog links to Upper-Level Introductory Biochemistry, an independent textbook in
editable Markdown. Its four units contain 14 chapters. Chapter 8 covers enzyme inhibition and
chapter 9 covers allostery, matching Biology Problems. Readers can choose among 97 sections, 22
subsections on separate pages and 289 subsections within sections. The book links to all 1,927
retained assets. Numbers that appeared as separate images are now text.

| Area | Review status | Current evidence |
| --- | --- | --- |
| Source import | Accepted | 144 PDFs with 1,348 pages retain individual source URLs and mixed terms. |
| Independent lessons | Verified | All 11 PDF prompts are gone. The 133 chapter pages retain 271 source references. Two local lessons and seven worked problems replace five incomplete pages. Checks covered 24 rendered equations. No page embeds a LibreTexts asset. |
| Lesson and question quality | Accepted | 15 chapter-local BPW HTML snippets, 16 questions, and 72 answers passed the non-browser JavaScript harness including resets. |
| README and faculty review | Accepted | All 10 README links returned HTTP 200. The editorial estimate for faculty adoption rose from 43/100 to 94/100. Concrete sample lessons made the largest difference. |
| Site integration | Accepted | Python-only strict and production builds passed with `source source_me.sh && python3 -m mkdocs build --strict` and `./devel/build_github_pages.sh` without Node on PATH. Checks covered 153 navigation entries, 154 HTML files including 404, 28,495 internal links, and 729 breadcrumb links. |
| Test integration | Accepted | Pytest used temporary filesystem discovery to avoid Git. Results were 3,729 passed and one empty parametrization skipped. The missing-include negative check detected both paths. |
| Proofreading review | Review lead | 134 of 1,332 eligible PDF pages had under 75 percent seven-word phrase matches. Review tables, images, and edits using `LOCAL_ONLY/extracted/biochemistry-import-review/proofreading.tsv`. |
| Browser and deployment | Not performed | The local build was verified. No browser review, push, or deployment was performed. The owner manually installs the root workflow. |

The specification, quality and integration reviews passed. The proofreading list includes
intentional edits and removed controls. The comparison found no substantial drop in phrase
matches between Markdown and HTML.

## Earlier textbook layout

Students can follow the unit, chapter, section, and subsection hierarchy or go straight to the
subject index. Simple numbered lists appear at contents headings. The theme uses the MkDocs
navigation tree for the links and the native table of contents for headings within each page.
Section 2.4 also links from its text to the worked examples in 2.4.4 and their practice
problems. The destination page shows its summary and, for units, chapters, and sections,
its square thumbnail.

- The subject index is linked from the book home and sidebar. It has 213 terms under 22 letter
  headings and 345 links, including 277 direct heading links and 68 links to page tops.
- All 137 unit, chapter, section, and standalone subsection pages have topic-only
  `short_title` metadata. Breadcrumbs add numbers automatically, for example `Unit 1: Proteins`,
  `Ch 5: Protein Purification`, `5.3: Chromatography`, and `5.3.4: Affinity Chromatography`.
  Page headings retain their full titles.

### Source ownership

- Layout and styling live in [main.html](../../../overrides/main.html) and
  the [textbook stylesheets](../../CODE_ARCHITECTURE.md#textbook-styles). MkDocs provides the navigation and page metadata.
- Reference links live in [subject_index.md](../../../books/biochem/back/subject_index.md),
  the book home and lesson Markdown, and [mkdocs.yml](../../../mkdocs.yml).
- Breadcrumb topic titles live in page front matter, and [path.html](../../../overrides/partials/path.html)
  renders the numbered labels and icons. The editing conventions are in
  [DESIGN_DECISIONS.md](../../DESIGN_DECISIONS.md#biochemistry-textbook-navigation).

### Earlier layout verification

- Specification, quality, and independent integration reviews passed after the index corrections.
  The integration review checked the chapter 5 breadcrumb, the full path to subsection 2.4.4,
  and all 345 index destinations in both builds.
- The strict MkDocs build, the production Pages build, and the local file-URL build passed. The
  verifier checked 154 HTML files in each of the production and local builds, including 31,802
  local `href` and `src` references, 2,915 fragment references, 137 short titles, 411 numbered
  breadcrumb labels, 483 inline contents links, and 115 square thumbnails. See
  `LOCAL_ONLY/student-review/reference-final.log`.

  ```bash
  source source_me.sh && python3 LOCAL_ONLY/student-review/reference.py dist LOCAL_ONLY/student-preview
  ```

- All 621 summaries and 1,303 retained headings matched the baseline. The build uses the theme
  directly, and the verifier checked the current summaries and thumbnail paths after removal of the
  layout hook and its custom metadata warnings.
- The filesystem-discovery pytest run passed 3,959 tests with one empty parametrization skipped.
  See `LOCAL_ONLY/student-tests/pytest-filesystem.log`.
- Verification used source and generated HTML. Browser review and deployment were not performed.

## Earlier student edition preview

### Workstream evidence

- The source recovery agent checked 138 pages after finding that the PDF import omitted web
  descriptions from the overview. The comparison records 81 recovered LibreTexts descriptions
  and 57 gaps. See `LOCAL_ONLY/extracted/student-sources/comparison.html`,
  `LOCAL_ONLY/extracted/student-sources/libretexts_summaries.json`, and
  `LOCAL_ONLY/extracted/student-sources/libretexts_summary_gaps.json`.
- Five pairs of artwork and editorial agents covered chapters 1-3, 4-5, 6-9, 10-12, and 13-14 in
  parallel. The corresponding artwork slices included unit 1 with chapters 1-3, unit 2 with
  chapters 6-9, unit 3 with chapters 10-12, and unit 4 with chapters 13-14.
- The earlier preview added summaries, source credits, thumbnails, breadcrumbs, linked topic
  previews, and expandable learning goals.
- Specification and quality review fixes covered source credits on five landing pages, nine figure
  alt descriptions, scientific notation in previews, and corrected headings with retained
  link fragments. The sandwich ELISA explanation now describes two antibodies recognizing the same
  antigen, and the chapter 8 and 9 summaries describe reversible uncompetitive binding.
- The artwork review covered 115 square SVGs. The book credits list 25 adapted thumbnails
  representing 28 uses of Servier source artwork. The 72- and 104-pixel librsvg proofs,
  artwork maps, and local design reference paths are recorded in `LOCAL_ONLY/student-proof/ARTWORK.md`.
  Reproduce the proofs with `source source_me.sh && python3 LOCAL_ONLY/student-proof/render.py`.
- Independent integration review passed. It confirmed the counts for hierarchy pages, summaries,
  previews, thumbnails, learning goals disclosures, breadcrumb links, and local references below.
  It also verified 15 practice blocks and 138 linked rows in the local source comparison. The
  final proofreading correction names ethene in the chapter 1 apple-ripening example.

### Historical build and verification

- The strict and production builds passed with `source source_me.sh && python3 -m mkdocs build --strict`
  and `./devel/build_github_pages.sh`. The built output check covered 154 HTML documents,
  including 138 hierarchy pages, 483 inline summaries, 620 linked previews, 115 thumbnails,
  and 60 learning goals disclosures. It verified 32,239 local `href` and `src` references,
  3,101 fragment references, and 687 breadcrumb links. See `LOCAL_ONLY/student-review/final.log`.

  ```bash
  source source_me.sh && python3 LOCAL_ONLY/student-review/verify.py
  ```

- The local preview build passed. The preview check verified 31,758 local references across 152
  biochemistry pages and 620 preview links.

  ```bash
  source source_me.sh && python3 -m mkdocs build --strict --no-directory-urls --site-dir LOCAL_ONLY/student-preview
  ```
- Pytest used temporary filesystem discovery and reported 3,979 passed and one skip for the empty
  `test_init_files` parameter set.

  ```bash
  source source_me.sh && python3 LOCAL_ONLY/student-tests/run_pytest_filesystem.py -q -rs tests/ tests/test_embedded_html.py
  ```

- No browser was launched and no deployment was performed. One helper reported running a read-only
  `git diff` in violation of the owner-only Git instruction. No staging, commit, or push occurred.
