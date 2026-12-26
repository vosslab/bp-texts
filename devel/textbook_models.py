"""Publish one exploration page for each annotated local PDB link."""

# Standard Library
import html
import pathlib
import posixpath
import re
import zipfile

# PIP3 modules
import jinja2
import mkdocs.exceptions
import mkdocs.config.defaults
import mkdocs.structure.files
import yaml

HERE = pathlib.Path(__file__).resolve().parent
RUNTIME = HERE / "vendor" / "jsmol-16.5.11.zip"
MODEL = re.compile(
	r'\[(?P<title>[^\[\]<>\n]+)\]\((?P<path>[\w.-]+_assets/[\w.-]+\.pdb)\)'
	r'\{: \.bp-model data-view="(?P<view>[\w-]+)"(?: data-poster="(?P<poster>[\w.-]+\.webp)")? \}'
)


#============================================
def _read_views() -> dict[str, list[dict[str, str]]]:
	"""Only reviewed, named views supply Jmol commands to the browser."""
	views = yaml.safe_load((HERE / "molecular_views.yml").read_text(encoding="utf-8"))
	for name, scenes in views.items():
		if not isinstance(scenes, list) or not scenes:
			raise mkdocs.exceptions.PluginError(f"Missing molecular scenes for {name}")
		labels = set()
		for scene in scenes:
			if not all(isinstance(scene.get(key), str) and scene[key].strip()
					for key in ("label", "name", "detail", "script")):
				raise mkdocs.exceptions.PluginError(f"Incomplete molecular scene for {name}")
			if scene["label"] in labels:
				raise mkdocs.exceptions.PluginError(f"Duplicate scene label for {name}")
			labels.add(scene["label"])
	return views


#============================================
def _publish_runtime(files: mkdocs.structure.files.Files, config: mkdocs.config.defaults.MkDocsConfig) -> None:
	"""Publish the pinned JavaScript distribution as ordinary site files."""
	with zipfile.ZipFile(RUNTIME) as archive:
		for name in archive.namelist():
			path = pathlib.PurePosixPath(name)
			if path.is_absolute() or ".." in path.parts or "\\" in name:
				raise mkdocs.exceptions.PluginError(f"Unsafe JSmol archive entry {name}")
			files.append(mkdocs.structure.files.File.generated(
				config, src_uri=f"assets/jsmol/{name}", content=archive.read(name)
			))


#============================================
def _lesson_links(title: str, path: pathlib.PurePosixPath, has_state: bool, anchor: str) -> str:
	"""Keep the local download and any original exercise accessible from the lesson."""
	safe = html.escape(title)
	links = [
		f'<div class="bp-model" id="{anchor}" markdown="1">',
		"",
		f'<strong>{safe}</strong>',
		"",
		f'[Explore in 3D]({path.with_suffix(".html")})'
		f'{{: .bp-explore aria-label="Explore in 3D - {safe}" }}',
		f'[Download PDB]({path}){{: download="" aria-label="Download PDB - {safe}" }}',
		"",
	]
	if has_state:
		links.extend([
			'<details markdown="1"><summary>Original iCn3D view</summary>',
			"",
			f'[Download saved view]({path.with_name(path.stem + "_state.txt")}){{: download="" }}',
			"or [see how to open it](../front/interactive_models.md#open-a-saved-model).",
			"",
			"</details>",
			"",
		])
	links.append("</div>")
	return "\n".join(links)


#============================================
def on_files(
	files: mkdocs.structure.files.Files,
	*,
	config: mkdocs.config.defaults.MkDocsConfig,
) -> mkdocs.structure.files.Files:
	"""Expand model links before Markdown resolves paths and checks their destinations."""
	views = _read_views()
	template = jinja2.Environment(
		loader=jinja2.FileSystemLoader(HERE.parent / "overrides" / "partials"),
		autoescape=True, undefined=jinja2.StrictUndefined,
	).get_template("molecule.html")
	published = False
	for lesson in list(files.documentation_pages()):
		source = lesson.content_string
		if ".bp-model" not in source:
			continue
		lines = source.split("\n")
		parent = pathlib.PurePosixPath(lesson.src_uri).parent
		for index, line in enumerate(lines):
			if ".bp-model" not in line:
				continue
			location = f"{lesson.src_uri}:{index + 1}"
			match = MODEL.fullmatch(line.strip())
			if not match:
				raise mkdocs.exceptions.PluginError(f"{location}: malformed .bp-model link")
			title, profile = match["title"], match["view"]
			if profile not in views:
				raise mkdocs.exceptions.PluginError(f"{location}: unknown molecular view {profile}")
			path = pathlib.PurePosixPath(match["path"])
			expected = pathlib.PurePosixPath(lesson.src_uri).stem + "_assets"
			if path.parent.name != expected:
				raise mkdocs.exceptions.PluginError(f"{location}: put model files in {expected}/")
			pdb = parent / path
			poster = pdb.with_name(match["poster"] or pdb.with_suffix(".webp").name)
			for asset in (pdb, poster):
				if not files.get_file_from_path(str(asset)):
					raise mkdocs.exceptions.PluginError(f"{location}: missing model asset {asset}")
			viewer = str(pdb.with_suffix(".html"))
			if files.get_file_from_path(viewer):
				raise mkdocs.exceptions.PluginError(f"{location}: duplicate molecular viewer {viewer}")
			anchor = f"model-{path.stem}"
			back = posixpath.relpath(lesson.url, str(pdb.parent))
			if lesson.url.endswith("/"):
				back += "/"
			assets = posixpath.relpath("assets", str(pdb.parent))
			content = template.render(
				title=title, site_name=config.site_name, profile=profile, scenes=views[profile],
				pdb=pdb.name, poster=poster.name, back=f"{back}#{anchor}",
				assets=assets, notices=f"{assets}/jsmol/NOTICE.txt",
			)
			files.append(mkdocs.structure.files.File.generated(config, src_uri=viewer, content=content))
			state = pdb.with_name(pdb.stem + "_state.txt")
			has_state = files.get_file_from_path(str(state)) is not None
			lines[index] = _lesson_links(title, path, has_state, anchor)
			published = True
		lesson.content_string = "\n".join(lines)
	if published:
		_publish_runtime(files, config)
	return files
