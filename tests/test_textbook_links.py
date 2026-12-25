"""Regression coverage for the independent Markdown biochemistry textbook."""

# Standard Library
import re
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
BIOCHEM_ROOT = REPO_ROOT / "books" / "biochem"
SOURCE_PAGE = re.compile(
	r"//bio\.libretexts\.org/(?:@go/page/|Courses/Roosevelt_University/BCHM_355_455_Biochemistry)",
	re.IGNORECASE,
)
BPW_HTML = re.compile(r"(?<![\w.-])bpw/[^\s\"'<>()[\]?#]+\.html\b", re.IGNORECASE)


def test_biochemistry_uses_local_lessons_and_practice() -> None:
	"""Keep upstream course URLs and BPW HTML out of the local book."""
	markdown_paths = sorted(BIOCHEM_ROOT.rglob("*.md"))
	assert markdown_paths, f"No Markdown lessons found under {BIOCHEM_ROOT}"
	violations = []
	for markdown_path in markdown_paths:
		relative_path = markdown_path.relative_to(REPO_ROOT).as_posix()
		for line_number, line in enumerate(markdown_path.read_text(encoding="utf-8").splitlines(), 1):
			location = f"{relative_path}:{line_number}"
			if SOURCE_PAGE.search(line):
				violations.append(f"{location}: Use a local lesson link or a plain-text source credit.")
			if BPW_HTML.search(line):
				violations.append(f"{location}: Remove this embedded homework link.")

	assert not violations, "Textbook link violations:\n" + "\n".join(violations)
