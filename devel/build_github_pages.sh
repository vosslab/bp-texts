#!/usr/bin/env bash
# Build the MkDocs Material site into dist/ for local preview and GitHub Pages.
set -euo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd -- "${script_dir}/.." && pwd)"
cd "${repo_root}"

source source_me.sh
python3 -m mkdocs build --site-dir dist
touch dist/.nojekyll

echo "Built dist/ for GitHub Pages."
