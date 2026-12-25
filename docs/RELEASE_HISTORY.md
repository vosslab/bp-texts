# Release history

## Unreleased

### Highlights

- Separated the collection catalog from the biochemistry book and kept credits with the book.
- Added linked breadcrumbs, summaries for 145 numbered pages and 475 inline headings, and 115
  square SVG thumbnails for introductions.
- Split sections 1.4.5 and 1.5.1 into four topic pages each, bringing the book to 30 standalone
  subsections.
- Expanded the subject index to 213 terms with 345 links. It has 276 heading links and 69 page-top
  links.
- Replaced four link-only sections and an empty problem page with two lessons and seven Markdown
  practice problems with answers. The pH and buffers lesson includes an animated titration curve.
- Converted the LibreTexts PDF export to an independently maintained Markdown fork. Local credit
  records preserve source titles, attribution, and license terms alongside the material. The
  book's Credits and licenses page collects the records under Sources by page and stays out of
  lesson search.
  [FILE_FORMATS.md](FILE_FORMATS.md)
- Documented the sources, changes, and reuse terms for 25 adapted thumbnails, including Servier
  Medical Art assets located through Bioicons.
- Revised the adoption guide with assignable examples and optional Biology Problems homework.
  Added an instructor FAQ and a guide to companion resources.
  [../README.md](../README.md), [FAQ.md](FAQ.md), and [RELATED_PROJECTS.md](RELATED_PROJECTS.md)
- Documented local setup, editing, and preview. The optional PDF importer creates review drafts.
  [INSTALL.md](INSTALL.md) and [USAGE.md](USAGE.md)

### Notable fixes

- Corrected explanations and exercises on proteins, buffers, enzymes, lipids, membranes,
  transport, and sensory receptors.
- Restored editable equations for catalysis, enzyme kinetics, and binding, replaced number-only
  images with text, and repaired incomplete practice questions using existing figures.
- Improved figure labels, alternative text, and index destinations, and corrected the cover
  contents link and Chapter 9 overview.

### Compatibility notes

- Split the former Enzyme Regulation chapter into Chapter 8, Enzyme Inhibition, and Chapter 9,
  Enzyme Allostery, to match Biology Problems. Former Chapters 9-13 become Chapters 10-14.
- Check existing course and bookmark links by topic. Page and asset URLs now use two digits per
  numeric component, as in `ch07/07.02.03/` and `ch07/07.02.03_assets/`. The subject index links
  to current destinations.
  [../books/biochem/back/subject_index.md](../books/biochem/back/subject_index.md)
- Saved heading links for sections 1.4.5 and 1.5.1 locate the corresponding subsection link in
  the parent contents list. [FILE_FORMATS.md](FILE_FORMATS.md)
- Biology Problems homework is available as a separate collection. The textbook retains its
  existing Markdown exercises.
