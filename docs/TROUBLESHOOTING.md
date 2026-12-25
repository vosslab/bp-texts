# Textbook troubleshooting

Use these checks when a link opens at a different passage than expected.

## Link opens at page top

- Check the fragment after `#` in the link against the heading's `id` in the built page. The
  subject index and some lesson links target individual headings. See
  [Subject index](https://vosslab.github.io/bp-texts/biochem/back/subject_index/).
- When editing a heading with existing inbound links, preserve its previous ID with an inline
  attribute such as `{#induced-fit}`.
  [Induced fit at the active site](https://vosslab.github.io/bp-texts/biochem/ch07/07.03/#induced-fit).
- For a new link, copy the current fragment from the rendered page's table of contents.
  Recheck that the link opens at the intended passage.
