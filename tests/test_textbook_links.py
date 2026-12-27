"""Regression coverage for the independent biochemistry textbook."""

# Standard Library
import os
import html
import pathlib
import re
import runpy
import zipfile
import urllib.parse

# PIP3 modules
import defusedxml.ElementTree as ET
import mkdocs.utils.meta

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOKS_ROOT = REPO_ROOT / "books"
BIOCHEM_ROOT = BOOKS_ROOT / "biochem"
TEXT_SUFFIXES = {".css", ".html", ".js", ".json", ".md", ".svg", ".txt", ".yaml", ".yml"}
NON_WEBP_RASTER_SUFFIXES = {
	".apng", ".avif", ".bmp", ".dib", ".gif", ".heic", ".heif", ".ico",
	".jfif", ".jif", ".jpe", ".jpeg", ".jpg", ".jp2", ".j2k", ".pcx",
	".png", ".ras", ".tga", ".tif", ".tiff", ".xpm",
}
HOST_NAME = re.compile(r"libretexts", re.IGNORECASE)
BPW_HTML = re.compile(r"(?<![\w.-])bpw/[^\s\"'<>()[\]?#]+\.html\b", re.IGNORECASE)


#============================================
def test_credits_keep_section_terms_separate_from_work_terms() -> None:
	"""Keep explicit terms, unversioned grants and missing notices distinct in the credits."""
	render = runpy.run_path(str(REPO_ROOT / "devel/textbook_credits.py"))["_work_credits"]
	works = {"book": {"title": "Example", "authors": "A. Writer", "url": None, "license": "CC BY-NC"}}
	citations = [
		{"work": "book", "section": "Original"},
		{"work": "book", "section": "Adaptation", "license": "CC BY-NC-SA 4.0"},
		{"work": "book", "section": "Separate contribution", "license": "license not stated"},
	]
	original, adaptation, unstated = render(citations, works, "lesson.md")
	assert all("A. Writer" in record for record in (original, adaptation, unstated))
	assert "CC BY-NC" in original and "creativecommons.org/licenses/" not in original
	assert "CC BY-NC-SA 4.0" in adaptation and "/by-nc-sa/4.0/" in adaptation
	assert "license not stated" in unstated and "CC BY" not in unstated


#============================================
def test_lesson_thumbnails_are_usable_from_the_gallery() -> None:
	"""A renamed thumbnail or lost SVG definition should fail with the affected lesson."""
	gallery = REPO_ROOT / "docs/gallery.md"
	previews = {
		(gallery.parent / path).resolve()
		for path in re.findall(r'<img\s+[^>]*?src="([^"]+\.svg)"', gallery.read_text(encoding="utf-8"))
	}
	for lesson in BIOCHEM_ROOT.rglob("*.md"):
		_, metadata = mkdocs.utils.meta.get_data(lesson.read_text(encoding="utf-8"))
		if "thumbnail" not in metadata:
			continue
		image = (lesson.parent / metadata["thumbnail"]).resolve()
		assert image in previews, f"{lesson}: add {image.name} to {gallery}"
		svg = image.read_text(encoding="utf-8")
		root = ET.fromstring(svg)
		title = root.findtext("{http://www.w3.org/2000/svg}title") or root.get("aria-label")
		assert title and title.strip(), f"{image}: missing standalone image name"
		ids = {node.get("id") for node in root.iter()}
		references = set(re.findall(r'url\(#([^)]+)\)|href="#([^"]+)"', svg))
		missing = {paint or target for paint, target in references} - ids
		assert not missing, f"{image}: unresolved SVG references {missing}"


#============================================
def test_terminal_lessons_open_with_objectives_and_close_with_takeaways() -> None:
	"""Give students a task before each written lesson and its main findings at the end."""
	lesson_path = runpy.run_path(str(REPO_ROOT / "devel/textbook_structure.py"))["LESSON"]
	lessons = {
		path for path in BIOCHEM_ROOT.glob("ch*/*.md")
		if lesson_path.fullmatch(path.relative_to(BIOCHEM_ROOT).as_posix())
	}
	# MkDocs requires every subsection to be nested under its numbered section.
	parents = {
		path.with_name(path.stem.rsplit(".", 1)[0] + ".md")
		for path in lessons if path.stem.count(".") == 2
	}
	card_pattern = re.compile(
		r'^<section\b[^>]*\smarkdown="1"[^>]*>[ \t]*\n'
		r"(?:[ \t]*\n)*## (Learning Objectives|Key Takeaways)[ \t]*\n(?:[ \t]*\n)*"
		r"(.*?)^</section>[ \t]*$",
		re.MULTILINE | re.DOTALL,
	)
	bullet = re.compile(r" {0,3}[-+*][ \t]+\S")
	violations = []
	assert lessons, "No numbered biochemistry lessons found"
	for path in sorted(lessons - parents):
		markdown, _ = mkdocs.utils.meta.get_data(path.read_text(encoding="utf-8"))
		content = re.sub(r"<!--.*?-->", "", markdown, flags=re.DOTALL).strip()
		title, _, body = content.partition("\n")
		body = body.strip()
		if not body and (not title or title.startswith("# ")):
			continue
		cards = list(card_pattern.finditer(body))
		if (
			not title.startswith("# ")
			or [card[1] for card in cards] != ["Learning Objectives", "Key Takeaways"]
			or cards[0].start() != 0
			or cards[-1].end() != len(body)
			or not all(bullet.match(card[2]) for card in cards)
		):
			violations.append(path.relative_to(REPO_ROOT).as_posix())
	assert not violations, (
		"Add a bulleted Learning Objectives section after the title and a bulleted Key Takeaways "
		"section at the end. See docs/FILE_FORMATS.md.\n" + "\n".join(violations)
	)


def test_book_sources_and_paths_are_independent() -> None:
	"""Keep the former host out of book sources and embedded homework out of lessons."""
	violations = []
	for book_path in sorted(BOOKS_ROOT.rglob("*")):
		relative_path = book_path.relative_to(REPO_ROOT).as_posix()
		if HOST_NAME.search(book_path.name):
			violations.append(f"{relative_path}: Rename this file or directory and update local links.")
		suffix = book_path.suffix.lower()
		if suffix not in TEXT_SUFFIXES or not book_path.is_file():
			continue
		check_bpw = suffix == ".md" and book_path.is_relative_to(BIOCHEM_ROOT)
		text = book_path.read_text(encoding="utf-8")
		for line_number, line in enumerate(text.splitlines(), 1):
			location = f"{relative_path}:{line_number}"
			if HOST_NAME.search(line):
				violations.append(f"{location}: Cite the original author or link to a local page.")
			if check_bpw and BPW_HTML.search(line):
				violations.append(f"{location}: Remove this embedded homework link.")

	assert not violations, "Textbook independence violations:\n" + "\n".join(violations)


def test_repository_excludes_restricted_material() -> None:
	"""Check license notices in source files, media metadata and packaged resources."""
	restricted = runpy.run_path(str(REPO_ROOT / "devel/textbook_credits.py"))["RESTRICTED_TERMS"]
	skip = {
		".git", ".venv", ".pytest_cache", "__pycache__", "node_modules", "dist",
		"LOCAL_ONLY", "test-results",
	}
	violations = []

	def check_notice(name: str, data: bytes) -> None:
		if b"\0" in data:
			# Compressed media can contain plain-text XMP rights metadata.
			data = b"\n".join(re.findall(rb"[ -~]{5,}", data))
		source = html.unescape(urllib.parse.unquote(data.decode("utf-8", errors="replace")))
		for match in restricted.finditer(source):
			# A bare term in policy prose can describe an exclusion.
			if name.startswith("docs/") and name.endswith(".md") and match["term"]:
				start = source.rfind("\n", 0, match.start()) + 1
				prefix = source[start:match.start()]
				if not re.search(r"license|attribution|creative commons|copyright|\bCC\b", prefix, re.I):
					continue
			line = source.count("\n", 0, match.start()) + 1
			violations.append(f"{name}:{line} ({match[0]})")

	for directory, folders, filenames in os.walk(REPO_ROOT):
		folders[:] = [folder for folder in folders if folder not in skip]
		if pathlib.Path(directory) == REPO_ROOT / "tests":
			folders[:] = [folder for folder in folders if folder != "_temp"]
		for filename in filenames:
			path = pathlib.Path(directory) / filename
			name = path.relative_to(REPO_ROOT).as_posix()
			if path.is_symlink() or not path.is_file():
				continue
			if path.suffix.lower() == ".zip":
				with zipfile.ZipFile(path) as archive:
					for member in archive.namelist():
						check_notice(f"{name}/{member}", archive.read(member))
			else:
				check_notice(name, path.read_bytes())
	assert not violations, (
		"Replace restricted material, including its assets and dependent passages:\n"
		+ "\n".join(violations)
	)


def test_book_raster_assets_use_webp() -> None:
	"""Keep local raster images in WebP format and catch files that were only renamed."""
	violations = []
	for path in BOOKS_ROOT.rglob("*"):
		if not path.is_file():
			continue
		suffix = path.suffix.lower()
		if suffix in NON_WEBP_RASTER_SUFFIXES:
			violations.append(path.relative_to(REPO_ROOT).as_posix())
		elif suffix == ".webp":
			with path.open("rb") as image:
				header = image.read(12)
			if header[:4] != b"RIFF" or header[8:] != b"WEBP":
				violations.append(f"{path.relative_to(REPO_ROOT)}: invalid WebP header")

	assert not violations, (
		"Book raster assets must use WebP:\n"
		+ "\n".join(sorted(violations))
		+ "\nEncode images as WebP at quality 95 or 90 and update local links. "
		"Save iCn3D coordinates and views separately. See docs/FILE_FORMATS.md."
	)
