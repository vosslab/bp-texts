# BP Texts workstream ledger

## Earlier import and review

The BP Texts catalog links to Upper-Level Introductory Biochemistry, an independent textbook in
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
| Proofreading review | Review lead | 134 of 1,332 eligible PDF pages had under 75 percent seven-word phrase matches. Review tables, images, and edits using `LOCAL_ONLY/biochemistry-import-review/proofreading.tsv`. |
| Browser and deployment | Not performed | The local build was verified. No browser review, push, or deployment was performed. The owner manually installs the root workflow. |

The specification, quality and integration reviews passed. The proofreading list includes
intentional edits and removed controls. The comparison found no substantial drop in phrase
matches between Markdown and HTML.

## Current textbook layout

Students can follow the unit, chapter, section, and subsection hierarchy or go straight to the
subject index. Simple numbered lists appear at contents headings. The theme uses the MkDocs
navigation tree for the links and the native table of contents for headings within each page.
Section 1.2.4 also links from its text to the worked examples in 1.2.4.4 and their practice
problems. The destination page shows its summary and, for units, chapters, and sections,
its square thumbnail.

- The subject index is linked from the book home and sidebar. It has 213 terms under 22 letter
  headings and 345 links, including 277 direct heading links and 68 links to page tops.
- All 137 unit, chapter, section, and standalone subsection pages have topic-only
  `short_title` metadata. Breadcrumbs add numbers automatically, for example `Unit 1: Proteins`,
  `Ch 5: Protein Purification`, and `1.5.8: Affinity Chromatography`. Page headings retain
  their full titles.

### Source ownership

- Layout and styling live in [main.html](../../../overrides/main.html) and
  [textbook.css](../../../books/assets/textbook.css). MkDocs provides the navigation and page metadata.
- Reference links live in [subject_index.md](../../../books/biochem/back/subject_index.md),
  the book home and lesson Markdown, and [mkdocs.yml](../../../mkdocs.yml).
- Breadcrumb topic titles live in page front matter, and [path.html](../../../overrides/partials/path.html)
  renders the numbered labels and icons. The editing conventions are in
  [DESIGN_DECISIONS.md](../../DESIGN_DECISIONS.md#biochemistry-textbook-navigation).

### Current verification

- Specification, quality, and independent integration reviews passed after the index corrections.
  The integration review checked the chapter 5 breadcrumb, the full path to subsection 1.2.4.4,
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
  and 57 gaps. See `LOCAL_ONLY/student-sources/comparison.html`,
  `LOCAL_ONLY/student-sources/libretexts_summaries.json`, and
  `LOCAL_ONLY/student-sources/libretexts_summary_gaps.json`.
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
