#!/usr/bin/env python3
"""Import the local BCHM 355/455 LibreTexts export into editable Markdown."""

import argparse
import dataclasses
import html
import os
import pathlib
import re
import subprocess
import tempfile
import urllib.parse

import pymupdf


PDF_DIR = pathlib.Path("LOCAL_ONLY/Upper-Level_Introductory_Biochemistry")
REVIEW_DIR = pathlib.Path("LOCAL_ONLY/biochemistry-import-review")
BOOK_URL = (
	"https://bio.libretexts.org/Courses/Roosevelt_University/"
	"BCHM_355_455_Biochemistry_%28Roosevelt_University%29"
)
BOOK_TITLE = "BCHM 355/455 Biochemistry"
CC_URL = "https://creativecommons.org/licenses/"
SOURCE_ID = re.compile(r"https://bio\.libretexts\.org/@go/page/(\d+)")
PAGE_CREDIT = re.compile(
	r"is shared under a (.+?) license and was authored, remixed, and/or curated by "
	r"(.+?)(?: via source content|(?<!\b[A-Z])\.(?= |$))"
)
CREDIT_LICENSE = re.compile(r"is licensed (CC [A-Z-]+ \d\.\d)\b")
MARKDOWN_LINK = re.compile(
	r'\[((?:\\[^\n]|[^\[\]\\\n])*)\]\(<?(https?://(?:[^\s()<>"]|\([^\s()]*\))+)>?\)',
)

# Preserve the export order, including the two editions of each licensing page.
MATTER = {
	"00000_a_Cover": ("front/cover.md", "Cover", "", "Neil Voss"),
	"00000_a_TitlePage": ("front/title.md", "Title page", "01", ""),
	"00000_B_InfoPage": ("front/info.md", "Information page", "02", "LibreTexts"),
	"00000_C_Table_of_Contents": ("front/contents.md", "Table of contents", "03", ""),
	"00000_D_Licensing": ("front/licensing_1.md", "Licensing", "04", ""),
	"00000_E_Preface_from_the_Authors": (
		"front/preface.md", "Preface from the authors", "05", "",
	),
	"00000_F_Licensing": ("front/licensing_2.md", "Licensing (second page)", "06", ""),
	"00000_G_Biochemistry_Foundation_Concepts_and_Learning_Goals_and_Objectives": (
		"front/learning_goals.md", "Biochemistry foundation concepts and learning goals and objectives",
		"07", "",
	),
	"00000_H_Embedded_Interactive_Mathematical_Graphs_and_Models_Vcell_and_Minisidewider": (
		"front/interactive_models.md", "Embedded interactive mathematical graphs and models",
		"08", "",
	),
	"99999_a_Index": ("back/subject_index.md", "Subject index", "10", ""),
	"99999_B_Glossary": ("back/glossary.md", "Glossary", "20", ""),
	"99999_C_Detailed_Licensing": ("back/licensing_1.md", "Detailed licensing", "21", ""),
	"99999_D_Detailed_Licensing": (
		"back/licensing_2.md", "Detailed licensing (second page)", "22", "",
	),
}


@dataclasses.dataclass(frozen=True)
class SourcePage:
	"""A source PDF and the metadata used for its local reading page."""

	pdf: pathlib.Path
	path: pathlib.Path
	order: tuple[int, ...]
	title: str
	url: str
	page_id: str
	license: str
	license_evidence: str
	credit: str
	upstream_licenses: tuple[str, ...]
	unknown_upstream: bool


def get_repo_root() -> pathlib.Path:
	"""Resolve the owning checkout from the command's working directory."""
	result = subprocess.run(
		["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True, text=True,
	)
	root = pathlib.Path(result.stdout.strip())
	return root


def url_key(url: str) -> str:
	"""Normalize encoded and unencoded forms of the same source path."""
	parts = urllib.parse.urlsplit(url)
	key = urllib.parse.unquote(parts.path).rstrip("/")
	return key


def source_code(url_path: str) -> str:
	"""Read the last structural page number from a LibreTexts path."""
	end = url_path.rsplit("/", 1)[-1]
	code = end.partition(":")[0]
	if re.fullmatch(r"\d+(?:\.\d+)*", code):
		return code
	return ""


def number_key(number: str) -> tuple[int, ...]:
	"""Sort section numbers naturally without treating them as decimals."""
	key = tuple(int(part) for part in number.split("."))
	return key


def is_chapter_page(page: SourcePage) -> bool:
	"""Return whether a page is stored in a generated chapter directory."""
	name = page.path.parent.name
	return len(name) == 4 and name.startswith("ch") and name[2:].isdigit()


def display_title(page: SourcePage) -> str:
	"""Render the source title with book numbering and the requested display names."""
	if not is_chapter_page(page):
		return page.title
	chapter = page.order[0]
	unit = 1 if chapter <= 5 else 2 if chapter <= 8 else 3 if chapter <= 12 else 4
	source_number = ".".join(str(part) for part in page.order)
	number = ".".join(str(part) for part in (unit, *page.order))
	title = re.sub(rf"^{re.escape(source_number)}:\s*", "", page.title)
	if page.order == (4,):
		title = "Proteins: Structure and Folding"
	elif page.order == (13,):
		title = "Cell Signaling and the Senses"
	elif page.order == (4, 7, 14):
		title = "Predicting Protein Structure from Sequence and Sequence from Structure and Function"
	return f"{number} {title}"


def get_catalog(catalog_pdf: pathlib.Path) -> dict[tuple[str, str], tuple[str, str]]:
	"""Read the original export's page URL and license list from its annotations."""
	entries = {}
	with pymupdf.open(catalog_pdf) as document:
		for page in document:
			links = [link for link in page.get_links() if "uri" in link]
			for link in links:
				uri = link["uri"]
				path = url_key(uri)
				if not path.startswith(url_key(BOOK_URL) + "/"):
					continue
				code = source_code(path)
				if not code:
					continue
				box = link["from"]
				group = path.removeprefix(url_key(BOOK_URL) + "/").split("/", 1)[0]
				license_url = ""
				for license_link in links:
					if not license_link["uri"].startswith(CC_URL):
						continue
					license_box = license_link["from"]
					if box.y0 <= license_box.y0 < box.y1 and box.x0 <= license_box.x0 < box.x1 + 75:
						license_url = license_link["uri"]
						break
				entries[(group, code)] = (uri, license_url)
	return entries


def license_label(url: str) -> str:
	"""Convert a Creative Commons license URL to its short name."""
	code, version = url.rstrip("/").removeprefix(CC_URL).split("/")
	label = f"CC {code.upper()} {version}"
	return label


def source_metadata(
	pdf: pathlib.Path, catalog: dict[tuple[str, str], tuple[str, str]],
) -> SourcePage:
	"""Combine the PDF title and attribution with the export catalog."""
	prefix = pdf.stem.split("_", 1)[0]
	if pdf.stem in MATTER:
		path, title, code, credit = MATTER[pdf.stem]
		group = "00:_Front_Matter" if path.startswith("front/") else "zz:_Back_Matter"
		order = (int(prefix), list(MATTER).index(pdf.stem))
		candidate_urls = [entry for (folder, number), entry in catalog.items() if folder == group and number == code]
	else:
		order = number_key(prefix)
		filename = f"{prefix}.md" if len(order) > 1 else "index.md"
		path = f"ch{order[0]:02}/{filename}"
		title = ""
		credit = ""
		candidate_urls = [
			entry for (folder, number), entry in catalog.items()
			if folder.startswith(f"{order[0]:02}:") and number_key(number) == order
		]
	url, catalog_license = candidate_urls[0] if candidate_urls else ("", "")
	with pymupdf.open(pdf) as document:
		first = document[0]
		text = " ".join(" ".join(page.get_text().split()) for page in document)
		page_id = SOURCE_ID.search(first.get_text())
		page_id_value = page_id[1] if page_id else ""
		page_credit = PAGE_CREDIT.search(text)
		license_text, license_evidence = page_license(first, page_credit, catalog_license)
		if page_credit:
			credit = page_credit[2]
		if not title:
			title = numbered_title(first, prefix, url)
		upstream_licenses = tuple(dict.fromkeys(CREDIT_LICENSE.findall(text)))
		unknown_upstream = "has no license indicated" in text
	page = SourcePage(
		pdf, pathlib.Path(path), order, title, url, page_id_value, license_text, license_evidence, credit,
		upstream_licenses, unknown_upstream,
	)
	return page


def page_license(
	first: pymupdf.Page, page_credit: re.Match[str] | None, catalog_license: str,
) -> tuple[str, str]:
	"""Use the local page statement, then the footer or detailed license report."""
	if page_credit:
		license_text = "Undeclared" if page_credit[1] == "not declared" else page_credit[1]
		return license_text, "page attribution"
	for link in first.get_links():
		if link["from"].y0 > 740 and link.get("uri", "").startswith(CC_URL):
			return license_label(link["uri"]), "PDF footer"
	if catalog_license:
		return license_label(catalog_license), "detailed licensing report"
	return "Undeclared", ""


def numbered_title(first: pymupdf.Page, prefix: str, url: str) -> str:
	"""Read the exact heading, including wrapped text inside its link."""
	for link in first.get_links():
		if url and url_key(link.get("uri", "")) == url_key(url) and 45 < link["from"].y0 < 70:
			title = " ".join(first.get_textbox(link["from"]).split())
			if title.startswith(f"{prefix}:"):
				return title
	pattern = rf"^{re.escape(prefix)}:\s*(.+)$"
	match = re.search(pattern, first.get_text(), re.M)
	if not match:
		raise ValueError(f"Could not find title for {prefix}: {url}")
	title = f"{prefix}: {match[1].strip()}"
	return title


def markdown_text(value: str) -> str:
	"""Protect Markdown delimiters and encode non-Latin-1 source characters."""
	value = value.replace("&", "&amp;").replace("[", "&#91;").replace("]", "&#93;")
	encoded = value.encode("latin-1", "xmlcharrefreplace").decode("latin-1")
	return encoded


def local_link_label(label: str) -> str:
	"""Render descriptive slashes as text and preserve inline closing tags."""
	return re.sub(r'(?<!<)/', '&#47;', label)


def page_link(title: str, path: pathlib.Path, origin: pathlib.Path) -> str:
	"""Build a relative link between two local Markdown pages."""
	target = os.path.relpath(path, origin.parent)
	label = local_link_label(markdown_text(title))
	link = f"[{label}]({target})"
	return link


def section_links(pages: list[SourcePage], overview: SourcePage) -> str:
	"""Render the overview's source section list as links to the local readings."""
	depth = len(overview.order)
	lines = ["## Sections" if depth == 1 else "## Subsections", ""]
	for section in pages:
		if section.order[:depth] != overview.order or len(section.order) == depth:
			continue
		indent = "    " * (len(section.order) - depth - 1)
		link = page_link(display_title(section), section.path, overview.path)
		lines.append(f"{indent}- {link}")
	content = "\n".join(lines)
	return content


def source_contents(page: SourcePage, pages: list[SourcePage]) -> str:
	"""Preserve the original PDF table of contents and its link boundaries."""
	by_url = {url_key(entry.url): entry for entry in pages if entry.url}
	lines = ["## Front matter", ""]
	with pymupdf.open(page.pdf) as document:
		for pdf_page in document:
			for annotation in pdf_page.get_links():
				url = annotation.get("uri", "")
				target = by_url.get(url_key(url))
				if target is None:
					continue
				label = " ".join(pdf_page.get_textbox(annotation["from"]).split())
				if is_chapter_page(target):
					label = display_title(target)
				link = page_link(label, target.path, page.path)
				if target.path.name == "subject_index.md":
					lines.extend(("", "## Back matter", ""))
				if len(target.order) == 1:
					lines.extend(("", f"## {link}", ""))
				else:
					indent = "    " if len(target.order) > 2 else ""
					lines.append(f"{indent}- {link}")
	content = "\n".join(lines)
	return content


def index_text(pages: list[SourcePage]) -> str:
	"""Build a textbook table of contents from the source export order."""
	index = pathlib.Path("index.md")
	lines = [
		f"# {BOOK_TITLE}", "", "[Course reading map](reading_map.md)", "",
		"This editable edition follows the LibreTexts PDF export. Each reading gives its source credit",
		"and license. Some figures and passages have separate terms.", "",
		"## Front matter", "",
	]
	units = {1: "Proteins", 2: "Enzymes", 3: "Macromolecules", 4: "Other"}
	for page in pages:
		link = page_link(display_title(page), page.path, index)
		if page.path.parent.name == "front":
			lines.append(f"- {link}")
		elif page.path.parent.name == "back":
			if page.order[-1] == list(MATTER).index("99999_a_Index"):
				lines.extend(("", "## Back matter", ""))
			lines.append(f"- {link}")
		elif len(page.order) == 1:
			chapter = page.order[0]
			unit = 1 if chapter <= 5 else 2 if chapter <= 8 else 3 if chapter <= 12 else 4
			if chapter in (1, 6, 9, 13):
				lines.extend(("", f"## Unit {unit}. {units[unit]}", ""))
			lines.extend((f"### {link}", ""))
		else:
			indent = "    " if len(page.order) == 3 else ""
			lines.append(f"{indent}- {link}")
	content = "\n".join(lines) + "\n"
	return content


def source_note(page: SourcePage) -> str:
	"""Show distinct source-page, upstream, and adaptation credits."""
	if page.page_id:
		original = f"[LibreTexts page {page.page_id}](https://bio.libretexts.org/@go/page/{page.page_id})"
	elif page.url:
		source_url = page.url.replace("(", "%28").replace(")", "%29")
		original = f"[LibreTexts source page]({source_url})"
	else:
		original = f"[LibreTexts course text]({BOOK_URL})"
	notes = [f"**Source PDF** `{page.pdf.name}` &middot; {original}"]
	if page.credit:
		notes.append(f"**Source credit** {markdown_text(page.credit.rstrip('.'))}.")
	else:
		notes.append("**Source credit** The export does not identify a page author.")
	if page.license.startswith("CC "):
		code, version = page.license.removeprefix("CC ").lower().split()
		link = f"[{page.license}]({CC_URL}{code}/{version}/)"
		notes.append(f"**Page license** {link} ({page.license_evidence}).")
	else:
		notes.append("**Page license** The export does not declare a license for this page.")
	if page.upstream_licenses:
		licenses = ", ".join(page.upstream_licenses)
		notes.append(f"**Upstream licenses in the PDF** {licenses}.")
	if page.unknown_upstream:
		notes.append("The source also lists upstream material with no license indicated.")
	notes.append(
		"**Adaptation** Converted from PDF to Markdown. Individual items retain their source terms."
	)
	content = "\n\n".join(notes)
	return content


def localize_links(
	body: str, page: SourcePage, destinations: dict[str, pathlib.Path], titles: dict[pathlib.Path, str],
) -> str:
	"""Point links among the imported chapters to their local copies."""
	def replace_link(match: re.Match[str]) -> str:
		url = html.unescape(match[2])
		parts = urllib.parse.urlsplit(url)
		if parts.hostname != "bio.libretexts.org" or parts.fragment or parts.query:
			return match[0]
		target = destinations.get(url_key(url))
		if target is None or target == page.path:
			return match[0]
		label = local_link_label(markdown_text(titles[target]))
		return f"[{label}]({os.path.relpath(target, page.path.parent)})"
	content = MARKDOWN_LINK.sub(replace_link, body)
	return content


def course_links(page: SourcePage) -> str:
	"""Add course guidance where the reading and practice topics align."""
	if len(page.order) == 1:
		chapter = page.order[0]
		topics = [chapter] if chapter < 8 else [8, 9] if chapter == 8 else [chapter + 1]
		links = [
			f"[Topic {topic:02}](https://biologyproblems.org/biochemistry/topic{topic:02}/)"
			for topic in topics
		]
		return "## Practice problems\n\n" + " &middot; ".join(links)
	if page.order == (2, 4):
		return (
			"## Course practice\n\nPractice acid-base calculations after reading this section.\n\n"
			'--8<-- "biochem/practice.html"'
		)
	return ""


def render_page(
	pages: list[SourcePage], index: int, body: str,
	destinations: dict[str, pathlib.Path],
) -> str:
	"""Assemble editor-ready body content, attribution and navigation."""
	page = pages[index]
	links = ["[Textbook contents](../index.md)"]
	if len(page.order) > 1 and is_chapter_page(page):
		links.append("[Chapter overview](index.md)")
	if len(page.order) == 3:
		parent_order = page.order[:2]
		parent = ".".join(str(part) for part in parent_order)
		parent_page = next(entry for entry in pages if entry.order == parent_order)
		links.append(f"[{display_title(parent_page)}]({parent}.md)")
	if index:
		previous = pages[index - 1]
		links.append(page_link(f"Previous: {display_title(previous)}", previous.path, page.path))
	if index + 1 < len(pages):
		following = pages[index + 1]
		links.append(page_link(f"Next: {display_title(following)}", following.path, page.path))
	blocks = [f"# {markdown_text(display_title(page))}", " &middot; ".join(links), source_note(page)]
	if page.order in ((2, 3), (2, 4), (2, 5)):
		blocks.append("See also the course lesson on [pH and buffers](../ph.md).")
	body = localize_links(body.strip(), page, destinations, {entry.path: display_title(entry) for entry in pages})
	first, _, rest = body.partition("\n")
	first = re.sub(r"^#+\s+", "", first)
	first = re.sub(r"^\[([^\]]+)\]\(.+\)$", r"\1", first)
	first = re.sub(r"^<strong>(.+)</strong>$", r"\1", first)
	if html.unescape(first).strip().casefold() == page.title.casefold():
		body = rest.lstrip()
	# The chapter and section overview PDFs contain a title, links, and attribution.
	# The credit is already above, so render their source links as a structured list.
	if is_chapter_page(page) and (len(page.order) == 1 or page.order in ((4, 7), (7, 2))):
		body = section_links(pages, page)
	if page.path == pathlib.Path("front/contents.md"):
		body = source_contents(page, pages)
	if page.path.parent.name == "front" and page.path.name.startswith("licensing_"):
		body = (
			"A detailed breakdown of this resource's licensing can be found in "
			"[Back Matter&#47;Detailed Licensing](../back/licensing_1.md) and the "
			"[second Detailed Licensing report](../back/licensing_2.md)."
		)
	if body:
		blocks.append(body)
	practice = course_links(page)
	if practice:
		blocks.append(practice)
	content = "\n\n".join(blocks) + "\n"
	return content


def write_new_text(path: pathlib.Path, content: str) -> None:
	"""Use exclusive creation so existing edits always win."""
	with path.open("x", encoding="utf-8") as stream:
		stream.write(content)


def import_pages(pages: list[SourcePage], output_dir: pathlib.Path) -> None:
	"""Write new pages and their figures without replacing existing files."""
	import pdf_content

	destinations = {url_key(page.url): page.path for page in pages if page.url}
	destinations.update({f"/@go/page/{page.page_id}": page.path for page in pages if page.page_id})
	written = 0
	for index, page in enumerate(pages):
		target = output_dir / page.path
		if target.exists():
			continue
		target.parent.mkdir(parents=True, exist_ok=True)
		asset_dir = target.with_name(f"{target.stem}_assets")
		if asset_dir.exists():
			raise FileExistsError(f"Review existing assets before importing {target}: {asset_dir}")
		with tempfile.TemporaryDirectory(dir=target.parent) as staging:
			staged_assets = pathlib.Path(staging) / asset_dir.name
			body = pdf_content.convert(page.pdf, staged_assets)
			content = render_page(pages, index, body, destinations)
			if staged_assets.exists():
				staged_assets.rename(asset_dir)
			write_new_text(target, content)
		written += 1
		print(f"Imported {page.pdf.name} -> {page.path}")
	print(f"Imported {written} of {len(pages)} source PDFs. Existing Markdown was preserved.")


def main() -> None:
	"""Import the book with the local source export as the only content input."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--output", type=pathlib.Path, help="write a review copy to this directory")
	parser.add_argument("--index-only", action="store_true", help="create only the textbook contents")
	args = parser.parse_args()
	root = get_repo_root()
	pdf_dir = root / PDF_DIR
	output_dir = args.output if args.output else root / REVIEW_DIR
	pdf_files = list(pdf_dir.glob("*.pdf"))
	if not pdf_files:
		raise FileNotFoundError(f"No source PDFs in {pdf_dir}")
	catalog = get_catalog(pdf_dir / "99999_C_Detailed_Licensing.pdf")
	pages = sorted((source_metadata(pdf, catalog) for pdf in pdf_files), key=lambda page: page.order)
	output_dir.mkdir(parents=True, exist_ok=True)
	index = output_dir / "index.md"
	if not index.exists():
		write_new_text(index, index_text(pages))
	if not args.index_only:
		import_pages(pages, output_dir)


if __name__ == "__main__":
	main()
