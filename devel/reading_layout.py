"""Provide textbook introductions and contents in MkDocs navigation order."""

# Standard Library
import re
import logging
import pathlib

# PIP3 modules
import mkdocs.structure.nav
import mkdocs.structure.pages
import mkdocs.config.defaults


READING_PAGE = re.compile(
	r"biochem/(?:(?P<book>index)|(?P<unit>unit\d+/index)|"
	r"ch\d+/(?:(?P<chapter>index)|(?P<section>\d+\.\d+)|(?P<subsection>\d+\.\d+\.\d+)))\.md"
)
CONTENTS_LEVELS = {
	"book": ("unit", "Units"),
	"unit": ("chapter", "Chapters"),
	"chapter": ("section", "Sections"),
	"section": ("subsection", "Subsections"),
}
ART_LEVELS = {"unit", "chapter", "section"}
LOGGER = logging.getLogger("mkdocs.reading_layout")


#============================================
def thumbnail_path(page: mkdocs.structure.pages.Page, docs_dir: str) -> str:
	"""Convert the editor's page-relative art path to a site-root-relative path."""
	thumbnail = page.meta.get("thumbnail")
	if isinstance(thumbnail, str) and thumbnail:
		path = pathlib.PurePosixPath(page.file.src_uri).parent / thumbnail
		if (pathlib.Path(docs_dir) / path).is_file():
			return str(path)
	return ""


#============================================
def child_pages(
	page: mkdocs.structure.pages.Page, child_level: str,
) -> list[mkdocs.structure.pages.Page]:
	"""Return direct reading pages in their MkDocs navigation order."""
	if not page.parent or page.parent.children[0] != page:
		return []
	children = []
	for node in page.parent.children[1:]:
		destination = node.children[0] if node.is_section else node
		if not destination.is_page:
			continue
		reading_page = READING_PAGE.fullmatch(destination.file.src_uri)
		if reading_page and reading_page.lastgroup == child_level:
			children.append(destination)
	return children


#============================================
def contents_position(page: mkdocs.structure.pages.Page, label: str, body: str) -> int:
	"""Find where the authored contents heading ends in the rendered body."""
	title = next(iter(page.toc), None)
	if title:
		for heading in title.children:
			if heading.level == 2 and heading.title == label:
				pattern = rf'<h2\b[^>]*\sid="{re.escape(heading.id)}"[^>]*>.*?</h2>'
				match = re.search(pattern, body, re.DOTALL)
				if match:
					return match.end()
	return 0


#============================================
def on_page_context(
	context: dict[str, object],
	*,
	page: mkdocs.structure.pages.Page,
	config: mkdocs.config.defaults.MkDocsConfig,
	nav: mkdocs.structure.nav.Navigation,
) -> dict[str, object]:
	"""Expose the title, introduction, and contents for a textbook page."""
	reading_page = READING_PAGE.fullmatch(page.file.src_uri)
	if not reading_page or not (kind := reading_page.lastgroup):
		return context
	description = page.meta.get("description", "")
	thumbnail = thumbnail_path(page, config.docs_dir)
	if not description:
		LOGGER.warning("%s: Add a description to the page metadata.", page.file.src_uri)
	if kind in ART_LEVELS and not thumbnail:
		LOGGER.warning(
			"%s: Set thumbnail to an existing image path relative to the page (found %r).",
			page.file.src_uri, page.meta.get("thumbnail"),
		)

	title, title_end, body = (page.content or "").partition("</h1>")
	if not title_end:
		body = title
	child_level, label = CONTENTS_LEVELS.get(kind, ("", ""))
	position = contents_position(page, label, body) if label else 0
	entries = []
	if position:
		for child in child_pages(page, child_level):
			entries.append({
				"page": child,
				"chapters": child_pages(child, "chapter") if kind == "book" else [],
			})
	context["bp_reading"] = {
		"kind": kind,
		"description": description,
		"thumbnail": thumbnail,
		"title_html": f"{title}{title_end}" if title_end else "",
		"before_contents": body[:position],
		"after_contents": body[position:],
		"entries": entries,
	}
	return context
