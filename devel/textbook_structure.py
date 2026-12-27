"""Build textbook navigation records and supply semantics for rendered Markdown."""

# Standard Library
import dataclasses
import html.parser
import pathlib
import posixpath
import re
import urllib.parse

# PIP3 modules
import defusedxml.common
import defusedxml.ElementTree as ET
import jinja2
from mkdocs import exceptions, utils
from mkdocs.config import defaults
from mkdocs.structure.files import File, Files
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
	summary: str | None = None
	thumbnail: str | None = None
	children: list["TextbookPage"] = dataclasses.field(default_factory=list)


#============================================
def on_files(files: Files, *, config: defaults.MkDocsConfig) -> Files:
	"""Keep former lesson URLs usable without adding duplicate pages to nav or search."""
	for source, destination in config.extra.get("lesson_redirects", {}).items():
		book, _, relative = source.partition("/")
		target = files.get_file_from_path(destination)
		if book in ("", ".", "..") or not LESSON.fullmatch(relative):
			raise exceptions.BuildError(f"Invalid former lesson path: {source}")
		if not target or not target.is_documentation_page() or not destination.startswith(f"{book}/"):
			raise exceptions.BuildError(f"Invalid lesson redirect: {source} to {destination}")
		former = File.generated(config, source, content="")
		if files.get_file_from_path(source) or files.get_file_from_path(former.dest_uri):
			raise exceptions.BuildError(f"{source}: redirect would replace an existing page")
		url = html.escape(utils.get_relative_url(target.url, former.url))
		content = (
			'<!doctype html><html lang="en"><meta charset="utf-8"><title>Lesson moved</title>'
			'<meta name="robots" content="noindex">'
			f'<noscript><meta http-equiv="refresh" content="0;url={url}"></noscript>'
			f'<p><a href="{url}">Open the relocated lesson</a></p>'
			'<script>location.replace(document.links[0].href + location.search + location.hash)</script></html>'
		)
		files.append(File.generated(config, former.dest_uri, content=content))
	return files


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
		prefix = f"Ch {number}"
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
def _thumbnail_url(page: pages.Page, files: Files, *, required: bool = False) -> str | None:
	"""Resolve declared artwork to a local image copied by the build."""
	source = page.file.src_uri
	if not required and page.meta.get("thumbnail") is None:
		return None
	thumbnail = _required_metadata(page, "thumbnail")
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
	thumbnail = _thumbnail_url(page, files, required=level in ("unit", "chapter"))
	if parent is None:
		if not isinstance(branch, nav.Section) or branch.children[0] is not page:
			raise exceptions.BuildError(f"{source}: list the book home first in its nav branch")
		link = PageLink(page.url, page.title, ICON[level])
		record = TextbookPage(
			book, level, None, None, link, link, page.title,
			summary=page.meta.get("summary"), thumbnail=thumbnail,
		)
	else:
		expected_level = PARENT_LEVEL.get(level)
		if book != parent.book:
			raise exceptions.BuildError(f"{source}: keep the page in the {book} nav branch")
		if expected_level != parent.level:
			raise exceptions.BuildError(f"{source}: place the page under its {expected_level} in nav")
		unit = local_number[0] if level == "unit" else parent.unit
		number = ".".join(str(part) for part in local_number)
		if level in ("section", "subsection") and number.rsplit(".", 1)[0] != parent.number:
			raise exceptions.BuildError(f"{source}: its path does not match its {expected_level} in nav")
		label = _page_label(level, number, _required_metadata(page, "short_title"))
		link = PageLink(page.url, label, ICON[level])
		trail = (*parent.trail, parent.link) if level != "unit" else ()
		summary = _required_metadata(page, "summary")
		record = TextbookPage(book, level, number, unit, link, parent.home, page.title, trail, summary, thumbnail)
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


#============================================
def _webp_dimensions(path: pathlib.Path) -> tuple[int, int] | None:
	"""Read the dimensions from the first chunk of a WebP file."""
	with path.open("rb") as stream:
		header = stream.read(30)
	if len(header) < 30 or header[:4] != b"RIFF" or header[8:12] != b"WEBP":
		return None
	chunk = header[12:16]
	if chunk == b"VP8X":
		return 1 + int.from_bytes(header[24:27], "little"), 1 + int.from_bytes(header[27:30], "little")
	if chunk == b"VP8L" and header[20] == 0x2F:
		bits = int.from_bytes(header[21:25], "little")
		return 1 + (bits & 0x3FFF), 1 + ((bits >> 14) & 0x3FFF)
	if chunk == b"VP8 " and header[23:26] == b"\x9d\x01\x2a":
		return int.from_bytes(header[26:28], "little") & 0x3FFF, int.from_bytes(header[28:30], "little") & 0x3FFF
	return None


#============================================
def _svg_dimensions(path: pathlib.Path) -> tuple[float, float] | None:
	"""Use intrinsic SVG dimensions, or the viewBox for a vector with no intrinsic size."""
	try:
		attrs = ET.parse(path).getroot().attrib
	except (ET.ParseError, defusedxml.common.DefusedXmlException):
		return None
	width = attrs.get("width")
	height = attrs.get("height")
	if width is None and height is None:
		viewbox = re.split(r"[\s,]+", attrs.get("viewBox", "").strip())
		if len(viewbox) == 4:
			width, height = viewbox[2:]
	if width is None or height is None:
		return None
	dimensions = [re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)(?:px)?", value) for value in (width, height)]
	if not all(dimensions):
		return None
	return float(dimensions[0][1]), float(dimensions[1][1])


#============================================
class _PageSemantics(html.parser.HTMLParser):
	"""Add artwork and attributes to rendered Markdown without reserializing its content."""

	def __init__(self, content: str, page: pages.Page, files: Files) -> None:
		super().__init__(convert_charrefs=False)
		self.page = page
		self.files = files
		self.destination = posixpath.dirname(page.file.dest_uri)
		title = next(iter(page.toc), None)
		self.skip_id = title.id if title is not None else None
		self.line_offsets = [0, *(line.end() for line in re.finditer("\n", content))]
		self.additions: list[tuple[int, str]] = []
		self.table_headers: list[bool] = []
		self.image_count = 0

	def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
		values = dict(attrs)
		added = []
		if tag == "section" and "bp-bookend--objectives" in (values.get("class") or "").split():
			thumbnail = _thumbnail_url(self.page, self.files)
			if thumbnail:
				src = html.escape(utils.get_relative_url(thumbnail, self.page.url))
				line, column = self.getpos()
				position = self.line_offsets[line - 1] + column + len(self.get_starttag_text())
				image = f'<img class="bp-thumbnail" src="{src}" alt="" width="160" height="160">'
				self.additions.append((position, image))
		elif tag == "table":
			self.table_headers.append(False)
		elif tag == "thead" and self.table_headers:
			self.table_headers[-1] = True
		elif tag == "th" and self.table_headers and self.table_headers[-1] and "scope" not in values:
			added.append('scope="col"')
		elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
			if self.skip_id and values.get("id") == self.skip_id and "tabindex" not in values:
				added.append('tabindex="-1"')
		elif tag == "img" and values.get("src"):
			self.image_count += 1
			added.extend(self._image_size(values))
			# Keep the first illustrations eager because they may appear in the initial viewport.
			if self.image_count > 2 and "loading" not in values and values.get("fetchpriority") != "high":
				added.append('loading="lazy"')
		if added:
			line, column = self.getpos()
			position = self.line_offsets[line - 1] + column + len(tag) + 1
			self.additions.append((position, " " + " ".join(added)))

	def handle_endtag(self, tag: str) -> None:
		if tag == "thead" and self.table_headers:
			self.table_headers[-1] = False
		elif tag == "table" and self.table_headers:
			self.table_headers.pop()

	def _image_size(self, attrs: dict[str, str | None]) -> list[str]:
		"""Fill missing dimensions using the local image aspect ratio and any authored size."""
		if "width" in attrs and "height" in attrs:
			return []
		url = urllib.parse.urlsplit(attrs["src"])
		if url.scheme or url.netloc or url.path.startswith("/"):
			return []
		path = posixpath.normpath(posixpath.join(self.destination, urllib.parse.unquote(url.path)))
		file = self.files.get_file_from_path(path)
		if file is None or not file.abs_src_path:
			return []
		source = pathlib.Path(file.abs_src_path)
		sizing = {".webp": _webp_dimensions, ".svg": _svg_dimensions}
		if source.suffix not in sizing:
			return []
		size = sizing[source.suffix](source)
		if size is None or min(size) <= 0:
			return []
		width, height = size
		if "width" in attrs:
			authored_width = attrs["width"] or ""
			if re.fullmatch(r"[1-9][0-9]*", authored_width):
				return [f'height="{max(1, round(height * int(authored_width) / width))}"']
		elif "height" in attrs:
			authored_height = attrs["height"] or ""
			if re.fullmatch(r"[1-9][0-9]*", authored_height):
				return [f'width="{max(1, round(width * int(authored_height) / height))}"']
		else:
			return [f'width="{max(1, round(width))}"', f'height="{max(1, round(height))}"']
		return []


#============================================
def on_page_content(content: str, *, page: pages.Page, config: defaults.MkDocsConfig, files: Files) -> str:
	"""Add objective artwork, focus, table scope and image attributes after link resolution."""
	parser = _PageSemantics(content, page, files)
	parser.feed(content)
	parser.close()
	fragments = []
	start = 0
	for position, addition in parser.additions:
		fragments.extend((content[start:position], addition))
		start = position
	fragments.append(content[start:])
	return "".join(fragments)
