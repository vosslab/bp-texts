"""Typeset explicit Markdown math as static, accessible MathML during the MkDocs build."""

# Standard Library
import functools
import html
import pathlib
import re
import tarfile

# PIP3 modules
import mkdocs.config.defaults
import mkdocs.exceptions
import mkdocs.structure.files
import mkdocs.structure.pages
import quickjs

ARCHIVE = pathlib.Path(__file__).parent / "vendor" / "temml-0.14.1.tgz"
# Arithmatex has already handled escapes, code spans and Markdown block boundaries.
FORMULA = re.compile(r'<(div|span) class="arithmatex">([^<]*)</\1>')


#============================================
def on_files(files: mkdocs.structure.files.Files, *, config: mkdocs.config.defaults.MkDocsConfig) -> None:
	"""Keep the renderer in the build and publish only its local styles, font and license."""
	with tarfile.open(ARCHIVE) as archive:
		for entry in ("dist/Temml-Local.css", "dist/Temml.woff2", "LICENSE"):
			name = pathlib.PurePosixPath(entry).name
			files.append(mkdocs.structure.files.File.generated(
				config, src_uri=f"assets/temml/{name}", content=archive.extractfile(f"package/{entry}").read()
			))


#============================================
@functools.cache
def _renderer() -> quickjs.Object:
	"""Initialize Temml and its chemistry extension once. Pass author input as data."""
	context = quickjs.Context()
	with tarfile.open(ARCHIVE) as archive:
		for entry in ("dist/temml.min.js", "contrib/mhchem/mhchem.min.js"):
			context.eval(archive.extractfile(f"package/{entry}").read().decode("utf-8"))
	return context.eval(
		"(tex, displayMode) => temml.renderToString(tex, "
		"{displayMode, throwOnError: true, trust: false, xml: true})"
	)


#============================================
def on_page_content(content: str, *, page: mkdocs.structure.pages.Page, **kwargs: object) -> str:
	"""Keep Markdown outside formulas intact. Fail at the offending lesson on invalid TeX."""
	def typeset(match: re.Match[str]) -> str:
		display = match[1] == "div"
		tex = html.unescape(match[2]).strip()
		try:
			math = _renderer()(tex, display)
		except quickjs.JSException as error:
			message = f"{page.file.src_uri}: invalid TeX in {tex!r}: {error}"
			raise mkdocs.exceptions.BuildError(message) from error
		if display:
			return f'<div class="bp-equation">{math}</div>'
		return math

	rendered = FORMULA.sub(typeset, content)
	# An empty or unmatched display delimiter falls through Markdown as ordinary prose.
	if 'class="arithmatex"' in rendered or re.search(r'<p>\$\$(?:\s|</p>)', rendered):
		raise mkdocs.exceptions.BuildError(
			f"{page.file.src_uri}: unrendered math. Check the delimiters and blank lines around $$ blocks."
		)
	return rendered
