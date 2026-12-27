# Student-first textbook workstream

The implementation follows
[student_first_independent_textbook.md](../active/student_first_independent_textbook.md).
The original comparison used `LOCAL_ONLY/student-first-baseline/` and
`LOCAL_ONLY/student-assembly/candidate/`. Current checks run on the working textbook.

## Milestone results

The [JSmol workstream](jsmol.md) covers local molecular views, static artwork and the
student controls for exploring structures from these lessons.

- **M1 Navigation.** The initial assembly had 97 sections and 30 standalone subsections.
  The [Chapter 5 revision](../../CHAPTER_5_MAP.md) brings the totals to 90 sections and
  37 standalone subsections. The 141 numbered pages below units start their breadcrumbs at the unit. The
  assembly removed 23 old contents headings and 8 saved-anchor lists.
- **M2 Theme.** The masthead uses Biochemistry Lecture purple, and each unit has light and dark
  accents. The [gallery](../../gallery.md) now has 116 thumbnails. The palette audit checked 40 text pairs and
  4 focus outlines in each mode against the house targets.
- **M3 Attribution.** Each retained page source cites a work by key. The generated credits show
  the applied license for each source and collect item credit comments from beside the figures
  and quotes they cover. The [source review](../reports/biochemistry_source_review.md) identifies
  inherited records with missing terms and links each to the underlying section.
- **M4 Independence.** The book hosts 21 coordinate files and 19 saved views. The taste lesson
  pairs a Goodsell overview of TAS1R3 with labeled contact diagrams. The book omits seven
  historical pages. The PDF importer remains available for local review outside published content.
- **M5 Summaries.** All 145 numbered pages have a reviewed description. The candidate changes 121
  descriptions from the baseline. The editing guide describes how to write a description that
  helps a student choose a page. [SUMMARY_WRITING_GUIDE.md](../../SUMMARY_WRITING_GUIDE.md)
- **M6 Closeout.** The documentation describes the current navigation, palette, and source
  records. Permanent tests cover structure, the link policy, and the path to a lesson and back
  through the breadcrumbs.

## Local closeout

Local verification completed on 2026-12-26. The [milestone checks](../active/student_first_independent_textbook.md#local-verification)
passed all 15 textbook tests and 10 browser tests. Both strict builds and the local Pages
build succeeded. The checks covered source notices, links, SVG references, gallery coverage,
navigation, reading in both themes and molecular downloads.

An independent agent assessed 20 rendered views across the book home, Unit 3, Chapter 13,
section 5.3 and subsection 5.3.4 at phone and desktop sizes in both themes. The long chapter
labels wrapped cleanly. The cards, descriptions and breadcrumbs agreed with their destinations,
and the lesson table stayed within the content column. The compact masthead shortens the book
title on phones, while the heading identifies the current page. No correction was needed.

The [model download check](jsmol.md#local-verification) covers the downloaded state and its
matching coordinates. The [source review](../reports/biochemistry_source_review.md) distinguishes
the original PDF and adapted editions. Missing terms stay visible in the records. This local
assessment does not imply a grant for material with unstated terms.

### Historical pages

The seven retired pages and their two illustrations matched the preserved source copies in
`LOCAL_ONLY/student-first-baseline/`. They now reside in `LOCAL_ONLY/retired-book-matter/`
outside the published book. The original licensing reports remain available there. The
[credits page](../../../books/biochem/credits.md) covers the current edition. The optional
PDF importer remains in `devel/`.
