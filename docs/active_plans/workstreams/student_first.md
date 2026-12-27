# Student-first textbook workstream

The implementation follows
[student_first_independent_textbook.md](../active/student_first_independent_textbook.md).
`LOCAL_ONLY/student-first-baseline/` preserves the starting files. The comparison below uses the
assembled textbook under `LOCAL_ONLY/student-assembly/candidate/`.

## Milestone results

The [JSmol workstream](jsmol.md) covers local molecular views, static artwork and the
student controls for exploring structures from these lessons.

- **M1 Navigation.** The initial assembly had 97 sections and 30 standalone subsections.
  The [Chapter 5 revision](../../CHAPTER_5_MAP.md) brings the totals to 90 sections and
  37 standalone subsections. The 141 numbered pages below units start their breadcrumbs at the unit. The
  assembly removed 23 old contents headings and 8 saved-anchor lists.
- **M2 Theme.** The masthead uses Biochemistry Lecture purple, and each unit has light and dark
  accents. The 115 thumbnails use the unit palettes. The palette audit checked 40 text pairs and
  4 focus outlines in each mode against the house targets.
- **M3 Attribution.** Each retained page source cites a work by key. The generated credits show
  the applied license for each source and collect item credit comments from beside the figures
  and quotes they cover. The rights review lists records that still need an author or reuse
  decision.
- **M4 Independence.** The book hosts 21 coordinate files and 19 saved views. The taste lesson
  pairs a Goodsell overview of TAS1R3 with labeled contact diagrams. The book omits seven
  historical pages. The PDF importer remains available for local review outside published content.
- **M5 Summaries.** All 145 numbered pages have a reviewed description. The candidate changes 121
  descriptions from the baseline. The editing guide describes how to write a description that
  helps a student choose a page. [SUMMARY_WRITING_GUIDE.md](../../SUMMARY_WRITING_GUIDE.md)
- **M6 Closeout.** The documentation describes the current navigation, palette, and source
  records. Permanent tests cover structure, the link policy, and the path to a lesson and back
  through the breadcrumbs.

## Owner handoff

- Review source records with unresolved authorship or license terms before deciding whether to
  seek permission, rewrite, or omit the affected material.
  [biochemistry_source_review.md](../reports/biochemistry_source_review.md)
- Review the local preview in both color modes and run the local release gates. The owner handles
  Git, publication, and archiving the plan.
- After publication, download a PDB and its matching saved view from the public book and
  confirm that iCn3D restores the selection.

### Historical pages

The seven retired pages and their two illustrations matched the preserved source copies in
`LOCAL_ONLY/student-first-baseline/`. They now reside in `LOCAL_ONLY/retired-book-matter/`
outside the published book. The original licensing reports remain available there. The
[credits page](../../../books/biochem/credits.md) covers the current edition. The optional
PDF importer remains in `devel/`.
