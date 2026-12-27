# Independent, student-first biochemistry textbook

The manager closes this plan against the locally built textbook. The
[workstream record](../workstreams/student_first.md) holds the results.
The [Chapter 5 map](../../CHAPTER_5_MAP.md), [gallery](../../gallery.md) and
[source review](../reports/biochemistry_source_review.md) reflect changes since
the first build. Derive coverage from current navigation and cited sources.

## Scope and decisions

- Students choose a unit, chapter, section and optional subsection from descriptions
  and artwork. Breadcrumbs start at the unit. Lesson numbers start at the chapter.
  Preserve URLs, saved anchors and subject-index links.
- Apply the [course palette](../../REPO_COLOR_PALETTE.md) in both modes. Unit 4 keeps
  its current navigation title. Retain scientific color distinctions in illustrations.
- Credit original authors, including separate figure and exercise credits. Keep imported
  history and PDF tools outside the published book. Local models and saved views must
  remain downloadable. External links can supplement a lesson.
- Preserve the course and its lesson sequence. Adding another book, changing publication
  settings and distributing the site are outside this plan.

## Manager and reviewer responsibilities

Start with the working files. The manager inventories affected pages and current behavior,
assigns distinct files and serializes edits to shared front matter, templates, registry
keys and navigation. Save scoped copies under `tests/_temp/` before transformations that
could lose information. If a file changes during the task, reread it, preserve concurrent
changes and reapply only the intended edit.

Assign assessment to an agent who did not implement the change. Supply the lesson or route,
expected behavior, source evidence and generated output. Record the observation and the
location of any defect. The manager routes failures back for correction, reruns affected
checks and has a separate agent reinspect the fix. Reassign unfinished reviews to another
agent. Resolve disagreements by reproducing the behavior or comparing the cited evidence.

Historical snapshots, private archives and old proof sheets are optional evidence.
Generate fresh evidence from the working files when those materials are absent. Each
milestone ends when the specified behavior works and independent assessment supports it.

## Milestone plan

### M1 Student navigation

Derive page relationships from [mkdocs.yml](../../../mkdocs.yml) and
[path conventions](../../FILE_FORMATS.md). The
[structure hook](../../../devel/textbook_structure.py) supplies the book, level,
number, unit, trail and children. Templates render those records.

Show all child links, including the last child in long lists. Use illustrated cards for
units and chapters. Show section thumbnails in their title links on chapter pages.
Keep standalone subsection cards compact. Run the
structure and navigation tests. The reviewer follows cards to a lesson and back by
breadcrumb. Compare changed branches with the navigation, including the long Chapter 13
list and Chapter 5 subsections. Fix missing destinations and incorrect numbers at the
hook or metadata source.

### M2 Theme and illustrations

After M1 supplies unit metadata, theme and artwork agents can work in parallel. Use the
[palette and contrast targets](../../REPO_COLOR_PALETTE.md) and the
[thumbnail checks](biochemistry_thumbnail_revision.md#acceptance-checks).

Run the responsive browser checks below. They exercise Chapter 13 in dark mode on a phone
and light mode on a laptop, decode illustrations and detect page and card overflow. For
layout changes, the reviewing agent also inspects the affected routes in both themes
and at both sizes. Check for legible text and recognizable subjects. Measure changed
foreground and background pairs against the documented palette. Exercise keyboard
focus using the navigation tests.

For layout changes, agents perform the [three compression passes](../../HUMAN_GUIDANCE.md#final-compression-pass).
Record useful content, controls and persistent navigation at phone and laptop sizes.
Keep improvements that preserve readability and navigation. Correct regressions and
repeat affected checks. Screenshots provide evidence for comparison.

### M3 Attribution and reuse

After M1, the registry agent assigns stable work keys before chapter agents edit citations.
Follow the [source formats](../../FILE_FORMATS.md) and the
[course comparison](../reports/biochemistry_course_licenses.md). A reviewer compares
changed attributions with the cited edition and generated credits.

- Use the specific section's terms. Preserve collection notices separately. Keep
  noncommercial and ShareAlike conditions and report versions only when stated.
  Keep figure credits beside their figures.
- The direct *Free For All* 1.3 PDF states CC BY-NC. Previously adapted sections
  state CC BY-NC-SA 4.0. Verify the author, source locator and individual figure
  terms in the rendered credits.
- For inherited material with insufficient evidence, keep the attribution and record
  `license not stated` with the exact underlying section in the
  [source review](../reports/biochemistry_source_review.md). This documents uncertainty
  without granting reuse rights. For new material without clear terms, use a supported
  alternative or write an original explanation. Replace explicitly restricted material
  and dependent passages while preserving the lesson's teaching objective.
- Run the credit and restricted-material tests. Repair lost attribution, unsupported
  license assignments and restricted assets before continuing.

### M4 Independent reading and models

After M3 preserves attribution, replace retired host links with local destinations or
original sources. Keep the optional [PDF importer](../../USAGE.md#recover-a-pdf-for-review)
and historical pages outside published content.

The [model workstream](../workstreams/jsmol.md) covers the viewer and scene data.
The reviewer checks changed model links against their sources. The tests exercise local
rendering, unavailable resources, keyboard controls, return links and downloads. For TAS1R3
they download the PDB and iCn3D state and check that the selected atom belongs to the
sucrose ligand. Fix mismatched assets, links or scene definitions and repeat the failing
scenario. All checks use the local build.

### M5 Lesson summaries

After M1 and M3, assign chapters by file. Follow the
[summary guide](../../SUMMARY_WRITING_GUIDE.md). A second agent compares each affected
summary with the lesson and neighboring cards. Check that a student can tell which
page answers a question and that the summary accurately describes it. Correct misleading
descriptions in the page metadata. Run the card checks and recheck the wording in context.

### M6 Integration and closeout

After M1-M5, the manager tests the combined build using the commands below.
An independent reviewer checks the integrated output and the fixes recorded by each
stream. Update affected guides, examples, source records and the
[changelog](../../CHANGELOG.md). Record commands, results, findings, corrections and
limits of verification in the [workstream record](../workstreams/student_first.md).
Mark the local work complete there when the checks and independent reviews pass.
Publication and archival are separate operations.

## Local verification

Run from the repository root with the [site dependencies](../../INSTALL.md), pytest
and Node.js. When dependencies are missing, install the Python requirements from
`pip_requirements.txt` plus pytest, run `npm install` for the declared packages and
`node_modules/.bin/playwright install chromium` for the browser. The three test modules
locate the book from their own paths. Keep the explicit file list and `--noconftest`
to bypass the Git lookup in `tests/conftest.py`. Playwright manages its own local server.

```bash
source source_me.sh && python3 -m pytest --noconftest -q \
  tests/test_textbook_links.py tests/test_textbook_models.py tests/test_textbook_structure.py
source source_me.sh && python3 -m mkdocs build --strict --site-dir dist
source source_me.sh && python3 -m mkdocs build --strict --no-directory-urls --site-dir tests/_temp/book-offline
./devel/build_github_pages.sh
source source_me.sh && node_modules/.bin/playwright test --output tests/_temp/book-review
```

- [Textbook checks](../../../tests/test_textbook_links.py) cover source independence,
  license terms, restricted notices, thumbnail references, gallery coverage and WebP. The [structure](../../../tests/test_textbook_structure.py)
  and [model](../../../tests/test_textbook_models.py) tests exercise navigation and invalid inputs.
- [Browser checks](../../../tests/playwright/smoke.spec.ts) cover navigation by thumbnail
  and breadcrumb, keyboard access, search, color modes and the long section list.
  The reviewing agent inspects the two `sections.png` captures under `tests/_temp/book-review/`.
  The [model checks](../../../tests/playwright/molecular_viewer.spec.ts) cover the viewer
  and downloads.
- On failure, use the page, source path or test step to reproduce the problem. Repair
  its cause and repeat the failing check before the integrated run. If the local port
  is busy, set `PW_PORT` to an available port. Regenerate missing outputs. Keep relevant
  evidence until an independent reviewer has verified the fix.
