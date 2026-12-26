# Release history

## Unreleased

### Highlights

- Added 21 local JSmol models in five lessons. Students can rotate a structure, compare
  aligned proteins, inspect membrane components and locate sucrose in its predicted
  binding pocket. [JSmol and PDB imaging](JSMOL_AND_PDB_IMAGING.md).

- Separated the collection catalog from the biochemistry book and kept credits with the book.
- Added unit-first breadcrumbs and navigation cards with short summaries. Unit and chapter
  cards show square illustrations and links to all the topics below them. The muted purple
  theme uses a distinct accent for each unit.
- Reviewed previews for 145 numbered pages. Lessons include summaries for 475 inline headings.
  [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).
- Split sections 1.4.5 and 1.5.1 into four topic pages each, bringing the book to 30 standalone
  subsections.
- Expanded the subject index to 213 terms with 345 links. It has 276 heading links and 69 page-top
  links.
- Replaced four link-only sections and an empty problem page with two lessons and seven Markdown
  practice problems with answers. The pH and buffers lesson includes an animated titration curve.
- Maintain the book in Markdown and host molecular model downloads with their lessons. The
  Credits and licenses page identifies the source authors, works, and applicable section and
  item terms, including noncommercial restrictions and unresolved terms.
  [FILE_FORMATS.md](FILE_FORMATS.md).
- Replaced all 115 unit, chapter, and section thumbnails with original illustrations. The
  [artwork credits](../books/biochem/credits.md#thumbnail-artwork) identify the structure
  records, chemical models, and lesson examples behind the drawings.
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

- Split the former Enzyme Regulation chapter into Chapter 8, Enzyme Inhibition, and Chapter 9,
  Enzyme Allostery, to match Biology Problems. Former Chapters 9-13 become Chapters 10-14.
- Check existing course and bookmark links by topic. Page and asset URLs now use two digits per
  numeric component, as in `ch07/07.02.03/` and `ch07/07.02.03_assets/`. The subject index links
  to current destinations.
  [../books/biochem/back/subject_index.md](../books/biochem/back/subject_index.md)
- Use the standalone subsection URLs for topics split from sections 1.4.5 and 1.5.1. The parent
  sections link to each topic page on their cards. [FILE_FORMATS.md](FILE_FORMATS.md).
- Biology Problems homework is available as a separate collection. The textbook retains its
  existing Markdown exercises.
