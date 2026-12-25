# Textbook file formats

Edit textbook pages directly in Markdown under [books/biochem/](../books/biochem/).

## Paths and displayed numbers

Pad every numeric component of unit and chapter folders, page filenames, and asset directories
with two digits. Display unit, chapter, section, and subsection numbers without padding.
The first numeric component in a section or subsection filename matches its chapter folder.

| Item | Path relative to `books/biochem/` | Displayed number |
| --- | --- | --- |
| Unit | `unit01/index.md` | 1 |
| Chapter | `ch02/index.md` | 1.2 |
| Section | `ch02/02.04.md` | 1.2.4 |
| Standalone subsection | `ch02/02.04.04.md` | 1.2.4.4 |
| Subsection illustration | `ch02/02.04.04_assets/titration.svg` | |

Chapter and section paths stay stable when a chapter moves between units. The unit comes from the
page's position in [mkdocs.yml](../mkdocs.yml). Put each overview page first in its navigation
branch, followed by its children. The build uses those children for cards. Use H2 headings for
lesson content and the native page table of contents.

## Page titles and summaries

- Put YAML front matter at the top of the file between two lines containing `---`. Keep the
  numbered page heading as a Markdown H1 below it.
- Use a topic-only `short_title`. The breadcrumb combines it with the displayed number, as in
  `1.2.4: Weak Acids and Bases`.
- Use `description: >-` with indented text for the preview below the heading and on cards.
  Follow [SUMMARY_WRITING_GUIDE.md](SUMMARY_WRITING_GUIDE.md).
- Set `thumbnail` to a square SVG on unit, chapter, and section pages. The path is relative to
  the Markdown file. Section thumbnails appear on the lesson itself.

The [weak acids and bases lesson](../books/biochem/ch02/02.04.md) starts with metadata like this.

```markdown
---
short_title: Weak Acids and Bases
thumbnail: thumbnails/weak_acid_titration.svg
description: >-
  Weak acids and bases change protonation as pH changes. Use pH and pKa to
  compare the amounts of the protonated and deprotonated forms.
---

# 1.2.4 Weak Acids and Bases, pH and pKa
```

## Headings and assets

- Keep inline subsections in the section's Markdown file. Put a short summary below the subsection
  heading and place `{: .bp-subsummary }` immediately after the summary paragraph.
- Use paths relative to the Markdown file for page links and figures. Give figures descriptive
  filenames and useful alt text. Preserve heading IDs where inbound links target those headings.
  [Worked examples on pH and buffers](../books/biochem/ch02/02.04.04.md).
- Use WebP at quality 95 or 90 for local raster illustrations and animations in `books/`.
  Encode still images from their originals with `cwebp -q 95` or `cwebp -q 90`. Use SVG for
  vector artwork.
- Put molecular coordinates in the lesson's `_assets/` directory. A PDB file works on its own.
  For a specific iCn3D selection, pair `subject_icn3d.pdb` with `subject_icn3d_state.txt`.
  Use the clearest illustration in the lesson and avoid duplicate viewer screenshots.

### Rebuild the TAS1R3 illustration

The [taste lesson](../books/biochem/ch14/14.08.md) uses the full docked TAS1R3 subunit to
locate sucrose. The [scene](../devel/illustrations/sucrose_bound_tas1r3.json) enlarges the
ligand atoms for visibility. The two labeled close-ups show individual contacts.

From the repository root, fill blank B-factor fields in a temporary copy for the renderer.
This preserves the coordinates and all reported B-factors. The Goodsell renderer
(`illustrate` 26.12.0) writes WebP at quality 90 by default.

```sh
assets=books/biochem/ch14/14.08_assets
mkdir -p LOCAL_ONLY/sucrose-art
input=LOCAL_ONLY/sucrose-art/review.pdb
awk '/^(ATOM  |HETATM)/ && substr($0,61,6) ~ /^ +$/ {
    $0 = substr($0,1,60) "  0.00" substr($0,67)
} { print }' "$assets/sucrose_bound_tas1r3_icn3d.pdb" > "$input"
"$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate" "$input" \
    --style goodsell --scene devel/illustrations/sucrose_bound_tas1r3.json \
    --output "$assets/sucrose_bound_tas1r3.webp"
```

## Works and page sources

Record each source work once in the book's [sources.yml](../books/biochem/sources.yml). Use a
stable key and provide a `title`, `authors`, `url`, and `license`. The title, authors, and license
are nonempty single-line strings. The URL uses HTTP(S) and points to the work or its author.
Use `url: null` when a work has no suitable link. Add an optional nonempty, single-line
`license_note` to explain reuse terms that need context. The note appears with each citation
to the work, including citations that give a section-level license.

```yaml
ahern_rajagopal_free_and_easy:
  title: Biochemistry Free and Easy
  authors: Kevin Ahern and Indira Rajagopal
  url: https://kevingahern.com/wp-content/uploads/2022/09/Biochemistry-Free-and-Easy.zip
  license: All rights reserved
  license_note: The author's PDF reserves all rights. Reuse permission remains unconfirmed.
```

Cite each source in a `sources` list in the adapted page's YAML front matter. `work` matches a
key in the registry and `section` names the passage the page draws from. Both are required.
Use the optional `license` field when the specific source section documents different terms.
An unknown work key fails the build with the page path.

The registry example records the "All rights reserved" notice in Kevin Ahern's PDF. The cited
ion exchange section is one of 13 adaptations of *Biochemistry Free and Easy* with a reported
CC BY-NC-SA 4.0 notice. Permission from the original rights holders remains unresolved.
[Ion exchange chromatography](../books/biochem/ch05/05.07.md).

```yaml
sources:
  - work: ahern_rajagopal_free_and_easy
    section: Ion Exchange Chromatography
    license: CC BY-NC-SA 4.0
```

Check the terms for the section and edition used. If the section has no explicit terms, use the
verified terms of that edition. If research leaves the terms unresolved, record
`license not stated` and flag the page for review. If known notices conflict, retain both and
describe the unresolved permission in the work's `license_note`. Keep noncommercial labels and
version numbers as supplied.

## Item credits

Keep each external figure, exercise, or other item credit next to its material. Start the comment
with `<!-- credit` on its own line and close it with `-->` on its own line. Leave a blank line
before and after the comment. Identify the item, its author, and its applicable license. Use
absolute URLs for license links.

This example records the figure author when its credit gives no separate terms.
[Gel electrophoresis and SDS-PAGE](../books/biochem/ch05/05.04.md).

```markdown
<!-- credit
**Figure 8.19.** Two-dimensional gel workflow by Aleia Kim. License not stated.
-->
```

Retain the credits for material kept in a revision, including figures and exercises whose
surrounding text changes. The build collects work citations and item credits under Sources by page.
[Credits and licenses](https://vosslab.github.io/bp-texts/biochem/credits/).
[devel/textbook_credits.py](../devel/textbook_credits.py).
