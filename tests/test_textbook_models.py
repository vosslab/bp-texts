"""Check that broken model links fail the build with an actionable location."""

# Standard Library
import pathlib
import runpy

# PIP3 modules
import pytest
from mkdocs import exceptions, plugins
from mkdocs.config import defaults
from mkdocs.structure import files

HOOK = pathlib.Path(__file__).resolve().parents[1] / "devel" / "textbook_models.py"
LINK = '[Sugar](03.04_assets/sugar.pdb){: .bp-model data-view="sucrose" }'


#============================================
@pytest.mark.parametrize(("source", "error"), [
	(LINK.replace("sucrose", "unspecified"), "unknown molecular view"),
	(LINK.replace("sugar.pdb", "absent.pdb"), "missing model asset"),
	(LINK.replace(' }', ' data-poster="absent.webp" }'), "missing model asset"),
	(LINK.replace("03.04_assets", "03.05_assets"), "put model files in"),
	(LINK.replace("data-view", "data-views"), "malformed"),
	(LINK + "\n\n" + LINK, "duplicate molecular viewer"),
])
def test_invalid_model_link(tmp_path: pathlib.Path, source: str, error: str) -> None:
	"""Authors need the source lesson and reason before publishing a broken activity."""
	config = defaults.MkDocsConfig()
	config.docs_dir = str(tmp_path / "books")
	config.site_dir = str(tmp_path / "dist")
	config.site_name = "Example"
	config.plugins = plugins.PluginCollection()
	config.plugins.on_config(config)
	lesson = "sample/ch03/03.04.md"
	assets = "sample/ch03/03.04_assets/sugar"
	page_files = files.Files([
		files.File.generated(config, src_uri=lesson, content=source),
		files.File.generated(config, src_uri=assets + ".pdb", content=""),
		files.File.generated(config, src_uri=assets + ".webp", content=b""),
	])
	with pytest.raises(exceptions.PluginError) as exc:
		runpy.run_path(str(HOOK))["on_files"](page_files, config=config)
	assert lesson in str(exc.value)
	assert error in str(exc.value)
