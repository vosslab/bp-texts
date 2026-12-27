# Textbook YAML reference

Use this guide to find the record that controls a lesson's placement, preview, credits
or molecular viewer. The worked example follows
[5.3.3 Ion Exchange Chromatography](../books/biochem/ch05/05.03.03.md) from its source
file to the card on [5.3 Chromatography](../books/biochem/ch05/05.03.md).

## Navigation and lesson paths

- In [mkdocs.yml](../mkdocs.yml), `nav` is an ordered list. Each branch starts with its
  overview. In the chromatography branch, `biochem/ch05/05.03.md` comes first and
  `biochem/ch05/05.03.03.md` is one of its children.
- The filename supplies the number 5.3.3. The unit comes from the navigation branch.
  Keep the page in one branch and its chapter and section numbers consistent with its parents.
- Use `extra.lesson_redirects` for retired Markdown paths. Each key maps to a current
  page in the same book. Keep active paths out of the keys. For example, the old
  `biochem/ch05/05.08.md` now leads to `biochem/ch05/05.03.03.md`.

## Lesson front matter

The opening YAML block in the ion exchange lesson supplies the following values.

```yaml
---
short_title: Ion Exchange Chromatography
thumbnail: thumbnails/ion_exchange_chromatography.svg
summary: >-
  Ion exchange chromatography separates proteins by charge. Distinguish anion and cation
  exchange columns and predict how added salt helps release retained proteins.
sources:
  - work: ahern_rajagopal_tan_pdf_13
    section: Ion exchange chromatography (PDF pages 861-862)
    license: CC BY-NC
---
```

- Supply `short_title` and `summary` for every numbered page. The breadcrumb uses the short
  title. Only the parent page's navigation card shows the summary. Inline subsections
  have no summary.
- Resolve `thumbnail` relative to the lesson. The build requires it for units and
  chapters and checks every declared image. The book also illustrates each section.
- Each `sources` entry cites a `work` and a `section`. An explicit `license` takes
  precedence over the work's default for that citation.

## Work and scene records

- [sources.yml](../books/biochem/sources.yml) maps each work key to `title`, `authors`,
  `url` and `license`. Use an HTTP or HTTPS address or YAML `null` for `url`.
  The optional `license_note` appears with each citation. See the
  [registry example](FILE_FORMATS.md#works-and-page-sources).
- [molecular_views.yml](../devel/molecular_views.yml) maps each lesson's `data-view`
  key to an ordered list of scenes. Each scene has a unique `label` within that
  profile and nonempty `name`, `detail` and `script` fields. For example, the
  [taste lesson](../books/biochem/ch14/14.08.md) uses the `sucrose` profile.
  See [JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md#add-a-model).

## Verify an edit

- [Rebuild the site](USAGE.md#build-the-static-site) and check the parent card,
  lesson heading and breadcrumb. Open the cited passage under Sources by page on the
  generated Credits and licenses page.
- For an edited scene, open **Explore in 3D** and check the matching button and atom
  selection. See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common errors.
