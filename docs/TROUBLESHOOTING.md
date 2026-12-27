# Textbook troubleshooting

Use these checks to diagnose textbook links, missing illustrations and build errors
while [previewing an edit](USAGE.md#preview-the-book-locally).

## Link opens at page top

- Check the fragment after `#` in the link against the heading's `id` in the built page. The
  subject index and some lesson links target individual headings. See
  [Subject index](https://vosslab.github.io/bp-texts/biochem/back/subject_index/).
- When editing a heading with existing inbound links, preserve its previous ID with an inline
  attribute such as `{#induced-fit}`.
  [Induced fit at the active site](https://vosslab.github.io/bp-texts/biochem/ch07/07.03/#induced-fit).
- For a new link, copy the current fragment from the rendered page's table of contents.
  Recheck that the link opens at the intended passage.

## Card shows old artwork

- Restart the preview after editing. The preview script builds the site once at startup.
- Check the child page's `thumbnail` path relative to its Markdown file. A chapter card uses
  the chapter overview's field. A section card uses the section's own field.
- For a missing or excluded thumbnail error, check the filename and capitalization against
  the source image. See [FILE_FORMATS.md](FILE_FORMATS.md#page-titles-and-summaries).

## Credits fail to build

- For `unknown source work`, match the cited `work` to a key in the book's
  [sources.yml](../books/biochem/sources.yml). The error identifies the lesson and list item.
- For an error about the credits marker, restore one `<!-- page-credits -->` in
  [credits.md](../books/biochem/credits.md). The build fills it from the source records.
- For a missing item credit, check the opening and closing lines and blank lines around the
  [credit comment](FILE_FORMATS.md#item-credits). Rebuild and find the item under its lesson.

## Model stays on the illustration

- Serve the built site over HTTP. Check that JavaScript is enabled and that the viewer
  can load the PDB file and local JSmol runtime. The illustration and PDB link remain
  available when the viewer cannot start.
- For `unknown molecular view`, match `data-view` to a profile in
  [molecular_views.yml](../devel/molecular_views.yml). Follow the
  [model example](JSMOL_AND_PDB_IMAGING.md#add-a-model) for file placement and syntax.
