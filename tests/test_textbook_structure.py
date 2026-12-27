"""Keep textbook numbering and breadcrumbs independent of navigation titles."""

# Standard Library
import pathlib
import runpy

# PIP3 modules
import jinja2
import pytest
from mkdocs import exceptions
from mkdocs.config import defaults
from mkdocs.structure import files
from mkdocs.structure import nav


HOOK_PATH = pathlib.Path(__file__).resolve().parents[1] / "devel" / "textbook_structure.py"


#============================================
def test_textbook_structure_follows_paths_and_nav(tmp_path: pathlib.Path) -> None:
	"""Use the unit for navigation and start lesson numbers at the chapter."""
	book = "sample/index.md"
	unit = "sample/unit02/index.md"
	chapter = "sample/ch07/index.md"
	section = "sample/ch07/07.04.md"
	second_section = "sample/ch07/07.02.md"
	subsection = "sample/ch07/07.04.03.md"
	config = defaults.MkDocsConfig()
	config.nav = [
		{"Sample Book": [
			book,
			{"Unit label": [
				unit,
				{"Chapter label": [chapter, {"Section label": [section, subsection]}, second_section]},
			]},
		]},
	]
	images = ("sample/topic.svg", "sample/unit02/topic.svg", "sample/ch07/topic.svg")
	page_files = files.Files([
		files.File(source, str(tmp_path), str(tmp_path), use_directory_urls=True)
		for source in (book, unit, chapter, section, second_section, subsection, *images)
	])
	navigation = nav.get_navigation(page_files, config)
	for page in navigation.pages:
		page.title = "A nav title without numbers"
		page.meta = {"description": "A summary.", "short_title": "Topic", "thumbnail": "topic.svg"}
	env = jinja2.Environment(autoescape=True)
	hook = runpy.run_path(str(HOOK_PATH))["on_env"]
	hook(env, config=config, files=page_files)
	structure = env.globals["textbook_pages"]
	chapter_record = structure[chapter]
	subsection_record = structure[subsection]
	assert (chapter_record.book, chapter_record.level, chapter_record.number) == ("sample", "chapter", "7")
	assert [child.number for child in chapter_record.children] == ["7.4", "7.2"]
	assert (subsection_record.level, subsection_record.unit, subsection_record.number) == ("subsection", 2, "7.4.3")
	assert [link.label for link in subsection_record.trail] == ["Unit 2: Topic", "Ch 7: Topic", "7.4: Topic"]
	assert subsection_record.link.label == "7.4.3: Topic"


#============================================
def test_textbook_structure_rejects_mismatched_chapter_path(tmp_path: pathlib.Path) -> None:
	"""Name the source file if its section number starts with the wrong chapter."""
	config = defaults.MkDocsConfig()
	wrong_section = "sample/ch07/08.01.md"
	page_files = files.Files([files.File(wrong_section, str(tmp_path), str(tmp_path), use_directory_urls=True)])
	env = jinja2.Environment(autoescape=True)
	hook = runpy.run_path(str(HOOK_PATH))["on_env"]
	with pytest.raises(exceptions.BuildError, match="Invalid textbook page path: sample/ch07/08.01.md"):
		hook(env, config=config, files=page_files)
