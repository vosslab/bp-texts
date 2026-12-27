#!/usr/bin/env python3
"""Recover editable review drafts from the original biochemistry PDF export."""

import argparse
import dataclasses
import html
import os
import pathlib
import re
import tempfile
import urllib.parse

import pymupdf


PROJECT_DIR = pathlib.Path(__file__).resolve().parents[1]
EXTRACTED_DIR = PROJECT_DIR / "LOCAL_ONLY" / "extracted"
PDF_DIR = EXTRACTED_DIR / "Upper-Level_Introductory_Biochemistry"
REVIEW_DIR = EXTRACTED_DIR / "biochemistry-import-review"
BOOK_URL = (
	"https://bio.libretexts.org/Courses/Roosevelt_University/"
	"BCHM_355_455_Biochemistry_%28Roosevelt_University%29"
)
BOOK_TITLE = "Upper-Level Introductory Biochemistry"
CC_URL = "https://creativecommons.org/licenses/"
SOURCE_ID = re.compile(r"https://bio\.libretexts\.org/@go/page/(\d+)")
PAGE_CREDIT = re.compile(
	r"is shared under a (.+?) license and was authored, remixed, and/or curated by "
	r"(.+?)(?: via source content|(?<!\b[A-Z])\.(?= |$))"
)
CREDIT_LICENSE = re.compile(r"is licensed (CC [A-Z-]+ \d\.\d)\b")
MARKDOWN_LINK = re.compile(
	r'(?<!!)\[((?:\\[^\n]|[^\[\]\\\n])*)\]\(<?(https?://(?:[^\s()<>"]|\([^\s()]*\))+)>?\)',
)
SHORT_PAGE_PATH = re.compile(r"/@go/page/(\d+)")

# Preserve the export order, including the two editions of each licensing page.
MATTER = {
	"00000_a_Cover": ("front/cover.md", "Cover", "", "Neil Voss"),
	"00000_a_TitlePage": ("front/title.md", "Title page", "01", ""),
	"00000_B_InfoPage": ("front/info.md", "Information page", "02", ""),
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
	"""A source PDF and the metadata used for its local textbook page."""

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
	"""Return the page title exactly as numbered in the source export."""
	return page.title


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
		filename = f"{'.'.join(f'{part:02}' for part in order)}.md" if len(order) > 1 else "index.md"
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
	"""Render the overview's source section list as local page links."""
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
		f"# {BOOK_TITLE}", "",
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
	"""Render source-page attribution and rights as Markdown for a hidden credit comment."""
	title = markdown_text(page.title)
	page_number = f", earlier edition page {page.page_id}" if page.page_id else ""
	notes = [f"**Source** {title}{page_number}."]
	credit = page.credit.rstrip(".")
	if credit and credit.casefold() != "libretexts":
		notes.append(f"**Source credit** {markdown_text(credit)}.")
	evidence = f" ({page.license_evidence})" if page.license_evidence else ""
	if page.license.startswith("CC "):
		code, version = page.license.removeprefix("CC ").lower().split()
		link = f"[{page.license}]({CC_URL}{code}/{version}/)"
		notes.append(f"**Page license** {link}{evidence}.")
	else:
		notes.append(f"**Page license** The export does not declare a license for this page{evidence}.")
	if page.upstream_licenses:
		licenses = []
		for license_name in page.upstream_licenses:
			code, version = license_name.removeprefix("CC ").lower().split()
			licenses.append(f"[{license_name}]({CC_URL}{code}/{version}/)")
		notes.append(f"**Upstream licenses** {', '.join(licenses)}.")
	if page.unknown_upstream:
		notes.append("The source lists upstream material with no license indicated.")
	content = "<!-- credit\n" + "\n\n".join(notes) + "\n-->"
	return content


def localize_links(
	body: str, page: SourcePage, destinations: dict[str, pathlib.Path], titles: dict[pathlib.Path, str],
) -> str:
	"""Resolve archived course pages locally and keep short page IDs as evidence."""
	course_path = url_key(BOOK_URL)

	def replace_link(match: re.Match[str]) -> str:
		label = match[1]
		url = html.unescape(match[2])
		parts = urllib.parse.urlsplit(url)
		if parts.hostname != "bio.libretexts.org":
			return match[0]
		path = url_key(url)
		target = destinations.get(path)
		if target is not None and target != page.path:
			return page_link(titles[target], target, page.path)
		short_page = SHORT_PAGE_PATH.fullmatch(path)
		if short_page and target is None:
			credit = f"{label} (LibreTexts page {short_page[1]})"
			return credit
		if target == page.path or path == course_path or path.startswith(course_path + "/"):
			return label
		return match[0]
	content = MARKDOWN_LINK.sub(replace_link, body)
	return content


def render_page(
	pages: list[SourcePage], index: int, body: str,
	destinations: dict[str, pathlib.Path],
) -> str:
	"""Assemble textbook content followed by a hidden source and rights comment."""
	page = pages[index]
	blocks = [f"# {markdown_text(display_title(page))}"]
	body = localize_links(body.strip(), page, destinations, {entry.path: display_title(entry) for entry in pages})
	first, _, rest = body.partition("\n")
	first = re.sub(r"^#+\s+", "", first)
	first = re.sub(r"^\[([^\]]+)\]\(.+\)$", r"\1", first)
	first = re.sub(r"^<strong>(.+)</strong>$", r"\1", first)
	if html.unescape(first).strip().casefold() == page.title.casefold():
		body = rest.lstrip()
	# Chapter and section overview PDFs contain only a title, links, and attribution.
	# Render their source links as a structured list before the source note.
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
	blocks.append(source_note(page))
	content = "\n\n".join(blocks) + "\n"
	return content


def write_new_text(path: pathlib.Path, content: str) -> None:
	"""Use exclusive creation so existing edits always win."""
	with path.open("x", encoding="utf-8") as stream:
		stream.write(content)


def import_pages(pages: list[SourcePage], output_dir: pathlib.Path, *, quality: int = 95) -> None:
	"""Write new pages and their figures without replacing existing files."""
	import libretexts_pdf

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
			body = libretexts_pdf.convert(page.pdf, staged_assets, quality=quality)
			content = render_page(pages, index, body, destinations)
			if staged_assets.exists():
				staged_assets.rename(asset_dir)
			write_new_text(target, content)
		written += 1
		print(f"Imported {page.pdf.name} -> {page.path}")
	print(f"Imported {written} of {len(pages)} source PDFs. Existing Markdown was preserved.")


def parse_args() -> argparse.Namespace:
	"""Accept local review paths and the supported WebP quality settings."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("--pdf-dir", type=pathlib.Path, default=PDF_DIR, help="biochemistry export directory")
	parser.add_argument("--output", type=pathlib.Path, default=REVIEW_DIR, help="directory for review drafts")
	parser.add_argument("-q", "--quality", type=int, choices=(90, 95), default=95, help="WebP quality (default 95)")
	parser.add_argument("--index-only", action="store_true", help="create only the textbook contents")
	args = parser.parse_args()
	if args.output.resolve().is_relative_to((PROJECT_DIR / "books").resolve()):
		parser.error("Choose a review directory outside books/.")
	return args


def main() -> None:
	"""Recover source material for review without touching maintained lessons."""
	args = parse_args()
	pdf_dir = args.pdf_dir
	output_dir = args.output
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
		import_pages(pages, output_dir, quality=args.quality)


if __name__ == "__main__":
	main()
