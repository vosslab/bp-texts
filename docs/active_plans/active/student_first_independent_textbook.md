# Plan: Independent, student-first biochemistry textbook

## Context

The book started as a fork of the owner's LibreTexts course and still carries that history: LibreTexts
names, links, credits and historical pages. LibreTexts wrote none of the content. The
landing pages are bare link lists, breadcrumbs start at the site catalog, and the theme is teal
instead of the course purple.

The site is pre-production with no users, so this plan fixes the underlying contracts and drops
legacy scaffolding.

**Owner decisions (2026-12-25)**

- Color: muted `#6B638F` is the base, with vivid `#A719DB` as a small highlight.
- LibreTexts: remove every name and URL from the book, and host the model files locally.
- Thumbnails: recolor teal to purple.
- Summaries: follow `LOCAL_ONLY/genetics-textbook/summary-writing-guide.md`.
- Zensical is not ready, so it places no constraints on this design.

## Objectives

- A student can go from units to chapters to sections by reading cards with a picture and a description.
- Breadcrumbs start at the unit.
- The book credits the people who wrote it, with the license each author gave.
- No LibreTexts name or URL remains in published book or site content. The local import adapter may
  recognize source URLs and export conventions.
- The site uses the Biochemistry Lecture purple, with a distinct shade for each unit.

## Design philosophy

**Fix the design, not the symptom.** Three contracts cause most of the trouble:

| Today | Replacement |
| --- | --- |
| Templates hard-code `biochem/` paths and guess the level by splitting titles such as `Unit 1.` | One hook works out each page's level, number, unit and children from its path and nav position |
| Contents lists appear only when the first H2 is a magic word (`Units`, `Chapters`, ...) | The level decides. Child cards render automatically |
| Source prose is copied into about 126 pages, so one wording change means 126 edits | One registry of works per book. Pages cite a work by key |

Rejected alternative: restyle the current templates and find-and-replace "LibreTexts". It is faster,
but it leaves entries such as "Edition page 154216", which tell a reader nothing.

## Scope

- Build unit, chapter and section cards, and unit-first breadcrumbs.
- Apply the purple theme in light and dark modes, and recolor 115 thumbnails.
- Replace page-level source prose with a works registry.
- Remove LibreTexts links and historical pages from published book content. Retain optional PDF
  import tooling for future source exports.
- Review all 145 summaries against the genetics guide.
- Update guidance and docs that contradict these decisions.

## Non-goals

- Build the genetics book. The structure must allow it, but no genetics content is added.
- Rewrite lessons, or change URLs, chapter numbers or unit membership.
- Relicense or replace noncommercial material. This plan only reports it accurately.
- Plan for Zensical.
- Commit, stage or deploy. The owner does that.

## Current state summary

Measured at 13:52 on 2026-12-25. **A Codex session was rewriting this tree during planning**, so
recheck these at the start.

- All 145 numbered pages have a `description` and `short_title`. All 115 unit, chapter and section
  pages have a thumbnail. The cards need almost no new content.
- Codex had just removed the upstream course links and BPW embeds.
- About 120 visible lines still mention LibreTexts, including links to 27 distinct model files.
- 126 pages cite an opaque "edition page" number.
- **There are more authors than the three groups in the request.** Page-level credits across the 127
  section and subsection pages (pages can have more than one):

| Authors | Pages |
| --- | ---: |
| Jakubowski, mostly with Patricia Flatt | 85 |
| Ahern and Rajagopal, some with Tan | 25 |
| E. V. Wong | 4 |
| Marc Facciotti | 3 |
| OpenStax | 3 |
| Michael Blaber | 2 |
| Neil Voss (section 2.4.4) | 1 |
| No page-level author named (1.5, 4.7.13, 4.7.15, 6.2) | 4 |

- **License conflict.** 36 pages say CC BY-SA 4.0 but adapt Ahern/Rajagopal or Wong material marked
  CC BY-NC-SA. The CC BY-SA label came from the LibreTexts page wrapper. The authors' noncommercial
  terms still apply, so those pages cannot be offered as CC BY.
- 64 chapter pages include a source with "no license indicated".

## Architecture boundaries and ownership

**Structure hook** (`devel/textbook_structure.py`, new). Runs at MkDocs `on_env`, after all page
metadata is loaded, and gives templates one record per page: `book`, `level`, `number`, `unit`,
`trail` and `children`. Level comes from the existing file naming (`unitNN/index.md`, `chNN/index.md`,
`NN.NN.md`, `NN.NN.NN.md`). It names no specific book. A book page that fits no level and is not
front or back matter fails the build with its path.

**Templates** (`overrides/`). Only render that record. No title parsing or path checks.

**Cards**

| Page | Each card shows | Layout |
| --- | --- | --- |
| Book home (unit selection) | Unit icon and title, image, description, linked chapter list | Bordered, two columns |
| Unit (chapter selection) | Chapter icon and title, image, description, linked section list | Bordered, two columns |
| Chapter (section selection) | Page icon, title, description | Open, two columns |
| Section with subsections | Same as chapter | Open, two columns, above the lesson text |

- Show every child link, with no "..." cutoff, because students use the book to look things up.
- Cards collapse to one column on phones. The title is the link and the heading, and images are decorative.
- Images on section pages stay on those pages, not in the section list.

**Breadcrumbs.** `Unit 1: Proteins > Ch 5: Protein Purification > 5.3: Chromatography > 5.3.4: Affinity Chromatography`.
Unit pages, the book home, and front and back matter show none. The header logo links to the book home,
and the catalog stays in the sidebar.

**Color.** Tokens in `textbook.css`. Templates output the book and unit as `data-` attributes.
`#6B638F` colors the header, book home and unnumbered pages. `#A719DB` marks hover, focus and the
current item. Starting unit shades:

| Unit | Light accent | On white | On its wash | Dark-mode accent |
| --- | --- | ---: | ---: | --- |
| 1 Proteins, indigo | `#4D5189` | 7.36 | 6.37 | `#B3B6E6` |
| 2 Enzymes, violet | `#5F587E` | 6.60 | 5.69 | `#BCB3E6` |
| 3 Macromolecules, plum | `#794D89` | 6.49 | 5.67 | `#D8B3E6` |
| 4 Other, mauve | `#7A486D` | 7.06 | 6.18 | `#E6B3D8` |

- `#6B638F` and `#A719DB` both measure 5.52 on white, just above the 5.5 house target. `#6B638F` falls to
  about 4.8 on a tint and both to 2.9 on dark slate. Use them as text only on white, and use the
  lighter tints in dark mode.
- Units 1 and 2 are the closest pair. If they look alike side by side, move their hues apart and remeasure.
- Color never stands alone. The unit number and title always appear.

**Sources.** `books/biochem/sources.yml` lists each work once: key, title, authors, author URL and
license. Pages cite works in front matter:

```yaml
sources:
  - work: ahern_rajagopal_free_and_easy
    section: Electrophoresis
    license: CC BY-NC-SA 4.0
```

- `license` appears on the page only when that section differs from the work.
- An unknown work key fails the build and names the page.
- Figure and item credits stay in `<!-- credit` comments beside the item.
- `devel/textbook_credits.py` builds the Credits page from both.
- **This changes your written guidance**, which puts every source record in a comment. Page-level
  records move to front matter. Item-level records do not.

### Mapping (milestones -> components)

| Milestone | Component | Review boundary |
| --- | --- | --- |
| M1 | Structure hook, templates | Navigation and cards |
| M2 | CSS tokens, thumbnails | Rendered pages in both color modes |
| M3 | Works registry, credits hook | Attribution accuracy |
| M4 | Lesson links, models, historical pages | Independent published book |
| M5 | Summaries | Accuracy and guide fit |
| M6 | Docs, tests | Closeout |

### File scope

| File or directory | Intended change |
| --- | --- |
| `devel/textbook_structure.py` | New structure hook |
| `devel/textbook_credits.py` | Read the registry; keep collecting item comments |
| `overrides/main.html`, `overrides/partials/` | Card partial, simpler breadcrumbs, `data-` attributes |
| `books/assets/textbook.css` | Purple tokens, card styles |
| `mkdocs.yml` | Register the hook, set the logo link, drop `not_in_nav` |
| `books/biochem/sources.yml` | New works registry |
| `books/biochem/**/*.md` | Front matter, link cleanup, summaries; remove magic H2s and `previous_anchors` |
| `books/biochem/**/thumbnails/*.svg` | Recolor in place |
| `books/biochem/front/{contents,cover,info,licensing_1,licensing_2}.md`, `back/licensing_{1,2}.md` and unused assets | Archived locally after M3 preserved the license records |
| `devel/import_libretexts.py`, `devel/libretexts_pdf.py`, `pymupdf` and `pillow` development requirements | Retain as optional review-draft import tooling |
| `tests/test_textbook_links.py`, `tests/playwright/smoke.spec.ts` | Update; new |
| `docs/`, `README.md` | See documentation close-out |

## Milestone plan

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| M1 | Student navigation | Structure hook, cards, breadcrumbs | Students choose by reading |
| M2 | Purple theme | Tokens, unit shades, thumbnails | Matches the course |
| M3 | Real authorship | Works registry, honest licenses | Credits name people |
| M4 | LibreTexts removal | Published links, models, history | Fully independent published book |
| M5 | Summaries | Review 145 descriptions | Cards read well |
| M6 | Closeout | Docs, tests, full build | Ready to commit |

### Milestone: M1 student navigation

- Depends on: none.
- Entry criteria: the Codex session has finished and **the owner has committed the current tree**.
  About 180 changed files are uncommitted, so there is no clean way back otherwise. Copy this plan to
  `docs/active_plans/active/student_first_independent_textbook.md` and rerun the counts above.
- Deliverables: hook, card partial and breadcrumbs. Remove the 23 magic H2s, the 8 `previous_anchors`
  lists and their template code.
- Exit criteria: strict build passes. All 4 units, 14 chapters and 90 sections appear as cards with
  descriptions, with images on unit and chapter cards. Every numbered page below a unit has a trail
  starting with its unit.
- Parallel-plan ready: no. One shared contract comes first.

### Milestone: M2 purple theme

- Depends on: M1, for the unit attribute and cards.
- Deliverables: light, dark, print and forced-color tokens; final unit shades; recolored thumbnails.
- Method: a temporary script maps teal, mint and blue-green outline hues to the page's unit hue and
  keeps lightness. Coral, gold and the element colors stay. Try it on 8 varied thumbnails first. If two
  distinct objects merge, give that image a hand-picked map.
- Exit criteria: text pairs reach 5.5:1. No teal remains in the theme. Someone has looked at all 115
  thumbnails at card size, in both modes.
- Parallel-plan ready: yes. CSS and thumbnails are independent once the shades are set.

### Milestone: M3 real authorship

- Depends on: M1, because both edit front matter.
- Deliverables: `sources.yml`, `sources:` on each adapted page, updated credits hook, rewritten Credits page.
- License rules:
  1. Use the license the author gave that section. Ignore the LibreTexts wrapper label.
  2. If the section has none, use the license stated for the whole work, once confirmed at the author's site.
  3. If neither exists, record "license not stated" and list the page for the owner. Never guess.
- For the 4 pages with no named author, check the two detailed licensing reports and neighboring
  sections. List any that remain unknown.
- Exit criteria: no page-level comment records or "edition page" numbers remain. Every author in the old
  records appears in the new ones. The 36 noncommercial pages are labeled that way.
- Parallel-plan ready: yes, by chapter, after the registry keys are fixed.

### Milestone: M4 LibreTexts removal

- Depends on: M3, which extracts license facts before the historical pages go.
- Deliverables, by kind of mention:
  - **Topic also in this book:** link to the local section.
  - **Original source elsewhere:** link there.
  - **Bibliography entry:** keep author, title and year; drop the host. Section 11.5 has the most.
  - **LibreTexts-only further reading:** drop the link and keep the sentence if it still makes sense.
  - **Model files:** save in the page's `_assets/` folder. Extract the iCn3D coordinates and saved
    view before converting the picture to WebP at quality 95 or 90. Check both downloads in iCn3D.
    Complete the [JSmol workstream](../workstreams/jsmol.md) for all local coordinate files.
    Generate viewer pages from annotated links and verify the controls and visible atoms under
    the Pages prefix. Keep the illustration and PDB usable without JavaScript.
- Retire the historical pages after preserving their license facts. Retain the importer as a
  source-aware, optional review-draft tool. It may recognize a source host in input, while
  generated books remain independent of that host.
- The seven retired pages and two unused illustrations are preserved outside the book in
  `LOCAL_ONLY/retired-book-matter/`.
- Exit criteria: published lessons and assets contain no former-host branding or URLs. The
  optional local PDF importer can recognize the export format. Verify local model downloads.
- Parallel-plan ready: yes, by chapter.

### Milestone: M5 summaries

- Depends on: M1, to see them on cards, and M3, to avoid clashing front matter edits.
- Deliverables: a biochemistry version of the genetics guide at `docs/SUMMARY_WRITING_GUIDE.md`, and
  revised descriptions where needed.
- Current summaries are 15-38 words, close to the genetics ones, so expect targeted edits. The main
  thing to fix is descriptions that teach a fact instead of saying what the page covers. For example,
  2.1 explains why ice floats but never says what the section develops.
- Exit criteria: each of the 145 was checked against its page and the guide.
- Parallel-plan ready: yes, by chapter.

### Milestone: M6 closeout

- Depends on: M1-M5.
- Deliverables: documentation, permanent tests, refreshed README screenshots, removal of temporary files.
- Exit criteria: all checks below pass, and the owner has reviewed the local preview.
- Parallel-plan ready: no. Final integration.

## Test and verification strategy

**Permanent tests**

- `tests/test_textbook_links.py`: no LibreTexts name or URL in `books/`. On failure, cite the author or
  link locally. Keep the existing BPW rule and check that local raster images are WebP files.
- A small pytest for the structure hook: sample paths give the right level, number and trail.
- `tests/playwright/smoke.spec.ts`: click home, unit, chapter, section, then return by breadcrumb.

**One-time checks** (in `tests/_temp/`, removed at M6)

- Compare author names per page before and after M3.
- Check local links and fragments. Adapt `LOCAL_ONLY/student-review/reference.py`.
- Screenshot home, unit, chapter, section and subsection at 375, 768 and 1280 px, light and dark. Check
  keyboard focus, 200% zoom and overflow, with Chapter 13 (10 sections) as the long case.

**Commands**

```bash
source source_me.sh && python3 -m mkdocs build --strict
./devel/build_github_pages.sh
source source_me.sh && python3 LOCAL_ONLY/student-tests/run_pytest_filesystem.py -q tests/
./devel/run_playwright_tests.sh --build
./devel/run_web_server.sh
```

The filesystem runner is used because ordinary pytest discovery calls Git.

## Risk register

| Risk | Impact | Trigger | Owner | Mitigation |
| --- | --- | --- | --- | --- |
| Another agent edits the same files | Lost work | Files change mid-milestone | Owner | M1 entry rule; one agent session at a time |
| Attribution lost in cleanup | License breach | Author missing from the before/after check | M3 reviewer | M3 before M4; delete reports last |
| Noncommercial pages limit reuse | Book is not fully CC BY | Someone reuses it commercially | Owner | Label accurately; list pages for later rewriting |
| Recolor hides a scientific distinction | Misleading figure | Two objects share a color | M2 reviewer | 8-image trial, then review all 115 |
| A published model download fails | Students cannot restore the view | Missing or incorrect model file | M4 implementer | Check a PDB and its saved view after the first deployment |

## Rollout and release checklist

- [ ] Codex finished and starting tree committed (owner)
- [ ] M1-M6 exit criteria met
- [x] Retired historical pages and assets are outside the published book
- [ ] Owner reviews the local preview in light and dark modes
- [ ] Owner commits and pushes
- [ ] After deployment, download one PDB and its matching saved view and open them in iCn3D

## Documentation close-out requirements

- `docs/HUMAN_GUIDANCE.md`: replace the LibreTexts attribution rule; add unit-first breadcrumbs, card
  layout, both purples, real authorship and the summary guide.
- `docs/DESIGN_DECISIONS.md`: rewrite the navigation, independence and credits entries. Add structure
  hook, works registry and color entries.
- `docs/REPO_COLOR_PALETTE.md` (new): book and unit color assignments.
- `docs/FILE_FORMATS.md`, `CODE_ARCHITECTURE.md`, `FILE_STRUCTURE.md`, `INSTALL.md`, `USAGE.md`,
  `RELEASE_HISTORY.md` and `README.md`: match the new contracts and document optional
  review-draft import tooling.
- `docs/CHANGELOG.md`: update at each milestone. Past entries keep their mentions of LibreTexts as history.
- Move this plan to `docs/archive/` when finished (owner, with `git mv`).

## Open questions and decisions needed

None block the start.

- **Unlicensed sources.** After M3, the owner decides whether to ask the authors, rewrite or drop
  material whose license stays unstated.
- **Unit 4's name.** "Other" tells a student little on a card. The plan keeps it because the guidance
  calls it provisional. "Signaling and the Senses" would match its content.
