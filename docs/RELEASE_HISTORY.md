# Release history

## Unreleased

### Highlights

- Start lesson numbers with the chapter. Buffer Systems is section 2.5 in Unit 1.
  The cards, breadcrumbs, subject index, and credits use the same numbering.
- Added 21 local JSmol models in five lessons. Students can rotate a structure, compare
  aligned proteins, inspect membrane components and locate sucrose in its predicted
  binding pocket. [JSmol and PDB imaging](JSMOL_AND_PDB_IMAGING.md).
- Separated the collection catalog from the biochemistry book and kept credits with the book.
- Added unit-first breadcrumbs and navigation cards with short summaries. Unit and chapter
  cards show square illustrations and links to all the topics below them. The muted purple
  theme uses a distinct accent for each unit.
- Reviewed previews for 145 numbered pages. Lessons include summaries for 476 inline headings.
  [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).
- Grouped Chapter 5 into five sections with eleven standalone subsections. The book now
  has 90 sections and 37 standalone subsections.
- Expanded the subject index to 218 terms with 278 links to headings and 75 to page tops.
- Replaced four link-only sections and an empty problem page with two lessons and seven Markdown
  practice problems with answers. The pH and buffers lesson includes an animated titration curve.
- Maintain the book in Markdown and host molecular model downloads with their lessons. The
  Credits and licenses page identifies the source authors, works, and applicable section and
  item terms, including noncommercial restrictions and sources with unstated terms.
  [FILE_FORMATS.md](FILE_FORMATS.md).
- Replaced all 115 unit, chapter, and section thumbnails with original illustrations.
  The new chromatography column brings the gallery to 116 illustrations. The
  [artwork credits](../books/biochem/credits.md#thumbnail-artwork) identify the structure
  records, chemical models, and lesson examples behind the drawings.
- Redesigned unit, chapter and section cards with larger thumbnails, distinct layouts and
  compact summaries. The [gallery](gallery.md) presents all 116 illustrations in book order.
- Added [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md), which defines future
  PDF and EPUB edition downloads through GitHub Releases.
- Revised the adoption guide with assignable examples and optional Biology Problems homework.
  Added an instructor FAQ and a guide to companion resources.
  [../README.md](../README.md), [FAQ.md](FAQ.md), and [RELATED_PROJECTS.md](RELATED_PROJECTS.md)
- Documented local setup, editing, and preview.
  [INSTALL.md](INSTALL.md) and [USAGE.md](USAGE.md)

### Notable fixes

- Corrected explanations and exercises on proteins, buffers, enzymes, lipids, membranes,
  transport, and sensory receptors.
- Restored editable equations for catalysis, enzyme kinetics, and binding, replaced number-only
  images with text, and repaired incomplete practice questions using existing figures.
- Improved figure labels, alternative text, and index destinations, and corrected the Chapter 9
  overview.

### Compatibility notes

- Drop the leading unit number from lesson references in syllabi and slides. This numbering
  change preserves existing lesson URLs and heading links.
- Split the former Enzyme Regulation chapter into Chapter 8, Enzyme Inhibition, and Chapter 9,
  Enzyme Allostery, to match Biology Problems. Former Chapters 9-13 become Chapters 10-14.
- Check existing course and bookmark links by topic. Page and asset URLs now use two digits per
  numeric component, as in `ch07/07.02.03/` and `ch07/07.02.03_assets/`. The subject index links
  to current destinations.
  [../books/biochem/back/subject_index.md](../books/biochem/back/subject_index.md)
- Use 5.4.2 for reading protein gels. The old 5.5 address now opens the assays overview.
  See the [Chapter 5 assignment map](CHAPTER_5_MAP.md). Section 4.5 still links to its four
  standalone topic pages.
- Biology Problems homework is available as a separate collection. The textbook retains its
  existing Markdown exercises.
