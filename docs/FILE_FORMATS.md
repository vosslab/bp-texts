# Textbook file formats

Edit textbook pages directly in Markdown under [books/biochem/](../books/biochem/).
Use this guide for lesson text, illustrations, source records and item credits.

## Markdown in the textbook

Use [MARKDOWN_STYLE.md](MARKDOWN_STYLE.md) for repository documentation. For textbook
pages, MkDocs reads YAML front matter before Python-Markdown renders the lesson.
[YAML_FILE_FORMAT.md](YAML_FILE_FORMAT.md) maps each field to its source file.
[mkdocs.yml](../mkdocs.yml) enables pipe tables (`tables`), explicit heading IDs and
classes (`attr_list`), and Markdown inside HTML blocks marked `markdown="1"` (`md_in_html`).

Check the [local preview](USAGE.md#preview-the-book-locally) for the final appearance.
GitHub's Markdown preview can display `{#heading-id}` as text and omits generated
cards, molecular viewers and collected credits.

### Learning cards

Add short Learning Objectives immediately after the H1 and Key Takeaways at the end of each
numbered terminal lesson with written content. Use a `section` with Markdown enabled for each
card. For help writing and matching the bullets, see
[LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).
Use ASCII source with HTML entities or `<sub>` and `<sup>` for notation.

```markdown
<section class="bp-bookend bp-bookend--objectives" markdown="1">

## Learning Objectives

- Use buffer pH and protein pI to choose an ion exchanger.

</section>

At pH 7, a protein with a pI of 5 has a net negative charge and can bind an anion exchanger.

<section class="bp-bookend bp-bookend--takeaways" markdown="1">

## Key Takeaways

- Above its pI, a protein is net negative and can bind an anion exchanger.
- Below its pI, a protein is net positive and can bind a cation exchanger.

</section>
```

Apply the same convention to standalone subsections, exercises and answer pages when they are
numbered terminal lessons. Keep overview pages, navigation parents and front or back matter
outside it.

## Equations and chemical reactions

Write short formulas inline, as in `\(Q<K_{\mathrm{eq}}\)`. Use a display for a fraction,
a long reaction or a derivation. Leave a blank line before and after each display and
put each pair of dollar signs on a line of its own.

```markdown
The standard free energy change is \(\Delta G^\circ\). At equilibrium,

$$
\begin{aligned}
0 &= \Delta G^\circ + RT\ln K_{\mathrm{eq}} \\
\Delta G^\circ &= -RT\ln K_{\mathrm{eq}}
\end{aligned}
$$

For a weak acid in water,

$$
\ce{HA + H2O <=> H3O+ + A-}
$$

$$
K_a = \frac{[\ce{H3O+}][\ce{A-}]}{[\ce{HA}]}
$$
```

- Use `\ce{...}` for chemical formulas, charges, states and reaction arrows. Keep
  mathematical variables outside `\ce`.
- Use `\tag{7.1.1}` before the closing display delimiter to preserve a numbered reference.
  In a multiline derivation, put the tag after `\end{aligned}`.
- Use `\( ... \)` for inline math. Single dollar signs remain available for prices.
  In ordinary prose, `\[HA\]` prints the concentration [HA].
- Leave HTML tags and entities outside formulas. Use `_` for subscripts, `^` for superscripts,
  and braces for groups. For example, `K_{\mathrm{eq}}` keeps both letters in the subscript.

When importing a lesson, compare each fraction, exponent, reaction arrow and equation number
with the source. Plain text can lose division bars or group the wrong terms. Check the
[local preview](USAGE.md#preview-the-book-locally) at phone width and in print preview.
If the build reports invalid TeX, open the named lesson and check the formula and delimiters.
[Physical-Chemical Foundations](../books/biochem/ch01/01.03.md) has examples.

## Paths and displayed numbers

Pad every numeric component of unit and chapter folders, page filenames, and asset directories
with two digits. Display unit, chapter, section, and subsection numbers without padding.
Units group chapters. Start each lesson number with the chapter and use the same number
in the heading, navigation label, subject index, gallery, and cross-references.
The first numeric component in a section or subsection filename matches its chapter folder.

| Item | Path relative to `books/biochem/` | Displayed number |
| --- | --- | --- |
| Unit | `unit01/index.md` | 1 |
| Chapter | `ch02/index.md` | 2 |
| Section | `ch02/02.04.md` | 2.4 |
| Standalone subsection | `ch02/02.04.04.md` | 2.4.4 |
| Buffer Systems | `ch02/02.05.md` | 2.5 |
| Biological Buffering Agents | H2 in `ch02/02.05.md` | 2.5.2 |
| Subsection illustration | `ch02/02.04.04_assets/titration.svg` | |

Moving a chapter between units preserves its numbers and paths. The unit comes from the page's
position in [mkdocs.yml](../mkdocs.yml). Put each overview page first in its navigation branch,
followed by its children. The build uses those children for cards. Use H2 headings for lesson
content and the native page table of contents.

When a lesson moves, update links to its new Markdown path. Keep working asset paths and
explicit heading IDs. List vacated page paths and their replacements under
`extra.lesson_redirects` in [mkdocs.yml](../mkdocs.yml). If a number is reused, link to
the moved topics from that page. See the [Chapter 5 map](CHAPTER_5_MAP.md).

## Page titles and summaries

- Put YAML front matter at the top of the file between two lines containing `---`. Keep the
  numbered page heading as a Markdown H1 below it.
- Use a topic-only `short_title`. The breadcrumb combines it with the displayed number, as in
  `2.4: Weak Acids and Bases`.
- Use `summary: >-` with indented text for the preview on the parent page's navigation card.
  The summary appears only there. Give a subsection a summary only if it has its own page.
  Follow [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).
- Set `thumbnail` to a square SVG on unit, chapter, and section pages. The path is relative to
  the Markdown file. A standalone subsection can keep its own illustration when a method
  moves under a broader section. The build places the thumbnail on the right of the Learning
  Objectives card when present. Add it to the [gallery](gallery.md). Apply the drawing and
  acceptance rules in [THUMBNAIL_ART.md](THUMBNAIL_ART.md) to new and revised thumbnails.

The [weak acids and bases lesson](../books/biochem/ch02/02.04.md) starts with metadata like this.

```markdown
---
short_title: Weak Acids and Bases
thumbnail: thumbnails/weak_acid_titration.svg
summary: >-
  Weak acids and bases change protonation as pH changes. Use pH and pKa to
  compare the amounts of the protonated and deprotonated forms.
---

# 2.4 Weak Acids and Bases, pH and pKa
```

## Headings and assets

- Keep inline subsections in the section's Markdown file. Start the lesson text directly
  under each subsection heading.
- Use paths relative to the Markdown file for page links and figures. Give figures descriptive
  filenames and useful alt text. Preserve explicit heading IDs when editing numbered headings.
  For example, `## 2.5.2 Biological Buffering Agents {#1252-biological-buffering-agents}`
  keeps the published link to this topic working in
  [Buffer Systems](../books/biochem/ch02/02.05.md).
- Use WebP at quality 95 or 90 for local raster illustrations and animations in `books/`.
  Encode still images from their originals with `cwebp -q 95` or `cwebp -q 90`. Use SVG for
  vector artwork.
- Put molecular coordinates in the lesson's `_assets/` directory. A PDB file works on its own.
  For a specific iCn3D selection, pair `subject_icn3d.pdb` with `subject_icn3d_state.txt`.
  Use the clearest illustration in the lesson and avoid duplicate viewer screenshots.
- Put `[Title](04.08_assets/subject.pdb){: .bp-model data-view="protein" }` on a separate
  line to generate a viewer. The default illustration is `subject.webp`. Use
  `data-poster="other.webp"` after `data-view` to name another WebP in the same directory.
  Choose the [view that fits the coordinates](JSMOL_AND_PDB_IMAGING.md#add-a-model).
- Keep editable Goodsell scenes in [devel/illustrations/](../devel/illustrations/).
  [JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md) shows how to render the TAS1R3
  illustration from its PDB and reproduce the binding-site selection in JSmol.

## Figure captions

Put each illustration in its own paragraph to center it in the reading column. For two
panels that share a caption, put both images in one paragraph, separated by a space.
They sit side by side when space permits and stack in source order on narrow screens.
Refer to the panels by label or order so the caption works in both layouts. Images
in tables are centered within their cells.

Put the caption in its own paragraph and add `{: .bp-caption }` on the next line, with no
blank line between them. Mark each paragraph of a longer caption, including separate panel
descriptions. The class works with numbered captions and unnumbered ones like this example
from [Ion Exchange Chromatography](../books/biochem/ch05/05.03.03.md).

```markdown
![Close view of rounded amber resin beads of different sizes.](05.03.03_assets/resin_beads.webp)

*The beads carry fixed charges. The counterions that balance them can move between the beads
and the surrounding solution.*
{: .bp-caption }
```

The caption sits one rem inside both edges of the text column and uses type one point
smaller than the surrounding text. Keep the image's alt text inside the brackets. Leave
ordinary paragraphs that refer to the figure at body size. Keep [item credits](#item-credits)
in their own comments.

## Interactive figures

Start with a question that students can answer by changing one variable. Include a
readable figure or worked example in the lesson for print and readers without JavaScript.
Use a stable ID for the link from [Interactive models and animations](../books/biochem/front/interactive_models.md).

Place the attribute list directly below the paragraph it describes. For example,
[ligand binding](../books/biochem/ch07/07.05.md) uses this markup.

```markdown
![Bound complex concentration as a function of ligand concentration](07.05_assets/bound_complex_concentration_as_a_function_of_ligand_concentration.webp)
{: #binding data-curve="binding" }
```

The [figure script](../books/assets/textbook-figures.js) supplies the equations, axes,
units and starting values for `binding`, `kinetics`, `reversible`, `competitive` and
`elisa`. A plot replaces a standalone image on screen or follows a worked example.
The [titration figure](../books/biochem/ch02/02.04.04.md) uses its original SVG axes.
Keep its marker coordinates in sync with the plot bounds if you edit the SVG.

Use `data-play` on the image paragraph to name the animation for screen readers.
One button switches between Play and Stop. Follow the image with a
link marked `{: .bp-animation }` for an [animated WebP](../books/biochem/ch04/04.06.md).
For a [timed SVG](../books/biochem/ch14/14.06.md), give the SVG root the ID `play`,
start its animation only under `:root:target` and set `data-duration` on the image
paragraph to the duration in milliseconds. Check the still, playback, stop and replay.

Describe VCell exports as diagrams, snapshots or parameter tables. Link external
simulations directly and explain what to compare.

## Works and page sources

Add only material that allows others to share adaptations. This applies across the
repository, including documentation, code, artwork and bundled third-party files.
Check the license of each lesson, figure, table and exercise separately. A parent
work's license can differ from the terms on an individual item.

Exclude NoDerivatives material. Replace a restricted item with original material or
remove its asset, credit and dependent passages. Preserve the surrounding lesson and
the credits for retained material. A link to an outside resource can remain when the
repository contains no copy. Keep source archives for research outside the published
sources. Check new imports before copying text or assets into the repository.

Record each source work once in the book's [sources.yml](../books/biochem/sources.yml). Use a
stable key and provide a `title`, `authors`, `url`, and `license`. The title, authors, and license
are nonempty single-line strings. The URL uses HTTP(S) and points to the work or its author.
Use `url: null` when a work has no suitable link. Add an optional nonempty, single-line
`license_note` to explain reuse terms that need context. The note appears with each citation
to the work, including citations that give a section-level license.

```yaml
ahern_rajagopal_tan_pdf_13:
  title: Biochemistry Free For All, version 1.3 (2018 PDF)
  authors: Kevin Ahern, Indira Rajagopal, and Taralyn Tan
  url: https://biochem.oregonstate.edu/sites/biochem.oregonstate.edu/files/2022-04/Biochemistry%20Free%20For%20All%201.3_compressed.pdf
  license: CC BY-NC
  license_note: Adapted directly from the authors' PDF for free educational use.
```

Cite each source in a `sources` list in the adapted page's YAML front matter. `work` matches a
key in the registry and `section` names the passage the page draws from. Both are required.
Use the optional `license` field to record a verified section license, even when it matches
the work's current terms. An unknown work key fails the build with the page path.

The [ion exchange lesson](../books/biochem/ch05/05.03.03.md) uses the authors' PDF.
Record PDF viewer pages, counting from the cover. Book version 1.3 is independent of
the license version. Leave the latter unspecified when the source omits it.
The twelve earlier adaptations retain their own CC BY-NC-SA 4.0 citations under
`ahern_rajagopal_tan_free_for_all`. Keep each notice with its edition.

```yaml
sources:
  - work: ahern_rajagopal_tan_pdf_13
    section: Ion exchange chromatography (PDF pages 861-862)
    license: CC BY-NC
```

Check the terms for the section and edition used. If the section has no explicit terms, use the
verified terms of that edition. For existing material with unresolved terms, record
`license not stated` and flag the page for review. A missing license establishes neither
local authorship nor permission to share adaptations. Confirm authorship before crediting
original work. If known notices conflict, retain both and
describe the unresolved permission in the work's `license_note`. Keep noncommercial labels and
version numbers as supplied.

For a collection with multiple licenses, use a separate work record for each volume.
Keep the volume notice in `license_note` and use the section's own terms when available.
Record the local page and its exact LibreTexts source in the
[source review](active_plans/reports/biochemistry_source_review.md) for unresolved cases.
The book credits the original authors and identifies where the terms are missing.

In the [Restacker comparison](active_plans/reports/biochemistry_course_licenses.md),
`Source License` describes the underlying material and `Page License` describes the
course copy. Follow the source link to verify the license and version before updating
the citation. If the source column is empty or clipped, check the original section and
the export for that edition. Keep any conflicting notices visible.

The build rejects explicit ND notices. The repository test also checks documentation,
source files, media metadata and bundled ZIP contents. Inspect the flagged item, verify
its terms and replace restricted material before rebuilding. These checks cannot
establish permission for unlabeled material.

## Item credits

Keep each external figure, exercise, or other item credit next to its material. Start the comment
with `<!-- credit` on its own line and close it with `-->` on its own line. Leave a blank line
before and after the comment. Identify the item, its author, and its applicable license. Use
absolute URLs for license links.

This example from [Gel electrophoresis](../books/biochem/ch05/05.04.md) records the artist
and the terms listed in the PDF image appendix.

```markdown
<!-- credit
**Two-dimensional separation.** Aleia Kim, *Biochemistry Free For All* 1.3, figure 8.19. Public domain. Converted to WebP.
-->
```

Retain the credits for material kept in a revision, including figures and exercises whose
surrounding text changes. The build collects work citations and item credits under Sources by page.
[Credits and licenses](https://vosslab.github.io/bp-texts/biochem/credits/).
[devel/textbook_credits.py](../devel/textbook_credits.py).
