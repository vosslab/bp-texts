"""Check math at the boundary between Markdown and the generated lesson HTML."""

# Standard Library
import pathlib

# PIP3 modules
import mkdocs.config
import mkdocs.exceptions
import mkdocs.structure.files
import mkdocs.structure.pages
import pytest


#============================================
def render_lesson(source: str) -> str:
	"""Run the book's configured Markdown extensions and page hooks on one lesson."""
	root = pathlib.Path(__file__).resolve().parents[1]
	config = mkdocs.config.load_config(config_file=str(root / "mkdocs.yml"))
	file = mkdocs.structure.files.File("sample.md", config.docs_dir, config.site_dir, True)
	files = mkdocs.structure.files.Files([file])
	page = mkdocs.structure.pages.Page("Sample", file, config)
	page.markdown = source
	page.render(config, files)
	return config.plugins.on_page_content(page.content, page=page, config=config, files=files)


#============================================
def test_equations_preserve_concentrations_and_currency() -> None:
	"""Require static inline and display MathML without stealing literal textbook notation."""
	content = render_lesson(r"""Compare \[HA\] and \(K_a\). The prices are $5 and $10.

$$
K_a = \frac{[\ce{H3O+}][\ce{A-}]}{[\ce{HA}]}
$$""")
	assert "Compare [HA] and <math" in content
	assert "$5 and $10" in content
	assert '<math' in content and 'display="block"' in content
	assert "<mfrac>" in content and "<msup>" in content


#============================================
@pytest.mark.parametrize("source", [r"Use \(\frac{1}\).", "$$\nx = 1"])
def test_broken_equation_identifies_lesson(source: str) -> None:
	"""Give the editor a source path instead of publishing broken notation."""
	with pytest.raises(mkdocs.exceptions.BuildError, match="sample.md"):
		render_lesson(source)
