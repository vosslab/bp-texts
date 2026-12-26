#!/usr/bin/env python3
"""Render molecular views for the binding, signaling and transport lessons."""

import argparse
import pathlib
import re

import defusedxml.ElementTree as ET

import render_enzyme_thumbnails as surfaces

# Subject, illustrate XYZ camera, SVG units per angstrom, painted chains.
VIEWS = {
	"1ATP": ("affinity_chromatography", [28, 66, 90], 9.35, {}),
	"2AVI": ("reversible_ligand_binding", [29.2553, -72.8347, -1.1149], 13, {"A": "sky", "B": "sky"}),
	"4XBL": ("lectin_glycan_recognition", [156.0276, 74.7357, 27.437], 7.2, {"A": "slate", "C": "gold"}),
	"3LUT": ("ion_channel", [0, 90, -45], 2.22, {"B": "cyan", "D": "cyan", "K": "gold"}),
	"1PV7": ("active_transport_pump", [-99.2904, -84.2738, 21.3967], 2.18,
		{"A": "teal", "B": "slate", "E": "gold"}),
	"1IVO": ("signal_reception", [75, 20, 90], None, {"A": "marine", "C": "orange"}),
	"1A52": ("nuclear_hormone_receptor", [59.1189, -16.6395, -71.6342], 11.5, {"A": "pearl"}),
	"3SN6": ("g_protein_coupled_receptor", [0, 90, 100], 1.08,
		{"A": "copper", "B": "cyan", "G": "rose", "R": "teal"}),
}


def copy_atom(line: str, chain: str, x: float, y: float, z: float) -> str:
	"""Assign a display chain and optional symmetry-related coordinates."""
	return line[:21] + chain + line[22:30] + f"{x:8.3f}{y:8.3f}{z:8.3f}" + line[54:]


def pore(atoms: list[str], hetero: list[str]) -> tuple[list[str], list[str]]:
	"""Keep two opposite Kv1.2 pore domains, with the axial ion sites only once."""
	protein = []
	for line in atoms:
		if line[21] == "B" and 323 <= int(line[22:26]) <= 410:
			x, y, z = surfaces.xyz(line)
			protein.extend([line, copy_atom(line, "D", 227.21-x, 227.21-y, z)])
	sites = [copy_atom(s, "K", *surfaces.xyz(s)) for s in hetero
		if s[17:22] == "  K B" and int(s[22:26]) in (500, 502, 504, 505)]
	return protein, sites


def partners(code: str, lines: list[str]) -> tuple[list[str], list[str]]:
	"""Use author chain and residue numbers from the individual coordinate records."""
	atoms = [s for s in lines if s.startswith("ATOM  ") and s[16] in " A"]
	hetero = [s for s in lines if s.startswith("HETATM") and s[16] in " A"]
	if code == "1ATP":
		return [], [s for s in hetero if s[17:26] == "ATP E 355"]
	if code == "3LUT":
		return pore(atoms, hetero)
	if code == "3SN6":
		protein = [s for s in atoms if s[21] in "ABG" or (s[21] == "R" and 30 <= int(s[22:26]) <= 341)]
		return protein, []
	if code == "1IVO":
		return [s for s in atoms if s[21] in "AC"], []
	protein = [s for s in atoms if s[21] == "A"]
	if code == "1A52":
		return protein, [s for s in hetero if s[17:26] == "EST A   1"]
	if code == "2AVI":
		# Assembly 1 also contributes a neighboring chain to the pocket.
		protein = [s for s in atoms if s[21] in "AB"]
		for line in protein.copy():
			x, y, z = surfaces.xyz(line)
			protein.append(copy_atom(line, line[21], -x, 80.37-y, z))
		return protein, [s for s in hetero if s[17:26] == "BTN A 150"]
	if code == "4XBL":
		protein.extend(s for s in hetero if s[21] == "A" and s[17:20] in ("CME", "CSO"))
		return protein, [s for s in hetero if s[21] == "C" and s[17:20] in ("NAG", "GAL")]
	if code == "1PV7":
		# Label the two bundles separately for coloring, retaining chain A positions.
		protein = [s[:21] + "B" + s[22:] if int(s[22:26]) > 205 else s for s in protein]
		return protein, [s for s in hetero if s[21] == "E" and s[17:20] in ("YIO", "GAL")]
	raise ValueError(code)


def camera(code: str, angles: list[float], protein: list[str], ligand: list[str]) -> list[float] | None:
	"""Center the frame on the biological feature and set an explicit section depth."""
	if code == "3SN6":
		return [28, 26, 40]
	if code == "3LUT":
		return surfaces.rotate([113.605, 113.605, -86], angles)
	if code == "1IVO":
		return None
	center = surfaces.rotate(surfaces.centroid(ligand), angles)
	if code == "1ATP":
		center[0] += 2.05
	if code == "4XBL":
		center[0] -= .25
	if code in ("2AVI", "1A52", "1PV7"):
		# Leave the rear wall visible behind the ligand, or section both LacY bundles.
		low, high = (-6, 6) if code == "1PV7" else (-30, -.7)
		protein[:] = [s for s in protein if
			low <= surfaces.rotate(surfaces.xyz(s), angles)[2] - center[2] <= high]
	return center


def sticks(
	lines: list[str], ligand: list[str], angles: list[float], center: list[float], scale: float,
) -> str:
	"""Project the deposited ligand atoms and their CONECT records into the same view."""
	points = {}
	for line in ligand:
		y, x, z = surfaces.rotate(surfaces.xyz(line), angles)
		position = f"{80+(x-center[1])*scale:.1f} {80+(y-center[0])*scale:.1f}"
		points[int(line[6:11])] = (position, z, line[76:78].strip())
	bonds = set()
	for line in lines:
		if line.startswith("CONECT"):
			a, *neighbors = map(int, line[6:].split())
			if a in points:
				for b in neighbors:
					if b in points:
						bonds.add(tuple(sorted((a, b))))
	if not points or set(points) != {i for pair in bonds for i in pair}:
		raise ValueError("Missing ligand connectivity")
	edges = " ".join(f"M{points[a][0]} L{points[b][0]}" for a, b in sorted(bonds))
	parts = []
	if ligand[0][17:20] == "ATP":
		oxygen, = [s for s in ligand if s[12:16].strip() == "O2'"]
		end = points[int(oxygen[6:11])][0]
		parts.append(f'  <path id="spacer" d="M79 130 L69 117 L{end}" stroke="#365f67" '
			'stroke-width="5" stroke-linejoin="round" fill="none"/>')
	parts.append('  <g id="ligand" stroke-linecap="round" fill="none">')
	for width, color in [(8.5, "#f8fafc"), (6.5, "#432c2c"), (3.6, "#da7723")]:
		parts.append(f'    <path d="{edges}" stroke="{color}" stroke-width="{width}"/>')
	colors = {"N": "#366497", "O": "#be4b36", "S": "#f6bf44", "P": "#ed8828"}
	for position, _, element in sorted(points.values(), key=lambda p: p[1]):
		if element == "C":
			continue
		x, y = position.split()
		r = 5 if element in "SP" else 4
		parts.append(f'    <circle cx="{x}" cy="{y}" r="{r}" fill="{colors[element]}" '
			'stroke="#372e38" stroke-width="1.35"/>')
	return "\n".join(parts + ["  </g>"])


def membrane(y: int, height: int, left: int, right: int, count: tuple[int, int]) -> str:
	"""Two strips of bilayer stop inside the flanking protein, leaving the cavity clear."""
	length = height/2 - 4
	parts = ['  <defs>', '    <g id="lipid">',
		f'      <path d="M-1.5 2l-1 {length/2} 1 {length/2} M1.5 2l1 {length/2} -1 {length/2}" '
		'fill="none" stroke="#b79e79" stroke-width="1.3"/>',
		'      <circle r="3.6" fill="#b0d4d0" stroke="#688d95" stroke-width="1"/>',
		'    </g>', '  </defs>', '  <g id="bilayer">']
	for start, end, number in [(6, left, count[0]), (right, 154, count[1])]:
		parts.append(f'    <rect x="{start}" y="{y}" width="{end-start}" height="{height}" fill="#f3e4c6"/>')
		for i in range(number):
			x = start + (i+.5)*(end-start)/number
			for axis, rotation in [(y, 0), (y+height, 180)]:
				parts.append(f'    <use href="#lipid" transform="translate({x:.1f} {axis}) rotate({rotation})"/>')
	return "\n".join(parts + ["  </g>"])


BACKGROUNDS = {
	"3SN6": (31, 36, 61, 95, (7, 8)),
	"3LUT": (42, 79, 47, 113, (5, 5)),
	"1PV7": (40, 77, 44, 114, (5, 5)),
}


def draw(code: str, lines: list[str], output: pathlib.Path) -> tuple[str, list[float], float, str]:
	"""Combine the section, projected partners and schematic layers for a single view."""
	subject, angles, scale, chains = VIEWS[code]
	protein, ligand = partners(code, lines)
	if code not in ("3SN6", "1IVO") and not ligand:
		raise ValueError(f"Missing ligand or ion for {code}")
	if chains and {s[21] for s in protein + ligand} != set(chains):
		raise ValueError(f"Unexpected binding partners in {code}")
	center = camera(code, angles, protein, ligand)
	frame = {"margin": 34}
	if scale:
		frame = {"scale": 4*scale, "center": [center[0], center[1], center[2]+100]}
	surface = ""
	if protein:
		records = protein if code in ("2AVI", "1A52") else protein + ligand
		settings, palette = surfaces.scene(code, angles, chains, frame)
		if code in ("3SN6", "1IVO"):
			records = surfaces.residue_centers(records)
			for rule in settings["atom_rules"]:
				rule["radius"] = 3.06
		if code == "4XBL":
			color = [v / 255 for v in bytes.fromhex(surfaces.PALETTE["copper"])]
			settings["atom_rules"].insert(0, {
				"selector": {"residue_name": "NAG"}, "color": color, "radius": 1.68})
			palette.append("copper")
		scale, surface = surfaces.project(output, code, records, settings, palette)
	if code in ("1ATP", "2AVI", "1A52"):
		surface = "\n".join(filter(None, [surface, sticks(lines, ligand, angles, center, scale)]))
	if code in BACKGROUNDS:
		surface = membrane(*BACKGROUNDS[code]) + "\n" + surface
	return subject, angles, scale, surface


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("structures", type=pathlib.Path, help="Directory of original PDB files")
	parser.add_argument("output", type=pathlib.Path, help="Directory for review copies")
	args = parser.parse_args()
	args.output.mkdir(parents=True, exist_ok=True)
	for code in VIEWS:
		lines = (args.structures / f"{code}.pdb").read_text().splitlines()
		if lines[0][62:66] != code:
			raise ValueError(f"Check the PDB identifier in {code}.pdb")
		subject, angles, scale, drawing = draw(code, lines, args.output)
		source, = pathlib.Path("books/biochem").glob(f"ch*/thumbnails/{subject}.svg")
		# Preserve editorial notes, accessibility text and the hand-drawn resin support.
		header, marker, _ = source.read_text().partition("  <!-- Projection -->")
		if not marker:
			raise ValueError(f"Missing projection marker in {source}")
		view = f"Orthographic view, illustrate XYZ angles {angles} degrees, {scale:.4f} SVG units per angstrom."
		header = re.sub(r"Orthographic view, illustrate XYZ angles .*", view, header)
		result = header + marker + "\n" + drawing + "\n</svg>\n"
		ET.fromstring(result)
		(args.output / source.name).write_text(result)


if __name__ == "__main__":
	main()
