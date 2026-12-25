"""Build textbook navigation records after MkDocs reads the page metadata."""

# Standard Library
import dataclasses
import posixpath
import re

# PIP3 modules
import jinja2
from mkdocs import exceptions
from mkdocs.config import defaults
from mkdocs.structure.files import Files
from mkdocs.structure import nav
from mkdocs.structure import pages


UNIT = re.compile(r"unit([0-9]{2})/index\.md")
CHAPTER = re.compile(r"ch([0-9]{2})/index\.md")
LESSON = re.compile(r"ch([0-9]{2})/([0-9]{2})\.([0-9]{2})(?:\.([0-9]{2}))?\.md")
PARENT_LEVEL = {"unit": "book", "chapter": "unit", "section": "chapter", "subsection": "section"}
ICON = {
	"book": "book",
	"unit": "layers",
	"chapter": "book-open-variant",
	"section": "file-document",
	"subsection": "format-paragraph",
}


@dataclasses.dataclass(frozen=True)
class PageLink:
	url: str
	label: str
	icon: str


@dataclasses.dataclass
class TextbookPage:
	book: str
	level: str
	number: str | None
	unit: int | None
	link: PageLink
	home: PageLink
	title: str
	trail: tuple[PageLink, ...] = ()
	description: str | None = None
	thumbnail: str | None = None
	children: list["TextbookPage"] = dataclasses.field(default_factory=list)


#============================================
def _page_level(source: str, relative: str) -> tuple[str, tuple[int, ...]]:
	"""Classify a path and read its unpadded local numbering."""
	if relative == "index.md":
		return "book", ()
	if relative == "credits.md" or relative.startswith(("front/", "back/")):
		return "matter", ()
	unit = UNIT.fullmatch(relative)
	if unit and int(unit[1]) > 0:
		return "unit", (int(unit[1]),)
	chapter = CHAPTER.fullmatch(relative)
	if chapter and int(chapter[1]) > 0:
		return "chapter", (int(chapter[1]),)
	lesson = LESSON.fullmatch(relative)
	if lesson and lesson[1] == lesson[2]:
		numbers = tuple(int(number) for number in lesson.groups()[1:] if number is not None)
		if all(numbers):
			level = "subsection" if len(numbers) == 3 else "section"
			return level, numbers
	raise exceptions.BuildError(f"Invalid textbook page path: {source}")


#============================================
def _page_label(level: str, number: str, short_title: str) -> str:
	"""Use conventional labels without extracting numbers from a title."""
	prefix = number
	if level == "unit":
		prefix = f"Unit {number}"
	elif level == "chapter":
		chapter = number.split(".")[1]
		prefix = f"Ch {chapter}"
	label = f"{prefix}: {short_title}"
	return label


#============================================
def _required_metadata(page: pages.Page, field: str) -> str:
	"""Require the text a numbered page needs to appear in its parent cards."""
	value = page.meta.get(field)
	if not isinstance(value, str) or not value.strip():
		raise exceptions.BuildError(f"{page.file.src_uri}: add {field} to its front matter")
	return value


#============================================
def _thumbnail_url(page: pages.Page, level: str, files: Files) -> str | None:
	"""Resolve declared artwork to a local image copied by the build."""
	source = page.file.src_uri
	thumbnail = page.meta.get("thumbnail")
	if level in ("unit", "chapter") or thumbnail is not None:
		thumbnail = _required_metadata(page, "thumbnail")
	if thumbnail is None:
		return None
	path = posixpath.normpath(posixpath.join(posixpath.dirname(source), thumbnail))
	image = files.get_file_from_path(path)
	if image is None or not image.is_media_file() or not image.inclusion.is_included():
		raise exceptions.BuildError(f"{source}: thumbnail is missing or excluded from the build: {thumbnail}")
	return image.url


#============================================
def _record_branch(
	page: pages.Page,
	branch: nav.Section | pages.Page | None,
	parent: TextbookPage | None,
	paths: dict[str, tuple[str, str, tuple[int, ...]]],
	records: dict[str, TextbookPage],
	files: Files,
) -> None:
	"""Read the landing page and its immediate children in MkDocs nav order."""
	source = page.file.src_uri
	book, level, local_number = paths[source]
	if source in records:
		raise exceptions.BuildError(f"{source}: list the page once in nav")
	thumbnail = _thumbnail_url(page, level, files)
	if parent is None:
		if not isinstance(branch, nav.Section) or branch.children[0] is not page:
			raise exceptions.BuildError(f"{source}: list the book home first in its nav branch")
		link = PageLink(page.url, page.title, ICON[level])
		record = TextbookPage(
			book, level, None, None, link, link, page.title,
			description=page.meta.get("description"), thumbnail=thumbnail,
		)
	else:
		expected_level = PARENT_LEVEL.get(level)
		if book != parent.book:
			raise exceptions.BuildError(f"{source}: keep the page in the {book} nav branch")
		if expected_level != parent.level:
			raise exceptions.BuildError(f"{source}: place the page under its {expected_level} in nav")
		unit = local_number[0] if level == "unit" else parent.unit
		displayed = local_number if level == "unit" else (unit, *local_number)
		number = ".".join(str(part) for part in displayed)
		if level in ("section", "subsection") and number.rsplit(".", 1)[0] != parent.number:
			raise exceptions.BuildError(f"{source}: its path does not match its {expected_level} in nav")
		label = _page_label(level, number, _required_metadata(page, "short_title"))
		link = PageLink(page.url, label, ICON[level])
		trail = (*parent.trail, parent.link) if level != "unit" else ()
		description = _required_metadata(page, "description")
		record = TextbookPage(book, level, number, unit, link, parent.home, page.title, trail, description, thumbnail)
		parent.children.append(record)
	records[source] = record

	if isinstance(branch, nav.Section):
		for child in branch.children[1:]:
			entry = next(iter(child.children), None) if isinstance(child, nav.Section) else child
			if not isinstance(entry, pages.Page):
				continue
			entry_source = entry.file.src_uri
			if entry_source not in paths:
				raise exceptions.BuildError(f"{entry_source}: keep pages outside the book out of its nav branch")
			if paths[entry_source][1] != "matter":
				_record_branch(entry, child, record, paths, records, files)


#============================================
def on_env(env: jinja2.Environment, *, config: defaults.MkDocsConfig, files: Files) -> jinja2.Environment:
	"""Expose the page records to templates, including book context for matter."""
	source_pages = {}
	paths = {}
	for file in files.documentation_pages():
		book, separator, relative = file.src_uri.partition("/")
		if separator:
			level, number = _page_level(file.src_uri, relative)
			source_pages[file.src_uri] = file.page
			paths[file.src_uri] = (book, level, number)

	records = {}
	for source, (_, level, _) in paths.items():
		if level == "book":
			page = source_pages[source]
			_record_branch(page, page.parent, None, paths, records, files)

	for source, (book, level, _) in paths.items():
		if source in records:
			continue
		if level != "matter":
			raise exceptions.BuildError(f"{source}: include the page in its book's nav branch")
		home = records.get(f"{book}/index.md")
		if home is None:
			raise exceptions.BuildError(f"{source}: missing the book home {book}/index.md")
		page = source_pages[source]
		link = PageLink(page.url, page.title, "file-document")
		records[source] = TextbookPage(book, level, None, None, link, home.link, page.title)
	env.globals["textbook_pages"] = records
	return env
