# Publishing textbooks with GitHub Releases

Build PDF and EPUB 3 editions locally and attach them to a versioned GitHub Release.
Students download the whole book, a unit or a chapter from its GitHub Pages overview.
Keep generated editions out of repository history and the `dist/` site build.

**Current status.** This guide defines the publishing workflow. The local exporter and
site download buttons are planned. The existing [Pages build](USAGE.md#build-the-static-site)
publishes web content only. The [PDF recovery tools](USAGE.md#recover-a-pdf-for-review)
convert source PDFs into editable drafts.

## Why use release assets?

A trial rendering of *Upper-Level Introductory Biochemistry* produced a 240 MiB PDF.
Building once per edition lets students read offline without asking their devices to
assemble the book. [GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
can host these files separately from the website. An instructor can keep assigning the
same edition after the online lessons change.

## Name the edition and files

Use one release tag for all downloads from the same book edition. Include the edition
identifier in each publication and its release notes. Keep filenames stable across
editions. Pad unit and chapter numbers in filenames and display them without padding.

| Download page | PDF asset | EPUB asset |
| --- | --- | --- |
| Whole book | `biochemistry.pdf` | `biochemistry.epub` |
| Unit 1 | `biochemistry-unit01.pdf` | `biochemistry-unit01.epub` |
| Chapter 5 | `biochemistry-ch05.pdf` | `biochemistry-ch05.epub` |

The current biochemistry book has four units and fourteen chapters. A complete edition
therefore has 19 selections and 38 files. Derive the selections from the book's navigation
so the inventory follows the structure of each edition.

## Assemble the downloads

1. Create a local working folder for the edition under `LOCAL_ONLY/`. Use the same
   Markdown, illustrations and source records for both formats.
2. Follow [mkdocs.yml](../mkdocs.yml) for reading order and unit membership. Include
   standalone subsections with their parent sections. Keep chapter-first numbering
   in excerpts so assignments match the website.
3. Render the [textbook Markdown](FILE_FORMATS.md) with its configured extensions.
   Preserve headings, equations, tables, captions and alt text. Embed the figures.
   Give each interactive model a static illustration and a link to the online viewer.
4. Include the applicable source, license, figure and exercise credits in each download.
   A student who downloads a single chapter should have its credits offline.
5. Resolve links within the selection to local destinations. Link to the published
   website for lessons outside the selection. When combining pages, qualify heading IDs
   with their source paths and rewrite links so repeated headings such as "Glossary"
   lead to the correct lesson.

## Check both formats

- **PDF.** Render with WeasyPrint. Check contents and bookmarks against the selected
  lessons. Inspect page breaks around figures, captions, equations and wide tables.
- **EPUB.** Package a reflowable EPUB 3 with a navigation document and bundled images.
  Run [EPUBCheck](https://www.w3.org/publishing/epubcheck/) and check that reading order
  and figure labels remain clear when the reader increases the text size.
- **Both.** Open the files offline. Check that illustrations, credits and internal links
  work without the local preview server. Verify that each selection has both formats.

## Publish and link an edition

1. Prepare a draft GitHub Release for the edition. Attach the checked files and summarize
   the changes since the previous edition in the release notes.
2. Publish the release and verify that each public download opens the expected book,
   selection, edition and format. Leave unavailable downloads off the site.
3. Link the book, unit and chapter overviews to their verified assets. Use the release
   tag in each [download URL](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases)
   so publishing another book cannot redirect existing links.
4. For a revised edition, publish a new set of assets and update the relevant overview
   links. Preserve earlier releases for existing assignments.

For example, substitute the published edition tag for `<tag>` in these Chapter 5 URLs.

```text
https://github.com/vosslab/bp-texts/releases/download/<tag>/biochemistry-ch05.pdf
https://github.com/vosslab/bp-texts/releases/download/<tag>/biochemistry-ch05.epub
```
