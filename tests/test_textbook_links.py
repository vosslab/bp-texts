"""Regression coverage for the independent biochemistry textbook."""

# Standard Library
import os
import html
import pathlib
import re
import runpy
import zipfile
import urllib.parse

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


def test_book_sources_and_paths_are_independent() -> None:
	"""Keep the former host out of book sources and embedded homework out of lessons."""
	assert any(BIOCHEM_ROOT.rglob("*.md")), f"No Markdown lessons found under {BIOCHEM_ROOT}"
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
