"""Collect biochemistry source records on the book's Credits page."""

# Standard Library
import re
import posixpath
import textwrap

# PIP3 modules
from mkdocs.structure.nav import Section
from mkdocs.structure.files import Files
from mkdocs.structure.pages import Page
from mkdocs.config.defaults import MkDocsConfig

CREDITS_PAGE = "biochem/credits.md"
CREDITS_MARKER = "<!-- page-credits -->"
HEADING = re.compile(r"^#[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", re.MULTILINE)
GROUP_INDEX = re.compile(r"biochem/(?:unit|ch)[0-9]{2}/index\.md")
SOURCE_COMMENT = re.compile(
	r"^[ \t]*<!-- credit[ \t]*\n(?P<credit>(?:(?!-->).)*?)^[ \t]*-->[ \t]*$"
	r"|<!--.*?-->",
	re.MULTILINE | re.DOTALL,
)


#============================================
def _credit_records(source: str) -> list[str]:
	"""Collect marked credit comments from the page's Markdown."""
	records = []
	for comment in SOURCE_COMMENT.finditer(source):
		credit = textwrap.dedent(comment.group("credit") or "").strip()
		if credit:
			records.append(credit)
	return records


#============================================
def _page_title(page: Page, source: str) -> str:
	"""Use the current Markdown H1, regardless of rendering order or sidebar labels."""
	heading = HEADING.search(source)
	title = heading.group(1) if heading else page.title or page.file.name
	return title


#============================================
def _page_credits(page: Page) -> list[str]:
	"""Link each credited page using a label that stays out of the table of contents."""
	if page.file.src_uri == CREDITS_PAGE:
		return []
	source = page.file.content_string
	records = _credit_records(source)
	if not records:
		return []
	title = _page_title(page, source).replace("[", r"\[").replace("]", r"\]")
	path = posixpath.relpath(page.file.src_uri, posixpath.dirname(CREDITS_PAGE))
	return [f"**[{title}]({path})**", *records]


#============================================
def _section_credits(section: Section, level: int = 3) -> list[str]:
	"""Follow nav order and keep headings for units, chapters, front and back matter."""
	blocks = []
	for child in section.children:
		if isinstance(child, Page):
			blocks.extend(_page_credits(child))
		elif isinstance(child, Section):
			first = child.children[0]
			group_index = isinstance(first, Page) and GROUP_INDEX.fullmatch(first.file.src_uri)
			is_group = group_index or level == 3
			children = _section_credits(child, level + int(bool(is_group)))
			if not children:
				continue
			if is_group:
				title = _page_title(first, first.file.content_string) if group_index else child.title
				blocks.append(f"{'#' * level} {title}")
			blocks.extend(children)
	return blocks


#============================================
def on_page_markdown(markdown: str, *, page: Page, config: MkDocsConfig, files: Files) -> str:
	"""Insert source records at the Credits marker for the current build."""
	if page.file.src_uri != CREDITS_PAGE or CREDITS_MARKER not in markdown:
		return markdown
	book = page.parent.parent
	blocks = _section_credits(book)
	historical_records = []
	for file in files.documentation_pages():
		if file.src_uri.startswith("biochem/") and file.page is not None and file.page.parent is None:
			historical_records.extend(_page_credits(file.page))
	if historical_records:
		blocks.extend(["### Historical source records", *historical_records])
	if blocks:
		blocks.insert(0, "## Sources by page")
	updated = markdown.replace(CREDITS_MARKER, "\n\n".join(blocks), 1)
	return updated
