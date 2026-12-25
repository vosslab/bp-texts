"""Recover editable text and illustrations from a textbook PDF export."""

import collections
import collections.abc
import dataclasses
import hashlib
import html
import itertools
import pathlib
import re
import unicodedata

import pymupdf
from PIL import Image


# These are the positions of the running furniture in the supported letter-size exports.
HEADER_BOTTOM = 47
FOOTER_TOP = 749

# Verified MathJax path signatures from the source PDF exports.
OUTLINE_DIGITS = {
	'clclccllccllcclc': '1',
	'ccccccccclclllccllccc': '2',
	'clcclllccllccclcl': '7',
	'cllllccllccllcclllllclll': '4',
	'cccccccccccccclccccccccccc': '3',
	'ccccccccccclcccccccccccccc': '6',
	'ccccccccccccccccclccccccccclc': '5',
	'ccccccccccclcccccccccccc': '9',
	'ccccccccccccccc': '0',
	'cccccccccccccclccccclcc': '8',
}
OUTLINE_DOT = 'cccc'


@dataclasses.dataclass
class Fragment:
	rect: pymupdf.Rect
	baseline: float
	size: float
	font: str
	block: int
	chars: list[dict]
	inline: str = ''


@dataclasses.dataclass
class Row:
	fragments: list[Fragment]
	rect: pymupdf.Rect
	baseline: float
	size: float
	font: str
	block: int
	bullet: float | None = None
	role: str = ''


@dataclasses.dataclass
class Illustration:
	rect: pymupdf.Rect
	role: str
	text: str = ''


def _text(value: str) -> str:
	"""Normalize the text layer and keep scientific characters as HTML entities."""
	value = ''.join(char for char in value if char != '\x00' and unicodedata.category(char) not in {'Co', 'Cf'})
	value = unicodedata.normalize('NFC', value).replace('\xa0', ' ').replace('\ufffd', '')
	return value


def _markdown(value: str) -> str:
	value = html.escape(_text(value), quote=False)
	value = re.sub(r'([\\*_`\[\]])', r'\\\1', value)
	value = value.encode('ascii', 'xmlcharrefreplace').decode('ascii')
	return value


def _visible(fragment: Fragment) -> str:
	return _text(''.join(char['c'] for char in fragment.chars))


def _row_text(row: Row) -> str:
	return ''.join(_visible(fragment) for fragment in row.fragments).strip()


def _intersects(rect: pymupdf.Rect, regions: collections.abc.Iterable[pymupdf.Rect]) -> bool:
	return any(rect.intersects(region) for region in regions)


def _union(rects: collections.abc.Iterable[pymupdf.Rect]) -> pymupdf.Rect:
	result = pymupdf.Rect()
	for rect in rects:
		result |= rect
	return result


def _application_link(link: dict) -> str:
	uri = link['uri'].strip()
	if uri.startswith(('https://', 'http://', 'mailto:')):
		return uri.replace(' ', '%20').replace('(', '%28').replace(')', '%29').replace('>', '%3E')
	return ''


def _links(page: pymupdf.Page) -> list[tuple[pymupdf.Rect, str]]:
	return [
		(pymupdf.Rect(link['from']), _application_link(link))
		for link in page.get_links()
		if link['kind'] == pymupdf.LINK_URI and _application_link(link)
	]


def _char_link(char: dict, links: list[tuple[pymupdf.Rect, str]]) -> str:
	rect = pymupdf.Rect(char['bbox'])
	point = (rect.tl + rect.br) / 2
	for region, url in links:
		if region.contains(point):
			return url
	return ''


def _run(value: str, font: str, tag: str, url: str) -> str:
	if not value.strip():
		return ' ' if value else ''
	leading = ' ' if value[0].isspace() else ''
	trailing = ' ' if value[-1].isspace() else ''
	value = _markdown(value.strip())
	if tag:
		value = f'<{tag}>{value}</{tag}>'
	elif 'BoldItal' in font:
		value = f'<strong><em>{value}</em></strong>'
	elif 'Bold' in font:
		value = f'<strong>{value}</strong>'
	elif 'Italic' in font:
		value = f'*{value}*'
	if url:
		value = f'[{value}]({url})'
	result = f'{leading}{value}{trailing}'
	return result


def _script_tag(fragment: Fragment, row: Row) -> str:
	delta = fragment.baseline - row.baseline
	if fragment.size < row.size - 1.2 and abs(delta) > 1.1:
		return 'sub' if delta > 0 else 'sup'
	return ''


def _row_markdown(row: Row, links: list[tuple[pymupdf.Rect, str]]) -> str:
	chars = []
	scripts = [fragment.rect for fragment in row.fragments if _script_tag(fragment, row)]
	for fragment in row.fragments:
		if fragment.inline:
			chars.append((fragment.rect.x0, fragment.rect.x1, '', 'image', '', fragment.inline))
			continue
		tag = _script_tag(fragment, row)
		font = fragment.font if row.role != 'heading' else ''
		for char in fragment.chars:
			value = _text(char['c'])
			if not value:
				continue
			rect = pymupdf.Rect(char['bbox'])
			if value.isspace() and not tag and any(
				rect.x0 >= script.x0 - 0.3 and rect.x1 <= script.x1 + 0.3 for script in scripts
			):
				continue
			chars.append((rect.x0, rect.x1, font, tag, _char_link(char, links), value))
	runs = []
	right = row.rect.x0
	for x0, x1, font, tag, url, value in sorted(chars, key=lambda char: char[0]):
		if x0 - right > row.size * 0.32 and not tag:
			runs.append(('', '', '', ' '))
		runs.append((font, tag, url, value))
		right = max(right, x1)
	parts = []
	for (font, tag, url), group in itertools.groupby(runs, key=lambda run: run[:3]):
		value = ''.join(run[3] for run in group)
		parts.append(value if tag == 'image' else _run(value, font, tag, url))
	return ''.join(parts).strip()


def _fragments(page: pymupdf.Page, font_scale: float = 1.0) -> list[Fragment]:
	flags = pymupdf.TEXTFLAGS_RAWDICT & ~pymupdf.TEXT_PRESERVE_IMAGES
	fragments = []
	for block in page.get_text('rawdict', flags=flags)['blocks']:
		for line in block['lines']:
			for span in line['spans']:
				rect = pymupdf.Rect(span['bbox'])
				if rect.y1 <= HEADER_BOTTOM or rect.y0 >= FOOTER_TOP:
					continue
				if abs(line['dir'][1]) > 0.1 or span['font'].startswith('FontAwesome'):
					continue
				fragment = Fragment(
					rect, span['origin'][1], span['size'] * font_scale,
					span['font'], block['number'], span['chars'],
				)
				if _visible(fragment):
					fragments.append(fragment)
	return fragments


def _body_font_scale(document: pymupdf.Document) -> float:
	"""Normalize shrunken prose to the usual 9.6-point LibreTexts body font."""
	for page in document:
		# Sample wide serif spans on the first prose page to avoid titles,
		# diagram labels, and narrow columns such as the index.
		prose_sizes = collections.Counter(
			round(fragment.size, 2) for fragment in _fragments(page)
			if 'Serif' in fragment.font and fragment.rect.width >= page.rect.width / 2
		)
		if prose_sizes:
			body_size, _ = prose_sizes.most_common(1)[0]
			if body_size < 8.3:
				return 9.6 / body_size
			break
	return 1.0


def _nearest_row(fragment: Fragment, rows: list[Row], scripts: bool) -> Row | None:
	candidates = []
	for row in rows:
		delta = abs(fragment.baseline - row.baseline)
		if delta > (6 if scripts else 0.75):
			continue
		if scripts and fragment.size >= row.size - 1.2:
			continue
		gap = 7 if scripts else (80 if fragment.block == row.block else 9)
		if fragment.rect.x0 > row.rect.x1 + gap or fragment.rect.x1 < row.rect.x0 - gap:
			continue
		candidates.append(row)
	return min(candidates, key=lambda row: abs(fragment.baseline - row.baseline), default=None)


def _append_fragment(row: Row, fragment: Fragment) -> None:
	row.fragments.append(fragment)
	row.rect |= fragment.rect


def _rows(fragments: list[Fragment]) -> list[Row]:
	rows = []
	small = []
	for fragment in sorted(fragments, key=lambda part: (round(part.baseline, 1), part.rect.x0)):
		if fragment.size <= 8 and _visible(fragment).strip():
			small.append(fragment)
			continue
		row = _nearest_row(fragment, rows, scripts=False)
		if row:
			_append_fragment(row, fragment)
		else:
			rows.append(Row(
				[fragment], pymupdf.Rect(fragment.rect), fragment.baseline,
				fragment.size, fragment.font, fragment.block,
			))
	for fragment in small:
		row = _nearest_row(fragment, rows, scripts=True)
		if not row:
			row = _nearest_row(fragment, rows, scripts=False)
		if row:
			_append_fragment(row, fragment)
		else:
			rows.append(Row(
				[fragment], pymupdf.Rect(fragment.rect), fragment.baseline,
				fragment.size, fragment.font, fragment.block,
			))
	return [row for row in sorted(rows, key=lambda row: (row.baseline, row.rect.x0)) if _row_text(row)]


class _PictureBounds(pymupdf.mupdf.FzDevice2):
	"""Collect image placements with the clipping active at each paint operation."""

	def __init__(self) -> None:
		super().__init__()
		self.rects: list[pymupdf.Rect] = []
		self.use_virtual_fill_image()
		self.use_virtual_fill_image_mask()
		self.use_virtual_fill_shade()

	def _append_clipped(self, bounds: pymupdf.Rect, alpha: float) -> None:
		if alpha:
			scissor = self.fz_device_current_scissor()
			clip = pymupdf.Rect(scissor.x0, scissor.y0, scissor.x1, scissor.y1)
			self.rects.append(bounds & clip)

	def fill_image(
		self, context: object, image: pymupdf.mupdf.FzImage,
		transform: pymupdf.mupdf.FzMatrix, alpha: float,
		color_params: pymupdf.mupdf.FzColorParams,
	) -> None:
		matrix = pymupdf.Matrix(
			transform.a, transform.b, transform.c, transform.d, transform.e, transform.f,
		)
		bounds = pymupdf.Rect(0, 0, 1, 1) * matrix
		self._append_clipped(bounds, alpha)

	def fill_image_mask(
		self, context: object, image: pymupdf.mupdf.FzImage,
		transform: pymupdf.mupdf.FzMatrix, colorspace: object, color: object,
		alpha: float, color_params: pymupdf.mupdf.FzColorParams,
	) -> None:
		self.fill_image(context, image, transform, alpha, color_params)

	def fill_shade(
		self, context: object, shade: pymupdf.mupdf.FzShade,
		transform: pymupdf.mupdf.FzMatrix, alpha: float,
		color_params: pymupdf.mupdf.FzColorParams,
	) -> None:
		# PyMuPDF also includes PDF gradients in its image extraction.
		rect = pymupdf.mupdf.ll_fz_bound_shade(shade, transform)
		self._append_clipped(pymupdf.Rect(rect.x0, rect.y0, rect.x1, rect.y1), alpha)


def _picture_regions(page: pymupdf.Page, cover: bool) -> list[Illustration]:
	device = _PictureBounds()
	mupdf = pymupdf.mupdf
	transform = mupdf.FzMatrix(*page.derotation_matrix)
	page.this.fz_run_page_contents(device, transform, mupdf.FzCookie())
	device.fz_close_device()
	pictures = []
	for rect in device.rects:
		if rect.y1 <= HEADER_BOTTOM or rect.y0 >= FOOTER_TOP or rect.is_empty:
			continue
		if cover and rect.height > page.rect.height * 0.9:
			pictures.append(Illustration(rect, 'Cover'))
		else:
			pictures.append(Illustration(rect, 'Figure'))
	return pictures


def _frames(drawings: list[dict]) -> list[pymupdf.Rect]:
	# The export draws a stroke-only exterior frame around CSS tables and panel layouts.
	frames = [
		path['rect'] for path in drawings
		if path['type'] == 's' and len(path['items']) == 1 and path['items'][0][0] == 're'
		and path['rect'].width > 110 and path['rect'].height > 24
		and path['rect'].y0 > HEADER_BOTTOM and path['rect'].y1 < FOOTER_TOP
	]
	return frames


def _table_regions(
	page: pymupdf.Page, drawings: list[dict], pictures: list[Illustration],
) -> list[Illustration]:
	frames = _frames(drawings)
	if not frames:
		return []
	regions = []
	for table in page.find_tables(strategy='lines_strict', use_layout=False).tables:
		if table.row_count < 2 or table.col_count < 2:
			continue
		rect = pymupdf.Rect(table.bbox)
		frame = next((frame for frame in frames if (frame + (-2, -2, 2, 2)).contains(rect)), None)
		if frame is None or _intersects(frame, (region.rect for region in regions)):
			continue
		values = table.extract()
		# A crop preserves diagrams, unusual spanning cells, and vector-only characters.
		has_visuals = _intersects(frame, (picture.rect for picture in pictures)) or any(
			path['type'] == 'fs' and path['rect'].intersects(frame) for path in drawings
		)
		markdown = ''
		if not has_visuals and all(all(cell is not None for cell in row) for row in values):
			lines = ['| ' + ' | '.join(_markdown(cell).replace('\n', ' ').replace('|', r'\|')
				for cell in row) + ' |' for row in values]
			lines.insert(1, '| ' + ' | '.join(['---'] * table.col_count) + ' |')
			markdown = '\n'.join(lines)
		regions.append(Illustration(frame, 'Table', markdown))
	return regions


def _bullet(row: Row, rect: pymupdf.Rect) -> bool:
	return (
		abs(rect.width - 3) < 0.7 and abs(rect.height - 3) < 0.7
		and 5 < row.rect.x0 - rect.x1 < 9
		and 3 < row.baseline - rect.y0 < 6
	)


def _clipped_figures(
	operations: list[dict], drawings: list[dict], pictures: list[Illustration], tables: list[Illustration],
) -> list[Illustration]:
	# Embedded diagrams have their own clipping rectangles inside the page body.
	# Keep the whole rectangle to retain labels alongside the drawing and raster panels.
	clips = set()
	active = []
	for path in operations:
		level = path['level']
		while active and active[-1][0] >= level:
			active.pop()
		if path['type'] == 'clip' and len(path['items']) == 1 and path['items'][0][0] == 're':
			rect = path['scissor']
			if 25 < rect.width < 495 and 18 < rect.height and HEADER_BOTTOM < rect.y0 < rect.y1 < FOOTER_TOP:
				active.append((level, rect))
		elif path['type'] in {'f', 's', 'fs'}:
			for _, rect in active:
				if rect.contains(path['rect']) and path['rect'].get_area() < rect.get_area() / 2:
					clips.add(tuple(rect))
	figures = []
	clip_rects = list(map(pymupdf.Rect, clips))
	for frame in _frames(drawings):
		if not any(frame.contains(rect) for rect in clip_rects):
			continue
		panels = {
			tuple(path['rect']) for path in drawings
			if path['type'] == 'f' and len(path['items']) == 1 and path['items'][0][0] == 're'
			and frame.contains(path['rect']) and path['rect'].height >= frame.height - 2
		}
		if len(panels) > 1 and _union(map(pymupdf.Rect, panels)).width >= frame.width - 2:
			clip_rects.append(frame)
	for rect in sorted(clip_rects, key=lambda rect: (-rect.get_area(), rect.y0, rect.x0)):
		if _intersects(rect, (region.rect for region in tables + figures)):
			continue
		if any(rect.intersects(picture.rect) and not rect.contains(picture.rect) for picture in pictures):
			continue
		figures.append(Illustration(rect, 'Figure'))
	return figures


def _vector_rectangles(
	drawings: list[dict], rows: list[Row], occupied: list[pymupdf.Rect],
) -> list[pymupdf.Rect]:
	result = []
	for path in drawings:
		rect = path['rect']
		if rect.y0 < HEADER_BOTTOM or rect.y1 >= FOOTER_TOP:
			continue
		if rect.height == 0 or rect.width == 0:
			rect = rect + (-0.3, -0.3, 0.3, 0.3)
		if _intersects(rect, occupied):
			continue
		if rect.width > 470 or rect.height > 680:
			continue
		if len(path['items']) == 1 and path['items'][0][0] == 're' and path['type'] == 'f':
			if rect.width > 30 or rect.height > 15:
				continue
		marker = next((row for row in rows if _bullet(row, rect)), None)
		if marker:
			marker.bullet = rect.x0
		else:
			result.append(rect)
	return result


def _outline_number(rect: pymupdf.Rect, drawings: list[dict]) -> str:
	"""Return an aligned run of outlined digits fully contained in the crop."""
	parts = []
	contained = rect + (-0.3, -0.3, 0.3, 0.3)
	for path in drawings:
		path_rect = path['rect']
		if not contained.contains(path_rect) or path_rect.width > 470 or path_rect.height > 680:
			continue
		if path['type'] != 'fs':
			continue
		signature = ''.join(item[0] for item in path['items'])
		value = OUTLINE_DIGITS.get(signature, '.' if signature == OUTLINE_DOT else '')
		if not value:
			continue
		parts.append((path_rect, value))
	if len(parts) < 2:
		return ''
	parts.sort(key=lambda part: part[0].x0)
	digit_ends = [part[0].y1 for part in parts if part[1] != '.']
	if not digit_ends:
		return ''
	for index, (path_rect, value) in enumerate(parts):
		if index and path_rect.x0 - parts[index - 1][0].x1 > 2.1:
			return ''
		if value == '.' and (
			index == 0 or index == len(parts) - 1 or path_rect.width > 1.5
			or path_rect.height > 1.5 or abs(path_rect.y1 - max(digit_ends)) > 1.1
		):
			return ''
		if value != '.' and (
			path_rect.height < 3 or abs(path_rect.y1 - max(digit_ends)) > 1.1
		):
			return ''
	value = ''.join(part[1] for part in parts)
	if not re.fullmatch(r'\d+(?:\.\d+)*', value):
		return ''
	return value


def _bands(rects: list[pymupdf.Rect], tolerance: float) -> list[pymupdf.Rect]:
	bands = []
	for rect in sorted(rects, key=lambda rect: rect.y0):
		if bands and rect.y0 <= bands[-1].y1 + tolerance:
			bands[-1] |= rect
		else:
			bands.append(pymupdf.Rect(rect))
	return bands


def _inline_images(
	rows: list[Row], vectors: list[pymupdf.Rect], drawings: list[dict],
) -> tuple[list[tuple[Row, pymupdf.Rect, str]], list[pymupdf.Rect]]:
	assigned: dict[int, list[pymupdf.Rect]] = {}
	centers = [sorted(
		(char['bbox'][0] + char['bbox'][2]) / 2 for fragment in row.fragments
		for char in fragment.chars if _text(char['c']).strip()
	) for row in rows]
	remainder = []
	for vector in vectors:
		matches = [
			(index, row) for index, row in enumerate(rows)
			if row.size >= 8.3 and row.rect.y0 - 2 <= vector.y0 <= row.baseline + 1
			and vector.y1 <= row.rect.y1 + 3
			and vector.height <= 15 and vector.width <= 200
			and not any(vector.x0 <= center <= vector.x1 for center in centers[index])
		]
		if matches:
			index, row = min(matches, key=lambda pair: abs(pair[1].baseline - vector.y1))
			assigned.setdefault(index, []).append(vector)
		else:
			remainder.append(vector)
	result = []
	for index, rects in assigned.items():
		groups: list[list[pymupdf.Rect]] = []
		right = 0.0
		for rect in sorted(rects, key=lambda rect: rect.x0):
			if groups and rect.x0 <= right + 4 and not any(
				right <= center <= rect.x0 for center in centers[index]
			):
				groups[-1].append(rect)
				right = max(right, rect.x1)
			else:
				groups.append([rect])
				right = rect.x1
		row = rows[index]
		for group in groups:
			rect = _union(group)
			value = _outline_number(rect, drawings)
			# A line can begin or end with paths beyond the selectable text.
			if rect.x1 >= row.rect.x0 - 4 and rect.x0 <= row.rect.x1 + 4:
				result.append((row, rect, value))
			else:
				remainder.extend(group)
	return result, remainder


def _vector_regions(
	rows: list[Row], vectors: list[pymupdf.Rect], drawings: list[dict],
) -> list[Illustration]:
	regions = []
	labels = [row.rect for row in rows if row.size < 8.3]
	for band in _bands(vectors + labels, tolerance=8):
		parts = [vector for vector in vectors if vector.intersects(band)]
		if not parts or band.width < 8:
			continue
		if _intersects(band, (
			row.rect for row in rows if row.size >= 8.3
		)):
			continue
		role = 'Equation' if band.height < 50 and len(parts) > 4 else 'Figure'
		value = _outline_number(band, drawings)
		regions.append(Illustration(band, 'Equation', value) if value else Illustration(band, role))
	return regions


def _asset(
	page: pymupdf.Page, directory: pathlib.Path, rect: pymupdf.Rect,
	description: str, inline: bool, quality: int,
) -> str:
	directory.mkdir(parents=True, exist_ok=True)
	padding = 0.6 if inline else 1.25
	clip = (rect + (-padding, -padding, padding, padding)) & page.rect
	pixmap = page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), clip=clip, alpha=False)
	picture = Image.frombytes('RGB', (pixmap.width, pixmap.height), pixmap.samples)
	name = _asset_name(description)
	path = directory / f'{name}.webp'
	if path.exists():
		content = hashlib.sha256(picture.tobytes()).hexdigest()[:8]
		path = directory / f'{name}_{content}.webp'
	if not path.exists():
		picture.save(path, 'WEBP', quality=quality)
	name = path.name
	return f'{directory.name}/{name}'


def _asset_name(description: str) -> str:
	"""Turn a caption or nearby scientific context into a concise file slug."""
	value = html.unescape(description)
	value = re.sub(r'!\[[^]]*\]\([^)]*\)', ' ', value)
	value = re.sub(r'<[^>]+>|[*_`#>]', ' ', value)
	value = re.sub(r'https?://\S+', ' ', value)
	value = re.sub(
		r'^(?:figure|fig\.?|table)\s*(?:\d+(?:\.\d+)*(?:[a-z])?\s*[:.)-]?\s*)',
		'', value, flags=re.IGNORECASE,
	)
	value = re.sub(r'\b(?:figure|fig\.?|table)\s+\d+(?:\.\d+)*\b', ' ', value,
		flags=re.IGNORECASE)
	if re.fullmatch(r'\s*\d+(?:\.\d+)*\s*', value):
		value = ''
	value = re.sub(r'[^A-Za-z0-9]+', '_', value).strip('_').lower()
	value = re.sub(r'_+', '_', value)[:72].rstrip('_')
	value = re.sub(r'^(?:figure|fig|table|equation)_+', '', value)
	value = re.sub(r'^\d+(?:_\d+)+_', '', value)
	return value or 'scientific_illustration'


def _heading_level(row: Row, has_title: bool) -> int:
	if row.role != 'heading':
		return 0
	if row.size > 12.5:
		return 2
	if row.size >= 10.7:
		return 3 if has_title else 2
	return 4 if has_title else 3


def _caption(row: Row) -> bool:
	return bool(re.match(r'^(fig(?:ure)?\.?|table)\b', _row_text(row), re.IGNORECASE))


def _illustration_description(region: Illustration, rows: list[Row]) -> str:
	"""Use a nearby caption, then local scientific text and its section heading."""
	caption = min((
		row for row in rows if _caption(row)
		and min(abs(row.rect.y0 - region.rect.y1), abs(region.rect.y0 - row.rect.y1)) <= 24
	), key=lambda row: min(abs(row.rect.y0 - region.rect.y1),
		abs(region.rect.y0 - row.rect.y1)), default=None)
	if caption:
		return _row_text(caption)

	heading = max((row for row in rows if row.role == 'heading'
		and row.rect.y1 <= region.rect.y0), key=lambda row: row.rect.y1, default=None)
	context = min((row for row in rows if row.role != 'heading' and not _caption(row)
		and row.size >= 8.3 and abs(row.rect.y0 - region.rect.y1) <= 42),
		key=lambda row: min(abs(row.rect.y0 - region.rect.y1),
			abs(region.rect.y0 - row.rect.y1)), default=None)
	parts = [region.role]
	if heading:
		parts.append(_row_text(heading))
	if context:
		parts.append(_row_text(context))
	return ': '.join(parts)


def figure_alt(description: str) -> str:
	"""Keep the Markdown image label descriptive and leave URLs to the caption."""
	description = re.sub(r'\s*\([^()]*https?://[^()]*\)|\s+https?://.*$', '', description)
	return description.rstrip().replace('/', '&#47;')


def _formatted_page(
	rows: list[Row], illustrations: list[Illustration], links: list[tuple[pymupdf.Rect, str]],
	has_title: bool, layout: str,
) -> str:
	items = [(row.rect.y0, row.rect.x0, row) for row in rows]
	items.extend((figure.rect.y0, figure.rect.x0, figure) for figure in illustrations)
	column_start = min((y for y, x, _ in items if x > 320), default=750) - 1
	if layout == 'index':
		items.sort(key=lambda item: (round((item[1] - 53) / 172), item[0], item[1]))
	elif layout == 'licensing':
		items.sort(key=lambda item: (
			0 if item[0] < column_start else (2 if item[1] > 320 else 1), item[0], item[1],
		))
	else:
		items.sort(key=lambda item: (round(item[0], 1), item[1]))
	lines = []
	previous = None
	list_indent = None
	list_origin = None
	list_origins = {}
	previous_heading_level = 1
	first_heading = True
	for _, _, item in items:
		if isinstance(item, Illustration):
			lines.extend(('', item.text))
			previous = None
			list_indent = None
			list_origin = None
			continue
		value = _row_markdown(item, links if item.role != 'heading' else [])
		if not value:
			continue
		level = _heading_level(item, has_title)
		if level:
			is_page_title = first_heading and has_title and item.size > 12.5
			first_heading = False
			level = min(level, previous_heading_level + 1)
			lines.extend(('', '#' * level + ' ' + value))
			if not is_page_title:
				previous_heading_level = level
			list_indent = None
		elif item.bullet is not None:
			column = 'right' if layout == 'licensing' and item.rect.x0 > 320 else 'left'
			if layout == 'licensing':
				list_origin = list_origins.get(column)
			if list_indent is None or list_origin is None:
				lines.append('')
				list_origin = item.bullet
				if layout == 'licensing':
					list_origins[column] = list_origin
			list_origin = min(list_origin, item.bullet)
			if layout == 'licensing':
				list_origins[column] = list_origin
			indent = max(0, round((item.bullet - list_origin) / 13.5))
			lines.append('    ' * indent + '- ' + value)
			list_indent = indent
		elif previous and (previous.block == item.block or (
			any(fragment.inline for fragment in item.fragments) and not _row_text(item).strip('.,;:!?')
		)) and (
			item.baseline - previous.baseline <= 15
			and item.baseline - previous.baseline > 2
			and abs(item.rect.x0 - previous.rect.x0) < 7
			and layout != 'index'
		) and previous.role != 'heading':
			lines[-1] += ' ' + value
		else:
			value = re.sub(r'^([#>+-])(?= )', r'\\\1', value)
			value = re.sub(r'^(\d+)([.)])(?= )', r'\1\\\2', value)
			lines.extend(('', value))
			list_indent = None
		previous = item
	return '\n'.join(lines).strip()


def _classify(rows: list[Row]) -> None:
	for row in rows:
		if 'Sans' in row.font and row.size >= 9.75 and row.rect.x0 < 76 and not _caption(row):
			row.role = 'heading'


def _page_markdown(
	page: pymupdf.Page, asset_dir: pathlib.Path, name: str, has_title: bool,
	font_scale: float = 1.0, quality: int = 95,
) -> tuple[str, bool]:
	operations = page.get_drawings(extended=True)
	drawings = [path for path in operations if path['type'] in {'f', 's', 'fs'}]
	pictures = _picture_regions(page, 'Cover' in name)
	tables = _table_regions(page, drawings, pictures)
	clipped = _clipped_figures(operations, drawings, pictures, tables)
	pictures = [picture for picture in pictures if not _intersects(
		picture.rect, (region.rect for region in tables + clipped),
	)]
	occupied = [region.rect for region in pictures + tables + clipped if region.role != 'Cover']
	fragments = [
		fragment for fragment in _fragments(page, font_scale)
		if not _intersects(fragment.rect, occupied)
	]
	rows = _rows(fragments)
	_classify(rows)
	vectors = _vector_rectangles(drawings, rows, occupied)
	inline, remainder = _inline_images(rows, vectors, drawings)
	figures = _vector_regions(rows, remainder, drawings)
	rows = [row for row in rows if not _intersects(row.rect, (figure.rect for figure in figures))]
	regions = pictures + tables + clipped + figures
	for row, rect, value in inline:
		if value:
			row.fragments.append(Fragment(rect, row.baseline, row.size, '', row.block, [], value))
			row.rect |= rect
			continue
		description = _row_text(row) or 'Inline notation'
		source = _asset(page, asset_dir, rect, description, inline=True, quality=quality)
		width = round((rect.width + 1.2) * 1.6)
		description = _markdown(description)
		if description:
			description = f'Inline notation: {description}'
		else:
			description = 'Inline notation'
		tag = f'![{description}]({source}){{ width="{width}" }}'
		row.fragments.append(Fragment(rect, row.baseline, row.size, '', row.block, [], tag))
		row.rect |= rect
	for region in sorted(regions, key=lambda region: (region.rect.y0, region.rect.x0)):
		if region.text:
			continue
		description = _illustration_description(region, rows)
		source = _asset(page, asset_dir, region.rect, description, inline=False, quality=quality)
		region.text = f'![{figure_alt(_markdown(description))}]({source})'
	has_title = has_title or any(row.role == 'heading' and row.size > 12.5 for row in rows)
	layout = ''
	if 'Detailed_Licensing' in name:
		layout = 'licensing'
	elif name.endswith('_Index'):
		layout = 'index'
	body = _formatted_page(rows, regions, _links(page), has_title, layout)
	return body, has_title


def convert(pdf_path: pathlib.Path, asset_dir: pathlib.Path, *, quality: int = 95) -> str:
	"""Convert a source PDF to Markdown and WebP illustrations.

	Args:
		pdf_path: PDF source file to recover.
		asset_dir: Directory for extracted illustration files.
		quality: WebP encoding quality. Use 95 for teaching figures or 90 for smaller files.
	"""
	if quality not in {90, 95}:
		raise ValueError("WebP quality must be 90 or 95")
	with pymupdf.open(pdf_path) as document:
		pages = []
		has_title = False
		font_scale = _body_font_scale(document)
		for page in document:
			body, has_title = _page_markdown(
				page, asset_dir, pdf_path.stem, has_title, font_scale, quality,
			)
			if body:
				pages.append(body)
	return '\n\n'.join(pages) + '\n'
