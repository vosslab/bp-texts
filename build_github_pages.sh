#!/usr/bin/env bash
# Build the BP Texts site for GitHub Pages.

set -eo pipefail
cd "$(git rev-parse --show-toplevel)"

source source_me.sh
set -u
python3 -m mkdocs build --strict --site-dir dist
touch dist/.nojekyll

test -f dist/index.html
test -s dist/biochemistry/index.html
test -s dist/biochemistry/text/index.html
test -s dist/biochemistry/ph/index.html
test -f dist/credits/index.html
test -f dist/main.js
test -f dist/reading.css

echo "Built dist/ (GitHub Pages-ready)."
