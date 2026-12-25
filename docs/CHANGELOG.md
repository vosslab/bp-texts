# Changelog

## 2026-12-25

### Additions and New Features
- Made the collection home separate from `/biochem/` and kept credits with the book.
- Added icons and linked breadcrumbs to show where topics sit in the book hierarchy.
- Added `tests/test_embedded_html.py` to report missing HTML includes with their source lines.
- Replaced number-only images with text and gave figures and equations descriptive filenames.
- Replaced four link-only sections and an empty problem page with two biochemistry lessons and seven practice problems with answers.
- Added student summaries for the biochemistry book and its 137 unit, chapter, section, and
  standalone-subsection pages. Added summaries for 483 subsection headings within
  sections, including 289 numbered and 194 unnumbered headings.
- Added 115 square SVG thumbnails for unit, chapter, and section introductions.
- Expanded the subject index to 213 terms across 22 letters, with 345 links to pages and headings.
  Of these, 277 link to specific headings and 68 to page tops.

### Behavior or Interface Changes
- Clarified the biology books README description, fixed the biochemistry cover contents link and chapter 9 overview, and consolidated the DNA packing figure credit with its complete source, author, license, and WebP conversion note.
- Moved biochemistry question HTML into chapter `bpw/` folders, updated chapter includes and the Pages exclusion pattern, and replaced the duplicate buffer-ratio overview question with the sourced water-versus-tomato pH comparison.
- Kept the Pages release gates local, simplified the root build script to build `dist/`, and documented the inactive root workflow seed and manual installation process in `AGENTS.md` and `docs/HUMAN_GUIDANCE.md`.
- Corrected human guidance to describe local testing and publishing working content without requiring personal approval of PDF drafts.
- Updated published biochemistry chapter and section titles and local navigation labels, clarified the cover artwork alt text, and encoded reversible reaction arrows as HTML character references.
- Split enzyme regulation into chapter 8 on inhibition and chapter 9 on allostery to match Biology Problems. Renumbered the remaining chapters through 14 and padded page and asset paths to two digits.
- Revised the README for professors adopting the texts, pointing to examples and optional homework. Kept PDF import optional and for review only.
- Moved setup details to `docs/DESIGN_DECISIONS.md` and removed the lecture map.
- Added simple numbered links at contents headings and used the native MkDocs table of contents
  for headings within pages. Breadcrumbs combine numbered prefixes with topic-only short titles
  on all 137 unit, chapter, section, and standalone subsection pages.
- Added `.bp-subsummary` paragraphs beneath numbered and unnumbered subsection headings,
  including seven numbered References headings and one numbered Additional Resources heading.
- Put 60 long learning goal lists in expandable panels with any goal-specific attributions.
  Page credits and licensing remain visible.

### Fixes and Maintenance
- Reworded six subject-index labels with slashes so they pass the Markdown link path check.
- Refined subject-index links for protein structure, epitopes, matter, and the periodic table so
  they open the relevant discussion, exercise, or figure.
- Corrected the salting-out explanation in section 1.4.7.9, updated the review ledger and saved a local proofreading list.
- Corrected the acid dissociation expression in section 1.2.4.
- Restored the sequencing exercise, the enzyme class table and the Hofmeister comparison as editable text.
- Reassembled protein figure captions and fatty acid labels, and replaced a clipped lipid panel with the original molecular models.
- Cleaned up source links and stray PDF references, and corrected scientific notation in the earlier subsection previews.
- Removed LibreTexts PDF prompts and copied search controls from lessons, consolidated source credits, and corrected references to the old chapter numbers.
- Restored missing equations for catalysis, enzyme kinetics and binding as editable text. Replaced instructions for unavailable simulation controls with questions about the graphs.
- Corrected the micelle and partitioning exercises, completed the truncated solvent-mixing question and labeled the external model files as supplements.
- Clarified ion gradients and transport answers in chapter 1 and corrected the apple-ripening
  example to name ethene. Repaired incomplete protein practice in chapter 4 and corrected
  electrophoresis titles and ELISA explanations in chapter 5.
- Corrected thermodynamics and enzyme terminology in chapters 6 through 8, clarified lipid
  headings in chapter 12, and corrected membrane transport and sensory receptor explanations in
  chapters 13 and 14.
- Credited LibreTexts summary adaptations on their pages. Recorded thumbnail licenses in the book
  credits and identified Servier Medical Art sources via Bioicons in the adapted SVGs.
- Added hidden answers to Chapter 1 practice and repaired Chapter 2 Exercise 2.6.1 using its
  existing figures.
- Rewrote nine figure alt descriptions and preserved scientific notation in the earlier previews.
- Corrected textbook headings while preserving their link fragments, and clarified reversible
  binding in the Chapter 9 summaries.
- Added an accessible credits list documenting the sources and changes for 25 adapted thumbnails.

### Removals and Deprecations
- Retired the separate menu template and Python layout hook. The MkDocs theme now renders
  introductions and numbered contents links directly. Renamed the stylesheet to
  `books/assets/textbook.css`.

## 2026-12-24

### Additions and New Features
- Imported the complete LibreTexts PDF export as editable Markdown with page-level source and license evidence, and added a 12-lecture map for the 13-chapter edition.
- Added the pH and buffers lesson with an animated titration SVG and embedded BPW practice questions; recorded caption source URLs and license exceptions for the import.
- Added GitHub Pages build and deployment workflow for the site.

### Behavior or Interface Changes
- Updated `README.md` with direct editing, optional PDF import to a review directory, local preview, publication, source-credit, and license guidance.
- Updated the Pages build script to require a nonempty biochemistry text index and initialize the project Python environment before enabling unset-variable checks.

### Fixes and Maintenance
- Updated `docs/HUMAN_GUIDANCE.md` with the user's base-setup examples and source-import priority.
- Updated `run_web_server.sh` to use the project Python environment and removed starter npm setup.
- Recovered the table-layout conversion after its initial process crashed by extracting source lines directly; a second conversion restored missing inline math and diagrams, corrected clipping and small image-based text, and repaired links.
- Completed editorial repairs for sections 4.5, 7.2.6, 7.2.8, 13.6, and 13.8, including tables, equations, diagrams, and assembled fragmented figures such as the preface charts.
- Added source links for the missing heme and section 12.3 apparatus, and checked multiple-choice options against the question bank.
- Replaced inline HTML in the figure alt text for section 4.7.10 with plain text.
- Synchronized shared style guides, tests, and repository support files from the starter template.
- Synchronized shared style guides, tests, and repository support files from the starter template.

### Removals and Deprecations

### Decisions and Failures

### Developer Tests and Notes
- Added a workstream ledger at `docs/active_plans/workstreams/bp_texts.md`.
- Reviewed all 144 source PDFs (1,348 pages) and built 150 HTML files. Verification reported 1,034 passed and 1 skipped, with no `__init__` files. The standalone book-to-markdown validator reports only HTML, image, and filename findings by design. No live browser review or deployment was performed.
- Structural QA found 42 of 1,332 pages with at least 12 source phrases have under 75% phrase matches in editable Markdown; treat this as a proofreading advisory because tables and other content are often rendered as images.
