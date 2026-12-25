# This file checks the paths used by pymdownx.snippets in the textbook.

# Standard Library
import pathlib
import re

# local repo modules
import file_utils

REPO_ROOT = pathlib.Path(file_utils.get_repo_root())
BOOKS_ROOT = REPO_ROOT / "books"
SNIPPET_RE = re.compile(r"^[ \t]*--8<--[ \t]+(['\"])(.*?)\1[ \t]*$", re.MULTILINE)


def test_embedded_html_paths_exist() -> None:
	"""Keep every quoted textbook HTML snippet path backed by a real file."""
	missing = []
	for markdown_path in BOOKS_ROOT.rglob("*.md"):
		text = markdown_path.read_text(encoding="utf-8")
		for match in SNIPPET_RE.finditer(text):
			target = match.group(2)
			if not target.endswith(".html"):
				continue
			if not (BOOKS_ROOT / target).is_file():
				line = text.count("\n", 0, match.start()) + 1
				relative_path = markdown_path.relative_to(REPO_ROOT).as_posix()
				missing.append(f"{relative_path}:{line}: {target}")

	assert not missing, "Missing embedded HTML files:\n" + "\n".join(missing)
