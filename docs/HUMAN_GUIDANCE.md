# Human guidance

<!-- VENDORED HEADER: START -->
Record the durable guidance Neil Voss states, or approves for preservation here, in his own words:
first person or close paraphrase, one to three lines per bullet. Material he supplies as a source
may inform [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) once it is settled, and an entry of uncertain
origin belongs there too. Rules: [REPO_STYLE.md](REPO_STYLE.md).
[PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

- I want to start with a biochemistry textbook to complement my BCHM 355/455 course, with integrated BPQ questions and the improved SVG artwork and animations.
- I want the textbook to be CC BY 4.0 as much as possible, and I want the source of material to be clear.
- I want to publish with MkDocs Material on GitHub Pages, then transition to Zensical after Spring semester.
- I prefer the MkDocs site to build with Python tooling alone.
- The base setup in `~/nsh/PROBLEMS/biology-problems-website/` and `~/nsh/LEGO/nilbc-web/` is a good example.
- I want a full editable Markdown conversion of the source PDFs, with provenance for every page; this original mixed-license import takes priority.
- I keep the Pages workflow seed inactive at the repository root throughout site work. Agents edit only that root seed, and I manually install it at `.github/workflows/deploy-pages.yml`.
- Before pushing, I run all release gates locally, including type checks, lint, unit and browser tests, font checks, audits, and dependency updates. After I install the workflow, GitHub Actions automatically builds and publishes Pages on pushes to `main`; no release gates run in Actions, and pushed content should already compile and work.
- I want PDF imports to convert content rather than copy PDF formatting. Keep genuine figures and equations as artwork with descriptive names, and convert number images to text.
- I test content locally and publish working content in the editable textbook.
- I use short book paths such as `/bp-texts/biochem/` and `/bp-texts/genetics/`. Chapter numbers
  continue across units, and section and subsection numbering restarts within each chapter.
- I keep biochemistry chapter URLs under stable `ch01` through `ch13` folders; unit numbers belong
  in navigation and displayed references, while section filenames retain their chapter numbering.

