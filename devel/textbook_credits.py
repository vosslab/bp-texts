"""Collect each book's work citations and item credits in navigation order."""

# Standard Library
import re
import html
import textwrap
import posixpath
import urllib.parse

# PIP3 modules
import yaml
import mkdocs.exceptions
import mkdocs.utils.meta
import mkdocs.structure.nav
import mkdocs.structure.files
import mkdocs.structure.pages
import mkdocs.config.defaults

CREDITS_MARKER = "<!-- page-credits -->"
HEADING = re.compile(r"^#[ \t]+(.+?)(?:[ \t]+#+)?(?:[ \t]+\{#[^}\s]+\})?[ \t]*$", re.MULTILINE)
SOURCE_COMMENT = re.compile(
	r"^[ \t]*<!-- credit[ \t]*\n(?P<credit>(?:(?!-->).)*?)^[ \t]*-->[ \t]*$"
	r"|<!--.*?-->",
	re.MULTILINE | re.DOTALL,
)
CC_LICENSE = re.compile(r"CC (BY(?:-NC)?(?:-SA)?) (1\.0|2\.0|2\.5|3\.0|4\.0)")
RESTRICTED_TERMS = re.compile(
	r"\b(?:BY[\s_\u2010-\u2015-]+(?:NC[\s_\u2010-\u2015-]+)?ND|"
	r"(?P<term>No[\s_-]?Deriv(?:s|atives|ative Works)?)|may\s+not\s+be\s+sublicensed)\b",
	re.IGNORECASE,
)
WEB_URL = re.compile(r"https?://[^/\s<>?#]+(?:[/?#][^\s<>]*)?")


#============================================
class _RegistryLoader(yaml.SafeLoader):
	"""Reject duplicate registry keys before PyYAML constructs the mapping."""

	def construct_mapping(self, node: yaml.Node, deep: bool = False) -> dict:
		if isinstance(node, yaml.MappingNode):
			self.flatten_mapping(node)
			keys = set()
			for key_node, _ in node.value:
				if not isinstance(key_node, yaml.ScalarNode):
					continue
				key = key_node.value
				if key in keys:
					raise yaml.constructor.ConstructorError(
						problem=f"duplicate key {key!r}", problem_mark=key_node.start_mark
					)
				keys.add(key)
		return super().construct_mapping(node, deep=deep)


#============================================
def _credit_records(source: str) -> list[str]:
	"""Collect marked item comments while leaving ordinary comments out of the credits."""
	records = []
	for comment in SOURCE_COMMENT.finditer(source):
		credit = textwrap.dedent(comment.group("credit") or "").strip()
		if credit:
			records.append(credit)
	return records


#============================================
def _check_fields(record: object, required: set[str], optional: set[str], location: str) -> None:
	"""Require the declared record fields and flag misspellings at the source."""
	if not isinstance(record, dict):
		raise mkdocs.exceptions.BuildError(f"{location}: expected a mapping")
	missing = required - record.keys()
	unknown = record.keys() - required - optional
	if missing or unknown:
		raise mkdocs.exceptions.BuildError(
			f"{location}: missing fields {sorted(missing)}, unknown fields {sorted(unknown, key=str)}"
		)


#============================================
def _check_text(value: object, field: str, location: str) -> None:
	"""Require a single line of text with no surrounding whitespace."""
	if not isinstance(value, str) or not value or value != value.strip() or value.splitlines() != [value]:
		raise mkdocs.exceptions.BuildError(f"{location}: '{field}' must be nonempty single-line text")


#============================================
def _read_works(file: mkdocs.structure.files.File) -> dict:
	"""Validate the works registry before rendering any citations."""
	try:
		loader = _RegistryLoader(file.content_string)
		try:
			works = loader.get_single_data()
		finally:
			loader.dispose()
	except yaml.YAMLError as error:
		if isinstance(error, yaml.MarkedYAMLError) and error.problem_mark is not None:
			line = error.problem_mark.line + 1
			raise mkdocs.exceptions.BuildError(f"{file.src_uri}:{line}: {error.problem}") from error
		raise mkdocs.exceptions.BuildError(f"{file.src_uri}: invalid YAML\n{error}") from error
	if not isinstance(works, dict):
		raise mkdocs.exceptions.BuildError(f"{file.src_uri}: expected a mapping of work keys to records")
	for key, record in works.items():
		location = f"{file.src_uri} ({key!r})"
		_check_text(key, "work key", location)
		_check_fields(record, {"title", "authors", "url", "license"}, {"license_note"}, location)
		for field in ("title", "authors", "license"):
			_check_text(record[field], field, location)
		if "license_note" in record:
			_check_text(record["license_note"], "license_note", location)
		url = record["url"]
		if url is not None and (not isinstance(url, str) or not WEB_URL.fullmatch(url)):
			raise mkdocs.exceptions.BuildError(f"{location}: 'url' must be an HTTP(S) URL or null")
	return works


#============================================
def _markdown_text(value: str) -> str:
	"""Render registry strings as plain text within the generated Markdown."""
	text = re.sub(r"([\\`*_\[\]])", r"\\\1", html.escape(value, quote=False))
	return text


#============================================
def _license_label(license_name: str) -> str:
	"""Link versioned Creative Commons licenses without guessing unspecified versions."""
	match = CC_LICENSE.fullmatch(license_name)
	if match:
		kind, version = match.groups()
		label = f"[{license_name}](https://creativecommons.org/licenses/{kind.lower()}/{version}/)"
	elif license_name == "license not stated":
		label = "license not stated in the source section"
	else:
		label = _markdown_text(license_name)
	return label


#============================================
def _work_credits(citations: object, works: dict, path: str) -> list[str]:
	"""Resolve a page's sources to named works and the terms applicable to each section."""
	if not isinstance(citations, list):
		raise mkdocs.exceptions.BuildError(f"{path}: 'sources' must be a list")
	records = []
	for number, citation in enumerate(citations, start=1):
		location = f"{path} (sources item {number})"
		_check_fields(citation, {"work", "section"}, {"license"}, location)
		for field, value in citation.items():
			_check_text(value, field, location)
		key = citation["work"]
		if key not in works:
			raise mkdocs.exceptions.BuildError(f"{location}: unknown source work {key!r}")
		work = works[key]
		title = _markdown_text(work["title"])
		if work["url"] is not None:
			title = f"[{title}](<{work['url']}>)"
		section = _markdown_text(citation["section"])
		authors = _markdown_text(work["authors"])
		license_name = _license_label(citation.get("license", work["license"]))
		entry = f"- **{section}** from *{title}* ({authors}, {license_name})."
		if "license_note" in work:
			note = _markdown_text(work["license_note"])
			entry += f" {note}"
		records.append(entry)
	return records


#============================================
def _navigation_credits(items: list, records: dict[str, str], level: int = 3) -> list[str]:
	"""Group credited pages under their book's navigation headings."""
	blocks = []
	for item in items:
		if isinstance(item, mkdocs.structure.pages.Page):
			entry = records.pop(item.file.src_uri, None)
			if entry:
				blocks.append(entry)
		elif isinstance(item, mkdocs.structure.nav.Section) and item.children:
			first = item.children[0]
			index_section = isinstance(first, mkdocs.structure.pages.Page) and first.file.name == "index"
			show_heading = level == 3 or index_section
			children = _navigation_credits(item.children, records, level + int(show_heading))
			if children and show_heading:
				blocks.append(f"{'#' * min(level, 6)} {item.title}")
			blocks.extend(children)
	return blocks


#============================================
def _book_credits(
	book_home: mkdocs.structure.files.File,
	credits: mkdocs.structure.files.File,
	files: mkdocs.structure.files.Files,
	nav: mkdocs.structure.nav.Navigation,
) -> str:
	"""Read raw page metadata before rendering and assemble the current book's credits."""
	book = posixpath.dirname(book_home.src_uri)
	registry = files.get_file_from_path(f"{book}/sources.yml")
	works = _read_works(registry) if registry is not None else {}
	records = {}
	for file in files.documentation_pages():
		if not file.src_uri.startswith(f"{book}/") or file is credits:
			continue
		body, metadata = mkdocs.utils.meta.get_data(file.content_string)
		citations = _work_credits(metadata.get("sources", []), works, file.src_uri)
		items = _credit_records(body)
		if not citations and not items:
			continue
		heading = HEADING.search(body)
		title = heading.group(1) if heading else file.page.title or file.name
		title = title.replace("[", r"\[").replace("]", r"\]")
		path = posixpath.relpath(file.src_uri, book)
		entry = [f"**[{title}](<{path}>)**"]
		if citations:
			entry.append("\n".join(citations))
		entry.extend(items)
		records[file.src_uri] = "\n\n".join(entry)

	book_section = book_home.page.parent
	items = book_section.children if book_section is not None else nav.items
	blocks = _navigation_credits(items, records)
	# Published pages can carry credits without an entry in navigation.
	if records:
		blocks.append("### Other credited pages")
		blocks.extend(records.values())
	if blocks:
		blocks.insert(0, "## Sources by page")
	content = "\n\n".join(blocks)
	return content


#============================================
def on_files(
	files: mkdocs.structure.files.Files,
	*,
	config: mkdocs.config.defaults.MkDocsConfig,
) -> None:
	"""Reject explicit restrictions before publication and keep registries private."""
	for file in files:
		if file.src_uri.endswith((".md", ".svg", ".yml", ".yaml", ".txt", ".html")):
			notice = RESTRICTED_TERMS.search(html.unescape(urllib.parse.unquote(file.content_string)))
			if notice:
				raise mkdocs.exceptions.BuildError(
					f"{file.src_uri}: {notice[0]!r} restricts reuse. Replace the item and its assets."
				)
	for file in files.documentation_pages():
		book, _, name = file.src_uri.partition("/")
		if name == "index.md":
			registry = files.get_file_from_path(f"{book}/sources.yml")
			if registry is not None:
				registry.inclusion = mkdocs.structure.files.InclusionLevel.EXCLUDED


#============================================
def on_nav(
	nav: mkdocs.structure.nav.Navigation,
	*,
	config: mkdocs.config.defaults.MkDocsConfig,
	files: mkdocs.structure.files.Files,
) -> None:
	"""Populate each Credits source file in memory before MkDocs renders any page."""
	for file in files.documentation_pages():
		book, _, name = file.src_uri.partition("/")
		if name != "index.md":
			continue
		credits = files.get_file_from_path(f"{book}/credits.md")
		if credits is None:
			if files.get_file_from_path(f"{book}/sources.yml") is not None:
				raise mkdocs.exceptions.BuildError(f"{book}/credits.md: required for the book's registry")
			continue
		original = credits.content_string
		if original.count(CREDITS_MARKER) != 1:
			raise mkdocs.exceptions.BuildError(f"{credits.src_uri}: expected one {CREDITS_MARKER} marker")
		generated = _book_credits(file, credits, files, nav)
		credits.content_string = original.replace(CREDITS_MARKER, generated)
