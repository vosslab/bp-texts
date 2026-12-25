#!/usr/bin/env bash
# Build the BP Texts site for GitHub Pages.

set -eo pipefail
cd "$(git rev-parse --show-toplevel)"

source source_me.sh
python3 -m mkdocs build --site-dir dist
touch dist/.nojekyll

echo "Built dist/ for GitHub Pages."
