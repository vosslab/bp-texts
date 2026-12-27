# Changelog

## 2026-12-27

### Additions and New Features
- Added six [interactive figures](FILE_FORMATS.md#interactive-figures) for titration, ELISA,
  reversible reactions, Michaelis–Menten kinetics, ligand binding and competitive inhibition.
  The controls and calculations work offline. Added browser tests for changing parameters,
  restoring starting values and playing the myoglobin animation.
- Added one small button below each animation that switches between Play and Stop.
  Screen readers also get the animation name. The myoglobin WebP and the titration and
  action potential SVGs start still and remain still in print.
- Added [TeX and chemical reaction support](FILE_FORMATS.md#equations-and-chemical-reactions)
  to the Python build. Local Temml and mhchem generate static MathML for web, offline and print.
- Typeset 307 display equations and 159 inline formulas in 39 lessons. Restored equilibrium
  indices and thermodynamic derivations in section 1.3, corrected the Boltzmann constant,
  and repaired lost fractions in protein unfolding and second-order kinetics.
- Added keyboard scrolling for wide equations and tests for rendering, invalid TeX,
  literal concentration brackets, prices and narrow screens. Kept long header titles inside
  the viewport when reading without JavaScript.
- Expanded the page summary guide [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md)
  and added [LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).
  Both use the ion exchange lesson to show how to write for students.
- Added compact Learning Objectives and Key Takeaways cards to all 119 numbered terminal
  lessons with written content across 14 chapters. Replaced collapsible goals where present
  and added a test for card coverage and placement. [Lesson authoring guide](FILE_FORMATS.md#learning-cards)

### Behavior or Interface Changes
- Updated the interactive model guide and linked it from the original authors' preface.
  Removed obsolete applet prompts, identified simulation stills, repaired the ion diffusion
  comparison and linked PhET activities directly. Preserved source credits and molecular viewers.
- Centered textbook figures in the reading column and table images in their cells.
  Documented how to group panels and added a browser test for wide and narrow screens.
- Audited the textbook for rendering errors. Restored subscripts, powers, reaction arrows,
  captions and two worked-answer tables. Aligned the preface binding equation with the
  free ligand concentration plotted in its graph and explained in section 7.5.
- Made the nanodisc browser test wait for the molecular view controls before counting atoms.
- Distributed extra space in justified textbook paragraphs across letters and words.
  Browsers without inter-character justification use a small increase in letter spacing.
- Renamed the page preview field from `description` to `summary` and kept summaries on
  navigation cards only. Removed 476 inline subsection previews. Lessons now open with
  Learning Objectives directly under the title, with available artwork on the right.
- Kept full justification and limited automatic hyphenation to words of at least 12
  characters, with at least five characters before the break and four after it.
- Indented figure captions by one rem on both sides and reduced their type by one point
  on screen and in print. Marked captions in the textbook source and documented the style in
  [FILE_FORMATS.md](FILE_FORMATS.md#figure-captions).

## 2026-12-26

### Additions and New Features
- Added a [chromatography column](../books/biochem/ch05/thumbnails/chromatography_column.svg)
  for 5.3 and moved the centrifuge tube to 5.2.1. The gallery now contains 116 illustrations.
- Added a [single-page artwork gallery](gallery.md) linking every unit, chapter and section
  thumbnail to its source SVG and textbook page, with a contact sheet for comparison.

### Behavior or Interface Changes
- Enlarged textbook introduction images, unit and chapter illustrations, subsection thumbnails
  and catalog covers. Matched illustrated subsection cards to the 96 px section cards.
  Increased preview sizes across the [artwork gallery](gallery.md).
- Gave unit, chapter and section cards distinct layouts with tinted borders and backgrounds.
  Replaced generic card icons with linked artwork, separated numbers from titles and kept
  summaries clear of the images. Chapter 5 section thumbnails grew from 64 to 96 px.
- Set full justification as the default for paragraphs in every textbook. Enabled
  automatic hyphenation to reduce wide gaps between words on narrow screens.
- Added linked section thumbnails to all 14 chapter pages. Each section uses the same
  illustration in the list and on its lesson page. Grouped card and breadcrumb styles
  in `books/assets/textbook-navigation.css`.
- Switched eight Chapter 5 lessons and five Chapter 14 lessons to direct adaptations of
  [Biochemistry Free For All 1.3](active_plans/reports/biochemistry_source_review.md#free-for-all-original-pdf-13).
  Preserved lesson addresses, headings and summaries. Recorded CC BY-NC separately from
  the twelve earlier CC BY-NC-SA adaptations. Added 23 PDF illustrations, credited four
  shared gel figures and replaced the earlier size-exclusion diagram in 5.3.1. Corrected
  captions, individual figure credits and the explanation of the pH axis in 5.4.
- Consolidated Chapter 5 from twelve sections to five with eleven standalone subsections.
  Added a [reading and assignment guide](CHAPTER_5_MAP.md), updated navigation, the subject
  index, credits, source review and illustrated gallery, and preserved the eleven retired
  lesson addresses in both web and offline builds. Reading gels moved from 5.5 to 5.4.2.
- Started lesson numbers at the chapter across headings, navigation, credits, the subject index,
  and the artwork gallery. Buffer Systems is now section 2.5. Kept unit labels in navigation,
  preserved lesson URLs and heading links, and updated the instructor and author guides.
- Composed the 18 unit and chapter overviews with [overlapping sectors](screenshots/sector_thumbnails.webp)
  to show related lesson topics together. Preserved the 97 individual section drawings.
- Expanded the 4 unit and 14 chapter illustrations to connect related concepts at card and
  phone sizes. Added a [comparison sheet](screenshots/overview_thumbnails.webp), updated
  the gallery and drawing guide, and preserved charts and insets during enzyme rendering.
- Redrew the nine sections flagged during phone review. The
  [comparison sheet](screenshots/binding_thumbnails.webp) shows two capture methods, two
  ligand close-ups, a pore and a carrier in section, and three receptor complexes.
- Reworked the five enzyme surfaces from Goodsell SVG projections. The
  [comparison sheet](screenshots/enzyme_thumbnails.webp) shows the previous artwork, renderer
  output and revised illustrations at full and phone sizes.
- Replaced all 115 biochemistry thumbnails with original, editable SVGs for 4 units, 14 chapters,
  and 97 sections. Redrew lipid connectivity, glass and liquid layers, chemical bonds, membrane
  topology, and ligand binding to make the distinguishing features visible at thumbnail size.

### Fixes and Maintenance
- Refreshed the [instructor guide](../README.md), corrected the *Biochemistry Free For All*
  edition credits and linked the buffer assignment to its exact heading. Added a
  [repeatable screenshot workflow](USAGE.md#refresh-documentation-screenshots) for Chapter 5,
  the subject index, the titration curve and the TAS1R3 model.
- Added [YAML_FILE_FORMAT.md](YAML_FILE_FORMAT.md) and updated the setup, architecture,
  troubleshooting and release guides. Documented how the textbook uses Markdown extensions
  and how the site build differs from the planned PDF and EPUB editions.
- Added [GITHUB_RELEASE_PUBLISHING.md](GITHUB_RELEASE_PUBLISHING.md) for building, checking
  and publishing PDF and EPUB editions of whole books, units and chapters.
- Split the [textbook styles](CODE_ARCHITECTURE.md#textbook-styles) by responsibility.
  Kept card layouts together and moved screen colors and print rules into their own files.
- Recorded completion of [source documentation](active_plans/reports/biochemistry_source_review.md)
  for the current biochemistry edition. Preserved the license labels for all cited sources.
- Combined the thumbnail and breadcrumb browser journeys, reduced routine layout
  captures to two Chapter 13 views and shared the checks for molecular viewer failures.
  Simplified MkDocs test setup and removed redundant checks of internal page records.
- Documented the five Jakubowski and Flatt LibreTexts downloads in a local README
  with links to each volume and its licensing page.
- Replaced commit, preview and publication prerequisites in the
  [textbook plan](active_plans/active/student_first_independent_textbook.md) with independent
  agent reviews and local checks. Added tests for light and dark reading layouts, paired PDB
  and saved-view downloads, section license overrides and thumbnail gallery coverage.
- Consolidated textbook extractions and their review files under `LOCAL_ONLY/extracted/`.
  Updated the [batch importer defaults and usage](USAGE.md#recover-a-pdf-for-review).
- Documented the distinction between the copyright notices in *Free and Easy* and
  the terms on the former adapted sections. Preserved the earlier source links in the
  [course comparison](active_plans/reports/biochemistry_course_licenses.md).
- Recorded the source licenses directly in three OpenStax and four Wong lesson citations.
  Verified section terms for the 45 clipped Restacker CC entries. Clarified the
  source of version 4.0 for six Jakubowski adaptations in the book credits.
- Matched the [151 Restacker pages](active_plans/reports/biochemistry_course_licenses.md)
  against the current book and checked all 45 clipped CC entries against source records.
  Documented where source and course licenses differ, including the version for Wong's text.
- Credited Neil Voss for 6.2, identified the terms for six imported outlines and recorded
  the separate volume notices for Jakubowski and Flatt. Linked each unresolved lesson to
  its source in the [biochemistry source review](active_plans/reports/biochemistry_source_review.md).
- Replaced six figures with restricted or permission-only credits with explanations,
  comparisons and links in Chapters 4, 11, 13 and 14. Replaced a quoted lecture and an
  orphaned photo caption in 11.5 with an explanation of Smith and Wilcox's experiment.
  Specified CC BY 4.0 for Figures 10.4.1 and 12.8.25.
- Distinguished the two externally hosted simulations from bundled material and repaired
  the links for the aquaporin simulation and the MFS transporter article.
- Corrected the sign of protein charge above the isoelectric point in 5.4.1 and repaired
  transcription errors in the cell disruption and HPLC lessons.
- Scoped enzyme rendering to the gradients beside the molecular silhouette so it preserves
  independent color definitions for inset illustrations.
- Added type annotations to the thumbnail renderers and page hook. Switched SVG parsing to
  defusedxml and kept dimension detection optional for malformed or unsafe SVGs.
- Retired seven historical pages and two unused illustrations from the published book.
  Preserved their source records locally and archived six temporary browser review scripts.
- Corrected four left-handed B-DNA motifs in the pilot. The full redraw uses PDB 1BNA for the
  duplex, nucleotide, and base-pair views in Chapters 1 and 11.
- Identified the capsaicin-bound TRPV1 structure 7LPE as rat in the temperature-sensing lesson.
- Documented CC BY 4.0 reuse terms for the original artwork and credited 25 PDB entries,
  including 1BNA, alongside the other scientific sources.
  [Artwork credits](../books/biochem/credits.md#thumbnail-artwork)

### Removals and Deprecations
- Removed two NoDerivatives lipoprotein items from 13.2 and the TREK-1 anesthetic example
  from 13.8, including the three WebP files, dependent text and credits. Kept both sections
  and aligned the remaining HDL description with its illustration.

### Developer Tests and Notes
- Added checks for explicit NoDerivatives notices in the book build and repository tests.
  Documented the policy in [FILE_FORMATS.md](FILE_FORMATS.md).
- Focused thumbnail review on scientific meaning, visibility at reading size and accessible
  delivery. Recorded the [rendering steps](THUMBNAIL_ART.md#binding-and-transport-views)
  and the decisions for each illustration in the
  [thumbnail plan](active_plans/active/biochemistry_thumbnail_revision.md#phone-review-and-revisions).
- Added a [reproducible enzyme thumbnail workflow](THUMBNAIL_ART.md#enzyme-surfaces)
  with local PDB inputs, an explicit pocket cutaway and a side view of the ATCase assembly.
- Added thumbnail standards for perspective, molecular evidence, readability at actual size, and
  credits. Compared source geometry and inspected rendered redraws at 48 and 160 px.
  [THUMBNAIL_ART.md](THUMBNAIL_ART.md)

## 2026-12-25

### Additions and New Features
- Added local JSmol viewers for 21 lesson models, with named views, keyboard controls, WebP illustrations and direct downloads. Added two Goodsell protein illustrations, editable scenes, runtime packaging, browser checks and an authoring guide.
- Made the collection home separate from `/biochem/` and kept credits with the book.
- Added icons and linked breadcrumbs to show where topics sit in the book hierarchy.
- Replaced number-only images with text and gave figures and equations descriptive filenames.
- Replaced four link-only sections and an empty problem page with two biochemistry lessons and seven practice problems with answers.
- Added student summaries for the biochemistry book and its 145 numbered pages. Added summaries
  for 475 headings within pages, including 266 numbered and 209 unnumbered headings.
- Added 115 square SVG thumbnails for unit, chapter, and section introductions.
- Expanded the subject index to 213 terms across 22 letters, with 345 links to pages and headings.
  Of these, 276 link to specific headings and 69 to page tops.
- Added guides for classroom use, related projects, book architecture and file structure,
  installation, editing, file formats, and troubleshooting. Added an instructor FAQ and unreleased
  drafts for news and release history.
- Added subject index and buffer example WebP screenshots to the instructor adoption guide.
- Added a structure hook that builds illustrated unit and chapter cards, section and subsection
  cards, and 141 breadcrumb trails starting at the unit. The book logo opens the book home.
- Refreshed the README WebP screenshots of the subject index and buffer example for the purple theme.

### Behavior or Interface Changes
- Added a three-round final compression review rule with measured before and after comparisons on
  phone and laptop. Extended the spacing helper to report actionable controls and lesson content
  alongside complete card counts.
- Applied the three measured layout rounds to breadcrumbs and headings, summaries and learning-goal
  spacing, then card text width and paragraph gaps. Across the same 145 numbered pages, median first
  lesson block or contents link moved from 294 to 251 CSS px at 1366×768 and from 387 to 350 CSS px
  at 390×844.
- Tightened spacing in `books/assets/textbook.css` and `books/assets/molecules/viewer.css` without
  changing content. Across 145 numbered pages, median first lesson block or contents link moved
  from 497 to 294 CSS px at 1366×768 and from 593 to 387 CSS px at 390×844. Added the optional
  `tests/playwright/helper_measure_spacing.mjs` helper for measuring a running preview URL.
  The strict build and all 7 browser tests passed.
- Replaced four viewer screenshots in the taste lesson with a Goodsell illustration of sucrose
  docked to TAS1R3. Kept the labeled contact diagrams, grouped optional model downloads, and
  recorded the editable scene and rendering command.
- Clarified the biology books README description, fixed the biochemistry cover contents link and chapter 9 overview, and consolidated the DNA packing figure credit with its complete source, author, license, and WebP conversion note.
- Before retiring the embeds, moved biochemistry question HTML into chapter `bpw/` folders,
  updated chapter includes and the Pages exclusion pattern, and replaced the duplicate buffer-ratio
  overview question with the sourced water-versus-tomato pH comparison.
- Kept the Pages release gates local, simplified the root build script to build `dist/`, and documented the inactive root workflow seed and manual installation process in `AGENTS.md` and `docs/HUMAN_GUIDANCE.md`.
- Corrected human guidance to describe local testing and publishing working content without requiring personal approval of PDF drafts.
- Updated published biochemistry chapter and section titles and local navigation labels, clarified the cover artwork alt text, and encoded reversible reaction arrows as HTML character references.
- Split enzyme regulation into chapter 8 on inhibition and chapter 9 on allostery to match Biology Problems. Renumbered the remaining chapters through 14 and padded page and asset paths to two digits.
- Kept PDF import optional for preparing review drafts.
- Moved setup details to `docs/DESIGN_DECISIONS.md` and removed the lecture map.
- Added simple numbered links at contents headings and used the native MkDocs table of contents
  for headings within pages. Breadcrumbs combine numbered prefixes with topic-only short titles
  on all 145 numbered pages.
- Split 4.5 Analyses of Protein Structure and 5.1 Protein Purification into four topic pages
  each, preserving 96 figures, summaries, and learning goals. Saved fragments for 32 moved
  headings now highlight the corresponding topic link in the parent contents list.
- Added `.bp-subsummary` paragraphs beneath numbered and unnumbered subsection headings,
  including seven numbered References headings and one numbered Additional Resources heading.
- Put 60 long learning goal lists in expandable panels.
- Revised the README for instructors evaluating the book. It shows how to assign the acetate
  worked example and where to find optional homework and reuse terms.
- Moved external source records into comments beside the source material. The build collects them
  by page on Credits and licenses, which is excluded from lesson search.
- Made the Markdown edition a full local fork. Redirected references to the Roosevelt University
  LibreTexts course to their local textbook destinations where available. Local source comments
  preserve upstream titles, available page IDs, source authorship, and applicable license terms.
- Applied the Biochemistry Lecture purple in light and dark modes, gave each of the four units its
  own accent, and recolored the 115 navigation thumbnails.
- Moved lesson sources to a book-level works registry with per-section license overrides. The
  Credits and licenses page names the authors, shows the terms for each source, and includes
  figure and item credits collected from their original locations.
- Reviewed all 145 numbered page descriptions against the lessons and revised 121 to help
  students choose what to read. Added the biochemistry summary writing guide.

### Fixes and Maintenance
- Improved keyboard navigation, search and palette focus, and skip links in
  `books/assets/accessibility.js`, `mkdocs.yml`, and `overrides/404.html`. In
  `books/assets/textbook.css`, changed the dark model fill from #554c75 at 1.62:1 to
  #c9bde4 at 7.20:1. Added a white (`#ffffff`) outline to the search field in
  `books/assets/textbook.css`,
  raising its contrast against the header from 1.42:1 to 5.52:1. Added narrow-screen
  header and drawer sizing for enlarged text. In
  `books/assets/molecules/viewer.css`, changed light borders from #ada6c1 (2.33:1) and
  #d7d3e3 (1.47:1) to #625775 (6.69:1) on white, dark borders from #5a5468 (2.00:1) to
  #827a91 (3.55:1) on #2b2738, and dark focus from #a719db (2.62:1) to #c65bf0
  (4.25:1) on the same dark background.
- Improved image dimensions and loading and table header handling in `devel/textbook_structure.py`.
  Revised headings in `books/biochem/ch04/04.07.04.md`, `ch06/06.01.md`, `ch11/11.05.md`,
  and `ch12/12.03.md`. Moved the existing Vitamin A heading and retinol figure beneath
  Vitamins while preserving the prose.
- Retained the PDF import functions and their optional development dependencies. The importer
  now accepts local review paths, runs without Git and writes WebP at quality 95 or 90.
- Converted 20 PNGs and two single-frame GIFs to WebP at quality 95. Preserved the coordinates
  and saved views of 19 iCn3D models in separate PDB and text downloads. Updated the lessons
  and added a WebP check for local raster artwork.
- Reworded six subject-index labels with slashes so they pass the Markdown link path check.
- Refined subject-index links for protein structure, epitopes, matter, and the periodic table so
  they open the relevant discussion, exercise, or figure.
- Corrected the salting-out explanation in section 4.7.9, updated the review ledger and saved a local proofreading list.
- Corrected the acid dissociation expression in section 2.4.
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
- Updated the optional LibreTexts importer to write plain-text upstream source details and record
  the origin of the license, such as the source PDF footer, in the book's credit comment format.
- Updated the instructor and editing guides to describe the local fork and Markdown exercises.
- Repaired four damaged source URLs. Added missing figure and model links, restored the source
  for Figure 4.5.11, corrected the X-ray crystallography caption for Figure 4.5.18, and identified
  the authors and volume editor separately for Figures 5.1.20 and 5.1.21.
- Restored the source for the 6SDZ transthyretin-derived fibril and corrected the HET-s model
  links.
- Restored the instruction to record edits in the changelog. The owner handles Git and staging,
  including commands that use Git indirectly.
- Split long bullets in [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md) to fit the guidance format.
- Updated the editing and adoption guides to explain the student navigation, theme, and source
  records. Recorded unresolved authorship and license evidence for owner review.
- Added a reuse note to citations for 13 sections adapted from *Biochemistry Free and Easy*.
  The note records the conflict between the section license notices and the author's PDF.
- Synchronized shared style guides, tests, and repository support files from the starter template.

### Removals and Deprecations
- Removed 15 broken Biology Problems HTML embeds, their question snippets, and the JavaScript and
  CSS for embedded practice. Chapter indexes now introduce and link to their sections. Existing
  Markdown exercises stay with the lessons.
- Retired the separate menu template and Python layout hook. The MkDocs theme now renders
  introductions and numbered contents links directly. Renamed the stylesheet to
  `books/assets/textbook.css`.
- Removed project and agent self-credit from the textbook. Source authors and reuse terms appear
  in the book's credits.
- Replaced lesson links to the former host and moved 25 supplemental assets into the book,
  including 21 iCn3D models. Excluded seven historical pages from the student preview and backed
  up the two PDF importer scripts.

### Developer Tests and Notes
- Added mobile keyboard navigation coverage in `tests/playwright/smoke.spec.ts`. Generated
  [PALETTE_CONTRAST_AUDIT.md](PALETTE_CONTRAST_AUDIT.md), with all 100 text checks meeting
  the 5.5:1 target and all 49 nontext checks meeting the 3:1 target. Seven browser tests and
  the strict build passed.
- Documented the Goodsell rendering workflow and the JSmol viewer in
  [JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md). Included a tested binding-site script,
  atom counts and a WebP screenshot.
- Verified all 51 molecular views under the Pages prefix, including the labeled TAS1R3
  binding site. Tested navigation, keyboard controls, narrow layouts and loading failures.
- Updated the Playwright preflight to check for the built textbook stylesheet. Replaced the
  missing-include check that reported source lines with `tests/test_textbook_links.py`, which
  guards against upstream course links throughout the book and BPW HTML in chapter indexes.
- Before the local-fork cleanup, strict production and offline builds passed. Each build verified
  33,176 local `href` and `src` references and 2,640 fragments, including all 32 saved fragments.
  In desktop Chromium, two sample bookmarks highlighted their corresponding topic links.
- Before the local-fork cleanup, filesystem-discovery pytest reported 4,063 passed and one
  skipped, with no warnings.
- Added tests for the textbook structure and a browser smoke test for opening a unit, chapter,
  and section and returning through the breadcrumb trail. Extended the textbook link guard to
  cover references to the former host.
- Hardened the local filesystem test runner to block subprocesses that can invoke Git during
  test discovery and execution.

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
