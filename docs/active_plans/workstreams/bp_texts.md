# BP Texts workstream ledger

The editable import and site passed integration review. The import covers 144 PDFs and 1,348
pages, with 150 built HTML files. Review included the restored conversion output, editorial
repairs, source links, and question-bank comparison. Verification reported 1,034 passed and 1
skipped, with no `__init__` files. The standalone book-to-markdown validator reports only HTML,
image, and filename findings by design.

| Area | Review status | Evidence or remaining work |
| --- | --- | --- |
| Course map and source import | Reviewed | Full editable import, page provenance, and 12-lecture map for 13 chapters; second conversion repairs reviewed. |
| Lessons and editorial repairs | Reviewed | Sections 4.5, 7.2.6, 7.2.8, 13.6, and 13.8 reviewed; repairs cover tables, equations, diagrams, and assembled fragmented figures, including preface charts. |
| BPW practice questions and SVG | Reviewed | Questions and SVG included in the lesson. |
| Captions and license record | Reviewed | Caption source URLs and license exceptions recorded. |
| Landing page, credits, and site | Reviewed | Strict build passed; local references checked across 150 HTML files and all 144 PDFs accounted for. |
| Source links and questions | Reviewed | Added links for missing heme and section 12.3 apparatus; checked multiple-choice options against the question bank. |
| Browser and deployment | Not performed | No live browser review or deployment. |

WebP conversion and Markdown rendering limits are documented. Structural QA found 42 of 1,332 pages
with at least 12 source phrases have under 75% phrase matches in editable Markdown. This is a
proofreading advisory because tables and other content are often rendered as images.
