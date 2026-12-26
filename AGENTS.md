## Repository guidance

- `docs/REPO_STYLE.md`
- `docs/PYTHON_STYLE.md`
- `docs/MARKDOWN_STYLE.md`
- `docs/PYTEST_STYLE.md`
- `docs/CHANGELOG.md`
- Record edits in `docs/CHANGELOG.md`.
- Textbook editing uses `docs/HUMAN_GUIDANCE.md`, `docs/DESIGN_DECISIONS.md`, and `docs/FILE_FORMATS.md`.
- Git and staging are ALWAYS out of scope, including indirect calls. Ordinary pytest discovery invokes Git.

## Python

- Run Python with `source source_me.sh && python3`.

## GitHub Pages

- Follow `docs/HUMAN_GUIDANCE.md` for Pages work.
- Keep `deploy-pages.yml` at the repository root as the inactive seed. Agents edit only that root copy. The owner manually installs it at `.github/workflows/deploy-pages.yml`.
- Run release gates locally before pushing. After installation, GitHub Actions builds and publishes on pushes to `main`.
- Finish UI reviews with three compression passes in [docs/HUMAN_GUIDANCE.md](docs/HUMAN_GUIDANCE.md#final-compression-pass).
