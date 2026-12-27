# Human guidance

<!-- VENDORED HEADER: START -->
Record the durable guidance Neil Voss states, or approves for preservation here, in his own words:
first person or close paraphrase, one to three lines per bullet. Material he supplies as a source
may inform [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) once it is settled, and an entry of uncertain
origin belongs there too. Rules: [REPO_STYLE.md](REPO_STYLE.md).
[PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

- I want an independent biochemistry textbook, "Upper-Level Introductory Biochemistry," with
  improved SVG artwork and animations. BPW is a separate homework collection. Course slides tell
  students what to read, and the textbook does not direct them through BCHM 355/455 lectures.
- I want `/bp-texts/` to be the catalog, with the book at `/bp-texts/biochem/`.
- I want the textbook to be CC BY 4.0 as much as possible. Credit the authors who wrote the
  material, with the license they gave for that section or edition. Keep unstated terms visible.
- I consider all sources documented for the December 26, 2026 version of the biochemistry book.
- I want all content in this repository to allow derivatives. Exclude NoDerivatives (ND)
  material, including individual figures and tables.
- I want about four or five sections in Chapter 5. Electrophoresis and chromatography each
  deserve a section of their own.
- I want to publish with MkDocs Material on GitHub Pages.
- I want PDF and EPUB downloads for whole books, units and chapters. Compile them locally
  and publish them as GitHub Release assets. Keep generated editions out of repository history.
- I prefer the MkDocs site to build with Python tooling alone.
- The base setup in `~/nsh/PROBLEMS/biology-problems-website/` and `~/nsh/LEGO/nilbc-web/` is a good example.
- I want editable Markdown and teaching references near their scientific discussion. List each
  source work once per book and cite its section in the page's front matter. Keep figure and
  other item credits in multiline `<!-- credit` blocks beside each item.
- Collect those credits on each book's Credits and licenses page. Credit the people who did the
  original work. Leave original summaries and answers free of narration about their creation.
- I edit this independent book directly in Markdown. Keep links to local lessons and original
  sources. Keep the book's molecular model files with their lessons.
- I use WebP at `-q 95` or `-q 90` for local raster images. I don't need lossless encoding.
  Keep PNG and JPEG files out of `books/`.
- Keep the PDF import functions available for future books. I edit the textbook in Markdown.
- I prefer Goodsell-style images from `~/nsh/RUST/goodsell-oxillustrate-rs/` for protein
  structures. Follow the image replacement checklist from my slide builder.
- I keep the Pages workflow seed inactive at the repository root throughout site work. Agents edit only that root seed, and I manually install it at `.github/workflows/deploy-pages.yml`.
- Before pushing, I run all release gates locally, including type checks, lint, unit and browser
  tests, font checks, audits, and dependency updates. After workflow installation, GitHub Actions
  builds and publishes Pages on pushes to `main`. Pushed content should already compile and work.
- I handle Git and staging, and agents edit files directly on disk. Pad numeric components in page
  and asset paths to two digits, including chapter folders, as in `ch07/07.02.03.md` and
  `ch07/07.02.03_assets/`. Leave displayed labels unpadded.
- Name artwork for its scientific subject without figure or page numbers. Scientific notation and
  PDB identifiers may remain in artwork names.
- I test content locally and publish working content in the editable textbook.
- I use short book paths such as `/bp-texts/biochem/` and `/bp-texts/genetics/`. Chapter numbers
  continue across units. Sections restart within each chapter and subsections within each section.
- I want Biology Problems (BPW) to remain an independent homework collection that courses can
  pair with the textbook. Course slides point students to the textbook.
- Keep textbook exercises in Markdown and each book's source credits and license terms with that book.
- I want the README to help professors evaluate whether to adopt the textbook. Put setup details in
  developer documentation.
- I want numbering to start with the chapter. Units organize chapters and keep their own labels
  in navigation. Buffer Systems is section 2.5 in Chapter 2, under Unit 1.
- I keep biochemistry chapter URLs under stable `ch01` through `ch14` folders. Unit 4 remains
  provisionally named Other and includes Chapter 14, Cell Signaling and the Senses.
- I want the textbook and BPW chapters matched as follows: chapters 1-5 cover Proteins, 6-9 cover
  Enzymes, and 10-13 cover Macromolecules. Chapter 8 covers Enzyme Inhibition and Chapter 9
  covers Enzyme Allostery. Keep paths padded to two digits and displayed labels unpadded.
- I want breadcrumbs to start at the unit and show the path to the chapter, section, or
  subsection, with an icon at each level. Use numbers and short topic titles such as
  `Ch 5: Protein Purification`.
- I want unit and chapter cards with square images, short summaries and links to every
  child page. Keep subsection lists compact and use one column on phones.
- Show section thumbnails on the chapter page where students choose a section. Start the
  lesson with the Learning Objectives card right after the title. Put the thumbnail on the
  right side of that card.
- Give unit, chapter and section cards distinct layouts. Use the artwork in place of generic
  card icons. Separate numbers from titles, use subtle backgrounds and borders, and keep
  the summary clear of the thumbnail.
- I want professional scientific illustrations for unit, chapter, and section thumbnails. Use
  [Servier Medical Art's beaker](https://smart.servier.com/smart_image/smart-beaker/) as a visual
  reference. Keep perspective consistent and biomolecular structures accurate.
- For enzyme surfaces, use my Goodsell SVG generator and simplify the output for thumbnail
  size. Keep the molecular shape and the binding interface visible.
  [Enzyme thumbnail workflow](THUMBNAIL_ART.md#enzyme-surfaces)
- Use `summary` for the page preview. Show it only on the parent navigation card. Only
  subsections with their own page need a summary. Start inline subsections directly with
  the lesson text. Follow [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).
- I want fully justified paragraphs in all textbooks. Share the extra space between
  letters and words. Aim for fewer than 10% of lines ending in a hyphen.
- Center textbook illustrations horizontally in the reading column.
- I want all figure captions indented equally on both sides, with type about one point
  smaller than the body text. See [FILE_FORMATS.md](FILE_FORMATS.md#figure-captions).
- Use my Biochemistry Lecture purple `#6B638F` as the base, with bright `#A719DB` for small
  highlights and a distinct shade for each unit. Keep unit numbers and names visible.
- Students use this textbook as a reference to look up specific information. Make navigation
  reference-first and show where topics fit by unit, chapter, section, and subsection, without
  requiring students to follow a lesson sequence.
- I consider density a design quality and want websites to use compact spacing by default. Empty
  space adds scrolling and has an aesthetics cost.
- I want each numbered terminal lesson with written content to open with a dedicated Learning
  Objectives card and close with a dedicated Key Takeaways card. Use short, matching bullets
  in the style of my Djot slides. Follow
  [LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).

## Final compression pass

- Start with a baseline, then complete three successive compression rounds. Compare before and after
  screenshots on phone and laptop. Keep improvements that preserve usability, readability, and
  visual hierarchy.
- Trim UI by removing redundant copy, unnecessary containers, excess padding, oversized headings,
  and decorative whitespace. Preserve approved textbook copy.
- For each size, record pixels from the top to first useful content and to the first actionable
  control. Count complete items visible before scrolling and name the unit, such as cards or
  controls.
- Measure the share of the screen occupied by persistent headers, navigation and toolbars. Count
  overlapping areas once.
- Follow [WEB_STYLE.md](WEB_STYLE.md#compact-by-default). For a running preview, use
  `node tests/playwright/helper_measure_spacing.mjs http://127.0.0.1:8000/`.

