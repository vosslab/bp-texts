#!/usr/bin/env python3
"""Package the browser distribution from verified local Jmol and jQuery inputs."""

# Standard Library
import argparse
import hashlib
import io
import pathlib
import zipfile

VERSION = "16.5.11"
BINARY_SHA256 = "7ef5187a6ca935855327d90ec3a52a8a17d34f7f889fdf3d720b7b9245bdef84"
JQUERY_LICENSE_SHA256 = "d4db9ebe6f29f5168eac45ad713f055623ac5d0dcd5ba92da23d650ae012020d"
NOTICE = f"""JSmol {VERSION}, part of Jmol
https://jmol.sourceforge.net/download/
https://sourceforge.net/projects/jmol/files/Jmol/Version%2016.5/Jmol-{VERSION}/
https://sourceforge.net/p/jmol/code/HEAD/tree/

This site uses the unmodified HTML5 loader and JavaScript modules from
Jmol-{VERSION}-binary.zip, including the bundled jQuery 3.7.1.
The readable loader is in js/JSmol.full.js. See the Jmol project for
the matching distribution and complete sources.

Jmol copyright and license
"""


#============================================
def read_verified(path: pathlib.Path, expected: str) -> bytes:
	"""Avoid mixing release versions or accepting incomplete downloads."""
	data = path.read_bytes()
	if hashlib.sha256(data).hexdigest() != expected:
		raise ValueError(f"Unexpected SHA-256 for {path}")
	return data


#============================================
def main() -> None:
	"""Keep one deterministic archive of browser files and accompanying notices."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("binary", type=pathlib.Path, help="Jmol binary release ZIP")
	parser.add_argument("jquery_license", type=pathlib.Path, help="jQuery 3.7.1 LICENSE.txt")
	args = parser.parse_args()
	binary = read_verified(args.binary, BINARY_SHA256)
	jquery = read_verified(args.jquery_license, JQUERY_LICENSE_SHA256)
	with zipfile.ZipFile(io.BytesIO(binary)) as release:
		base = f"jmol-{VERSION}/"
		jsmol = release.read(base + "jsmol.zip")
		notice = NOTICE.encode() + release.read(base + "COPYRIGHT.txt") + release.read(base + "LICENSE.txt")
		notice += b"\n\njQuery 3.7.1 license\n" + jquery

	output = pathlib.Path(__file__).resolve().parent / "vendor" / f"jsmol-{VERSION}.zip"
	output.parent.mkdir(exist_ok=True)
	with zipfile.ZipFile(io.BytesIO(jsmol)) as library, zipfile.ZipFile(output, "w") as archive:
		names = {"JSmol.min.js", "js/JSmol.full.js"}
		names.update(p[6:] for p in library.namelist() if p.startswith("jsmol/j2s/") and p.endswith(".js"))
		for name in sorted(names):
			archive.writestr(zipfile.ZipInfo(name), library.read("jsmol/" + name), zipfile.ZIP_DEFLATED)
		archive.writestr(zipfile.ZipInfo("NOTICE.txt"), notice, zipfile.ZIP_DEFLATED)
	print(f"Packaged {len(names)} JavaScript files and notices in {output}")


#============================================
if __name__ == "__main__":
	main()
