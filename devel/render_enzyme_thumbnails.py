#!/usr/bin/env python3
"""Make review copies of the enzyme thumbnails from local wwPDB files and illustrate."""

import argparse
import collections.abc
import gzip
import json
import math
import pathlib
import re
import statistics
import subprocess

import defusedxml.ElementTree as ET

# Each recipe specifies the authored SVG, illustrate XYZ angles, and chain colors.
VIEWS = {
	"1HEW": ("unit02/enzyme_catalysis", [-49.952, -36.4823, -129.6218], {"A": "blue"}),
	"5Y02": ("ch04/protein_structure_overview", [122.6825, -28.9168, 80.395],
		{"A": "teal", "B": "ice"}),
	"1CHO": ("ch08/inhibitor_blocks_enzyme", [71.4123, 63.5556, -110.4226],
		{"E": "cyan", "F": "cyan", "G": "cyan", "I": "copper"}),
	"6PFK": ("ch08/allosteric_regulation", [-88.3787, -57.7848, 159.9789],
		{"A": "ice", "B": "mint", "C": "ice", "D": "ice"}),
	"1ZA1": ("ch09/allosteric_protein_switch", [0, -88, 34],
		dict(zip("ABCDEFGHIJKL", ["blue", "rose", "marine", "rose"] * 3, strict=True))),
}
PALETTE = {
	"blue": "a1d6e4", "cyan": "5295ad", "teal": "4ca3a5", "ice": "bfdff0",
	"mint": "a7cebc", "copper": "ffc08a", "rose": "bb6170", "gold": "ffc049",
	"orange": "bd4916", "amber": "ef8a1a", "marine": "7cbfcf",
	"slate": "616589", "pearl": "dfebe8", "sky": "c9e5ef",
}
LIGANDS = {"1HEW": "NAG", "1ZA1": "CTP", "6PFK": "PGA"}


def xyz(line: str) -> list[float]:
	"""Read Cartesian coordinates in angstroms from a PDB atom record."""
	return [float(line[start:start+8]) for start in (30, 38, 46)]


def centroid(lines: list[str]) -> list[float]:
	return [statistics.mean(axis) for axis in zip(*map(xyz, lines), strict=True)]


def residue_centers(records: list[str]) -> list[str]:
	"""Represent each protein residue by the centroid of its selected heavy atoms."""
	residues = {}
	for line in records:
		residues.setdefault(line[21:27], []).append(line)
	points = []
	for atoms in residues.values():
		first = atoms[0]
		position = "".join(f"{v:8.3f}" for v in centroid(atoms))
		points.append(first[:12] + " CA " + first[16:30] + position + first[54:76] + " C")
	return points


def atcase(lines: collections.abc.Iterable[str]) -> list[str]:
	"""Join the three assembly copies and collapse each protein residue to one center."""
	protein = []
	ligands = []
	model = 0
	for line in lines:
		if line.startswith("MODEL"):
			model = int(line.split()[1])
		if not line.startswith(("ATOM  ", "HETATM")) or line[16] not in " A":
			continue
		chain = chr(ord(line[21]) + 4 * (model - 1))
		line = line[:21] + chain + line[22:]
		if line.startswith("ATOM  "):
			protein.append(line)
		elif line[17:20] == "CTP":
			ligands.append(line.rstrip())
	if model != 3 or len(ligands) != 174:
		raise ValueError("Use 1ZA1.pdb1.gz with three assembly copies and six bound CTPs")
	return residue_centers(protein) + ligands


def rotate(point: list[float], angles: list[float]) -> list[float]:
	"""Apply illustrate's Z, Y, X rotations in its down, right, toward-eye frame."""
	x, y, z = point
	a, b, c = map(math.radians, angles)
	x, y = math.cos(c)*x - math.sin(c)*y, math.sin(c)*x + math.cos(c)*y
	x, z = math.cos(b)*x + math.sin(b)*z, -math.sin(b)*x + math.cos(b)*z
	return [x, math.cos(a)*y - math.sin(a)*z, math.sin(a)*y + math.cos(a)*z]


def selection(
	folder: pathlib.Path, code: str, chains: dict[str, str], angles: list[float],
) -> tuple[list[str], dict]:
	"""Select the deposited partners, with an explicit cut plane for the pocket detail."""
	if code == "1ZA1":
		with gzip.open(folder / "1ZA1.pdb1.gz", "rt") as handle:
			return atcase(handle), {"margin": 34}
	lines = (folder / f"{code}.pdb").read_text().splitlines()
	if lines[0][62:66] != code:
		raise ValueError(f"Check the PDB identifier in {code}.pdb")
	protein = [s for s in lines if s.startswith("ATOM  ") and s[21] in chains and s[16] in " A"]
	ligand = []
	if code in LIGANDS:
		ligand = [s for s in lines if s.startswith("HETATM") and s[17:20] == LIGANDS[code]]
	if code == "6PFK":
		ligand = [s for s in ligand if s[21:26] == "A 325"]
		center = rotate(centroid(ligand), angles)
		protein = [s for s in protein if rotate(xyz(s), angles)[2] < center[2]]
		center[2] += 60
		return protein + ligand, {"scale": 36, "center": [round(v, 4) for v in center]}
	return protein + ligand, {"margin": 34}


def scene(code: str, angles: list[float], chains: dict[str, str], frame: dict) -> tuple[dict, list[str]]:
	"""Use the renderer's silhouette and subunit boundaries without internal ink disks."""
	colors = []
	rules = []

	def add(selector: dict, name: str, radius: float) -> None:
		colors.append(name)
		color = [v / 255 for v in bytes.fromhex(PALETTE[name])]
		rules.append({"selector": selector, "color": color, "radius": radius})

	if code == "1HEW":
		add({"residue_name": "NAG", "residue_range": {"start": 2, "end": 2}}, "orange", 1.74)
	if code in LIGANDS:
		ligand_color = {"6PFK": "orange", "1HEW": "amber", "1ZA1": "gold"}[code]
		add({"residue_name": LIGANDS[code]}, ligand_color, 1.74)
	for chain, name in chains.items():
		add({"chain": {"id": chain}}, name, 3.06 if code == "1ZA1" else 1.68)
	settings = {
		"width": 640, "height": 640, "orientation": angles, "framing": frame,
		"outlines": {"contour_enabled": False, "subunit_enabled": True}, "atom_rules": rules,
	}
	return settings, sorted(set(colors))


def tint(color: bytes, palette: list[str]) -> tuple[str, int]:
	"""Recover the material from hue and bin the renderer's ambient exposure."""
	def hue(rgb: bytes) -> list[float]:
		return [v / max(rgb) for v in rgb]

	name = min(palette, key=lambda key: math.dist(hue(color), hue(bytes.fromhex(PALETTE[key]))))
	exposure = max(color) / max(bytes.fromhex(PALETTE[name]))
	return name, max(0, min(4, round((exposure - .70) * 14)))


def gradient(name: str, level: int) -> str:
	"""Share a restrained upper-left light across atoms of similar exposure."""
	rgb = bytes.fromhex(PALETTE[name])
	value = [.59, .69, .79, .89, 1][level]
	parts = [f'    <radialGradient id="{name}{level}" cx=".33" cy=".27" r=".76">']
	for offset, factor in [(0, 1.04), (.56, 1), (1, .87)]:
		color = bytes(min(255, round(v * factor * value)) for v in rgb).hex()
		parts.append(f'      <stop offset="{offset}" stop-color="#{color}"/>')
	return "\n".join(parts + ["    </radialGradient>"])


def simplify(raw: pathlib.Path, palette: list[str]) -> tuple[float, str]:
	"""Preserve disk order and boundary arcs in the fixed 640-unit renderer frame."""
	root = ET.parse(raw).getroot()
	surface = root.find("{*}g[@id='molecular-surface']")
	paints = {}
	for node in root.findall("{*}defs/{*}radialGradient"):
		# The second stop is the unmodified local color for both contact and rim shading.
		base = bytes.fromhex(node[1].attrib["stop-color"][1:])
		paints[f'url(#{node.attrib["id"]})'] = tint(base, palette)
	body = ['  <g id="silhouette" fill="#294757">']
	ink = True
	used = set()
	for group in surface:
		for item in group:
			if item.tag.endswith("}path"):
				# Scale the entire path so arc flags and sweep directions pass through intact.
				path = re.sub(r"(\.\d)\d+", r"\1", item.attrib["d"])
				body.append('    <path transform="scale(.25)" fill="none" stroke="#294757" '
					f'stroke-width="10.4" d="{path}"/>')
				continue
			if not item.tag.endswith("}circle"):
				raise ValueError(f"Unexpected illustrate primitive {item.tag}")
			x, y, r = (float(item.attrib[k])/4 for k in ("cx", "cy", "r"))
			fill = item.attrib["fill"]
			if fill == "#000":
				if not ink:
					raise ValueError("Expected silhouette ink before surface disks")
				r += .55
				paint = ""
			else:
				if ink:
					body.extend(['  </g>', '  <g id="molecular-surface">'])
					ink = False
				name, level = paints[fill]
				used.add((name, level))
				paint = f' fill="url(#{name}{level})"'
			body.append(f'    <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"{paint}/>')
	if not used:
		raise ValueError("Empty molecular surface")
	defs = [gradient(*key) for key in sorted(used)]
	scale = float(root.findtext("{*}desc").split(" at ")[1].split()[0]) / 4
	return scale, "\n".join(["  <defs>", *defs, "  </defs>", *body, "  </g>"])


def project(
	output: pathlib.Path, code: str, lines: list[str], settings: dict, palette: list[str],
) -> tuple[float, str]:
	"""Keep the rendering inputs and original SVG alongside each simplified projection."""
	pdb = output / f"{code}-selected.pdb"
	records = [s[:6] + f"{i:5d}" + s[11:] for i, s in enumerate(lines, 1)]
	pdb.write_text("\n".join(records) + "\nEND\n")
	config = output / f"{code}.json"
	config.write_text(json.dumps(settings, indent=2) + "\n")
	raw = output / f"{code}-raw.svg"
	subprocess.run(["illustrate", pdb, "--scene", config, "--output", raw], check=True)
	return simplify(raw, palette)


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("structures", type=pathlib.Path, help="Directory of original PDB files")
	parser.add_argument("output", type=pathlib.Path, help="Directory for review copies")
	args = parser.parse_args()
	args.output.mkdir(parents=True, exist_ok=True)
	for code, (key, angles, chains) in VIEWS.items():
		lines, frame = selection(args.structures, code, chains, angles)
		if {s[21] for s in lines if s.startswith("ATOM")} != set(chains):
			raise ValueError(f"Unexpected protein chains for {code}")
		if code in LIGANDS and not any(s.startswith("HETATM") for s in lines):
			raise ValueError(f"Missing {LIGANDS[code]} in {code}")
		settings, palette = scene(code, angles, chains, frame)
		chapter, subject = key.split("/")
		source = pathlib.Path("books/biochem") / chapter / "thumbnails" / f"{subject}.svg"
		# Only replace the gradients immediately preceding the enzyme silhouette.
		# Insets and sector artwork can have their own definitions on either side.
		layers, surface, atoms = source.read_text().partition('  <g id="molecular-surface">')
		background, silhouette, _ = layers.rpartition('  <g id="silhouette"')
		header, marker, _ = background.rpartition("  <defs>")
		_, closing, suffix = atoms.partition("  </g>")
		if not (marker and silhouette and surface and closing):
			raise ValueError(f"Missing molecular surface or gradients in {source}")
		scale, drawing = project(args.output, code, lines, settings, palette)
		camera = f"Orthographic view, illustrate XYZ angles {angles} degrees, "
		camera += f"{scale:.4f} SVG units per angstrom."
		header = re.sub(r"Orthographic view, illustrate XYZ angles .*", camera, header)
		result = header + drawing + suffix
		ET.fromstring(result)
		(args.output / source.name).write_text(result)


if __name__ == "__main__":
	main()
