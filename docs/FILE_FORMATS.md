# Textbook file formats

Edit textbook pages directly in Markdown under `books/biochem/`.

## Paths and displayed numbers

Pad every numeric component of chapter folders, page filenames, and asset directories to two
digits. Display unit, chapter, section, and subsection numbers without padding.

| Item | Path relative to `books/biochem/` | Displayed number |
| --- | --- | --- |
| Chapter | `ch02/index.md` | 1.2 |
| Section | `ch02/02.04.md` | 1.2.4 |
| Standalone subsection | `ch02/02.04.04.md` | 1.2.4.4 |
| Subsection illustration | `ch02/02.04.04_assets/titration.svg` | |

Name artwork for its subject. Chapter and section paths stay stable when a chapter moves between
units. [Chemistry of Water](https://vosslab.github.io/bp-texts/biochem/ch02/).

## Page titles and summaries

- Put YAML front matter at the top of the file between two lines containing `---`. Keep the
  numbered page heading as a Markdown H1 below it.
- Use a topic-only `short_title` for the breadcrumb. The theme adds the displayed number, so the
  breadcrumb for the example below reads `1.2.4: Weak Acids and Bases`.
- Use `description: >-` with indented text for the summary displayed below the heading.
- Set `thumbnail` to a square SVG for unit, chapter, and section introductions. Resolve the path
  from the Markdown file's own directory. Standalone subsections use a shared icon with their
  summaries. [Worked Examples on pH and Buffers](https://vosslab.github.io/bp-texts/biochem/ch02/02.04.04/).

The section on weak acids and bases starts this way.
[Weak Acids and Bases, pH and pKa](https://vosslab.github.io/bp-texts/biochem/ch02/02.04/).

```markdown
---
short_title: Weak Acids and Bases
thumbnail: thumbnails/weak_acid_titration.svg
description: >-
  A weak acid loses or gains protons as pH changes. Its pKa marks the pH where its
  protonated and deprotonated forms are equally abundant.
---

# 1.2.4 Weak Acids and Bases, pH and pKa
```

## Headings and assets

- Keep inline subsections in the section's Markdown file. Put a short summary below the subsection
  heading and place `{: .bp-subsummary }` on the line immediately after the summary paragraph.
  [Weak Acids and Bases, pH and pKa](https://vosslab.github.io/bp-texts/biochem/ch02/02.04/).
- For a contents page, put the relevant heading first among H2s. The book, unit, chapter, and
  section branches use `Units`, `Chapters`, `Sections`, and `Subsections`, respectively. Put
  the contents page first within its navigation branch to generate a list from that branch's
  children. See [mkdocs.yml](../mkdocs.yml).
- Add the optional `previous_anchors` YAML list only when a new standalone subsection absorbs
  existing headings from its parent page. List their old heading IDs without the `#`. The theme
  puts those IDs on the subsection link in the parent contents list, so saved chapter or section
  URLs with those fragments still locate the link.
  [Introduction to Protein Analysis source](../books/biochem/ch04/04.05.01.md).
- Use paths relative to the Markdown file for ordinary page links and figures. The pH worked
  examples link to their titration illustration at `02.04.04_assets/titration.svg`. Give figures
  descriptive filenames and useful alt text.
  [How a buffer responds](https://vosslab.github.io/bp-texts/biochem/ch02/02.04.04/#how-a-buffer-responds).

## Source records and licenses

Keep each external credit near its material in the Markdown page. Start the comment with
`<!-- credit` on its own line and close it with `-->` on its own line. Leave a blank line before
and after the comment. Identify the item, author, and applicable license. Preserve LibreTexts
source titles and available identifiers as plain text. Use absolute URLs for license links.

```markdown

<!-- credit
**Source** pH and Buffers, earlier edition page 154179. Adapted from
[*Biochemistry Free and Easy*](https://biochem.oregonstate.edu/undergraduate/educational-resources)
by Kevin Ahern, Indira Rajagopal, and Taralyn Tan.

**Upstream sections** Introduction - Water and Buffers (edition page 7803) and
pH and Buffers (edition page 65980), each licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

**Earlier edition page license** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The material adapted from the two sections above retains its CC BY-NC-SA 4.0 terms.
-->

```

The MkDocs hook collects these blocks under Sources by page on the book's credits page.
[Credits and licenses](https://vosslab.github.io/bp-texts/biochem/credits/).
[devel/textbook_credits.py](../devel/textbook_credits.py).

When revising a chapter in stages, remove a record only after you fully replace the material it
covers. Keep credits for retained figures and other sourced items
independently, even when you replace the surrounding text. Reserve these records for external
sources and their reuse terms.
