# Human guidance

<!-- VENDORED HEADER: START -->
Record the durable guidance Neil Voss states, or approves for preservation here, in his own words:
first person or close paraphrase, one to three lines per bullet. Material he supplies as a source
may inform [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) once it is settled, and an entry of uncertain
origin belongs there too. Rules: [REPO_STYLE.md](REPO_STYLE.md).
[PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

- I want an independent biochemistry textbook, "Upper-Level Introductory Biochemistry," with
  improved SVG artwork and animations. BPW is a separate homework collection; course slides will
  tell students what to read, and the textbook will not direct them through BCHM 355/455 lectures.
- I want `/bp-texts/` to be the BP Texts catalog, with the book at `/bp-texts/biochem/`.
- I want the textbook to be CC BY 4.0 as much as possible, and I want the source of material to be clear.
- I want to publish with MkDocs Material on GitHub Pages, then transition to Zensical after Spring semester.
- I prefer the MkDocs site to build with Python tooling alone.
- The base setup in `~/nsh/PROBLEMS/biology-problems-website/` and `~/nsh/LEGO/nilbc-web/` is a good example.
- I want the source readings converted into fully editable Markdown, with provenance on every page. I edit the book directly in Markdown and keep each book usable independently of a course.
- I want this independent textbook to stand on its own, with source links and licenses in its credits. Lessons should not include LibreTexts download prompts or copied site navigation.
- I keep the Pages workflow seed inactive at the repository root throughout site work. Agents edit only that root seed, and I manually install it at `.github/workflows/deploy-pages.yml`.
- Before pushing, I run all release gates locally, including type checks, lint, unit and browser tests, font checks, audits, and dependency updates. After I install the workflow, GitHub Actions automatically builds and publishes Pages on pushes to `main`; no release gates run in Actions, and pushed content should already compile and work.
- I want PDF imports to convert content rather than copy PDF formatting. Keep genuine figures and equations as artwork with descriptive names, and convert number images to text.
- For this textbook file work, I want files renamed on disk without Git commands or staging. Pad every numeric component in page and asset paths to two digits, including chapter folders (for example, `ch07/07.02.03.md` and `ch07/07.02.03_assets/`); leave displayed labels unpadded. Artwork basenames should describe the science, without figure or page numbers, while scientific notation and PDB identifiers may remain when useful.
- I test content locally and publish working content in the editable textbook.
- I use short book paths such as `/bp-texts/biochem/` and `/bp-texts/genetics/`. Chapter numbers
  continue across units, and section and subsection numbering restarts within each chapter.
- I want Biology Problems (BPW) to remain an independent homework collection that courses can
  pair with the textbook. Course slides point students to the textbook.
- Keep each BPW question with its corresponding chapter, including embedded HTML under
  chapter-local `chNN/bpw/` paths. Keep each book's source credits and license terms with that book.
- I want the README to help professors evaluate whether to adopt the textbook. Put setup details in
  developer documentation.
- I keep biochemistry chapter URLs under stable `ch01` through `ch14` folders; unit numbers belong
  in navigation and displayed references, while section filenames retain their chapter numbering.
  Unit 4 remains provisionally named Other and includes `4.14 Cell Signaling and the Senses`.
- I want the textbook and BPW chapters matched as follows: chapters 1-5 cover Proteins, 6-9 cover
  Enzymes, and 10-13 cover Macromolecules. Enzymes includes 2.8 Enzyme Inhibition and 2.9 Enzyme
  Allostery. Keep paths padded to two digits and displayed labels unpadded.
- I want the biochemistry book navigation to use breadcrumbs from unit to chapter to section to
  subsection, with an icon at each level.
- I want the student edition to have square images for units, chapters, and sections, with
  short summaries that help students find the right reading down to the subsection level.
- Reading menus feel strange to me and do not help students find what they need. Students usually
  look for specific textbook information, so I want the book organized as unit, chapter, section,
  and subsection, with clear directions showing where each topic lives.
- I check embedded HTML snippet paths locally with `pytest` before publishing textbook changes.

