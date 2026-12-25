# BP Texts workstream ledger

The BP Texts catalog links to Upper-Level Introductory Biochemistry, an independent textbook in
editable Markdown. Its four units contain 14 chapters. Chapter 8 covers enzyme inhibition and
chapter 9 covers allostery, matching Biology Problems. Readers can choose among 97 sections, 22
subsections on separate pages and 289 subsections within sections. The book links to all 1,927
retained assets. Numbers that appeared as separate images are now text.

| Area | Review status | Current evidence |
| --- | --- | --- |
| Source import | Accepted | 144 PDFs with 1,348 pages retain individual source URLs and mixed terms. |
| Lesson and question quality | Accepted | 15 chapter-local BPW HTML snippets, 16 questions, and 72 answers passed the non-browser JavaScript harness including resets. |
| README and faculty review | Accepted | All 10 README links returned HTTP 200. The editorial estimate for faculty adoption rose from 43/100 to 94/100. Concrete sample lessons made the largest difference. |
| Site integration | Accepted | Python-only strict and production builds passed with `source source_me.sh && python3 -m mkdocs build --strict` and `./devel/build_github_pages.sh` without Node on PATH. Checks covered 153 navigation entries, 154 HTML files including 404, 28,366 internal links, and 729 breadcrumb links. |
| Test integration | Accepted | Pytest used temporary filesystem discovery to avoid Git. Results were 3,729 passed and one empty parametrization skipped. The missing-include negative check detected both paths. |
| Proofreading review | Review lead | 54 of 1,332 eligible PDF pages had under 75 percent seven-word phrase matches. Review tables, images, and edits using `LOCAL_ONLY/biochemistry-import-review/proofreading.tsv`. |
| Browser and deployment | Not performed | The local build was verified. No browser review, push, or deployment was performed. The owner manually installs the root workflow. |

The specification, quality and integration reviews passed. The phrase matches help prioritize
proofreading.
