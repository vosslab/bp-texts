#!/usr/bin/env bash
# Build the MkDocs Material site into dist/ for local preview and GitHub Pages.
# Keep site generation here and run strict validation locally before pushing.
set -e

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"
source source_me.sh && python3 -m mkdocs build --site-dir dist
