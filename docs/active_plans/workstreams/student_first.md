# Student-first textbook workstream

The implementation follows
[student_first_independent_textbook.md](../active/student_first_independent_textbook.md).
`LOCAL_ONLY/student-first-baseline/` preserves the starting files. The comparison below uses the
assembled textbook under `LOCAL_ONLY/student-assembly/candidate/`.

## Milestone results

- **M1 Navigation.** The structure hook supplies cards for 4 units, 14 chapters, 97 sections, and
  30 subsections. The 141 numbered pages below units start their breadcrumbs at the unit. The
  assembly removed 23 old contents headings and 8 saved-anchor lists.
- **M2 Theme.** The masthead uses Biochemistry Lecture purple, and each unit has light and dark
  accents. The 115 thumbnails use the unit palettes. The palette audit checked 40 text pairs and
  4 focus outlines in each mode against the house targets.
- **M3 Attribution.** Each retained page source cites a work by key. The generated credits show
  the applied license for each source and collect item credit comments from beside the figures
  and quotes they cover. The rights review lists records that still need an author or reuse
  decision.
- **M4 Independence.** The book hosts 25 supplemental assets, including 21 iCn3D models. The
  candidate omits seven historical pages. Copies of the two retired PDF importer scripts are in
  `LOCAL_ONLY/retired-importer/`.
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
- Remove the seven historical source pages and their unused assets, and the two retired PDF
  importer scripts, using the retirement handoff.
- Review the local preview in both color modes and run the local release gates. The owner handles
  Git, publication, and archiving the plan.
- After publication, open a model's alternate-view link from the public book to verify that iCn3D
  can fetch its file.
