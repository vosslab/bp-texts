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

## Student edition

### Current reference requirements

Students use the book to find specific information. The reference hierarchy is unit, chapter,
section, and subsection. Units link to chapters, chapters to sections, and sections to separate
subsection pages. Authored contents headings use simple numbered links. Each page has full named
breadcrumbs, and the subject index links directly to relevant headings. Inline subsections use
the existing MkDocs table of contents. Each destination shows its thumbnail and summary.

The earlier rendered-page preview checks below document the previous menu design and its output.
They are historical checks, not evidence that the current reference requirements have been
implemented or verified.

### Workstream evidence

- The source recovery agent checked 138 pages after finding that the PDF import omitted web
  descriptions from the overview. The comparison records 81 recovered LibreTexts descriptions
  and 57 gaps. See `LOCAL_ONLY/student-sources/comparison.html`,
  `LOCAL_ONLY/student-sources/libretexts_summaries.json`, and
  `LOCAL_ONLY/student-sources/libretexts_summary_gaps.json`.
- Five pairs of artwork and reading agents covered chapters 1-3, 4-5, 6-9, 10-12, and 13-14 in
  parallel. The corresponding artwork slices included unit 1 with chapters 1-3, unit 2 with
  chapters 6-9, unit 3 with chapters 10-12, and unit 4 with chapters 13-14.
- The editorial agent integrated summaries and source credits. The layout agent integrated
  thumbnails, breadcrumbs, reading menus, and expandable learning goals into the MkDocs theme.
- Specification and quality review fixes covered source credits on five landing pages, nine figure
  alt descriptions, scientific notation in menu previews, and corrected headings with retained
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

### Build and verification

- The strict and production builds passed with `source source_me.sh && python3 -m mkdocs build --strict`
  and `./devel/build_github_pages.sh`. The built output check covered 154 HTML documents,
  including 138 hierarchy pages, 483 inline summaries, 620 linked previews, 115 thumbnails,
  and 60 learning goals disclosures. It verified 32,239 local `href` and `src` references,
  3,101 fragment references, and 687 breadcrumb links. See `LOCAL_ONLY/student-review/final.log`.

  ```bash
  source source_me.sh && python3 LOCAL_ONLY/student-review/verify.py
  ```

- The local preview build passed. The preview check verified 31,758 local references across 152
  biochemistry pages and 620 menu links.

  ```bash
  source source_me.sh && python3 -m mkdocs build --strict --no-directory-urls --site-dir LOCAL_ONLY/student-preview
  ```
- Pytest used temporary filesystem discovery and reported 3,979 passed and one skip for the empty
  `test_init_files` parameter set. See `LOCAL_ONLY/student-tests/pytest-filesystem.log`.

  ```bash
  source source_me.sh && python3 LOCAL_ONLY/student-tests/run_pytest_filesystem.py -q -rs tests/ tests/test_embedded_html.py
  ```

- No browser was launched and no deployment was performed. One helper reported running a read-only
  `git diff` in violation of the owner-only Git instruction. No staging, commit, or push occurred.
