# Repository Guidelines

## Project Structure & Module Organization

This is a script-driven workspace for French public-sector job applications.

- `scripts/`: Python CLI tools for scoring offers, managing `candidatures.json`, generating letters/CVs, and creating Gmail drafts.
- `tests/`: pytest tests for the Python scripts. Test files use `test_*.py`.
- `lettres/`: generated Markdown/PDF application documents, named like `2026-05-13-expert-ia-...md`.
- `apps_script/`: Google Apps Script webapp used by `scripts/create_draft.py` to create Gmail drafts with attachments.
- `docs/superpowers/`: specs and implementation plans.
- `profil_linkedin.md`: source profile used by generation scripts.
- `candidatures.json`: local application tracker data.

## Build, Test, and Development Commands

- `python3 -m pytest`: run all Python tests.
- `python3 scripts/manage_candidatures.py list`: print tracked applications as JSON lines.
- `python3 scripts/manage_candidatures.py stats`: summarize applications by status.
- `python3 scripts/score.py --seuil 4 < offres.jsonl`: keyword-score job offers from JSON lines.
- `python3 scripts/generate_letter.py ...`: generate tailored Markdown/PDF letters and CVs. Check the script arguments before use.
- `python3 scripts/create_draft.py --to user@example.fr --subject "Test" --body "Hello" --attach lettres/file.pdf`: create a Gmail draft through the Apps Script bridge.

There is no central `requirements.txt`; use the existing virtual environment, or install imports required by the script (`pytest`, `markdown`, `weasyprint`, etc.).

## Coding Style & Naming Conventions

Use Python 3 with 4-space indentation. Keep CLI scripts executable with `#!/usr/bin/env python3`. Prefer small pure functions for testable logic, with `main()` reserved for argument parsing and I/O. Repository text and prompts intentionally avoid em dashes; preserve that convention in generated content and tests.

Name new scripts by action and domain, for example `manage_candidatures.py` or `score_agent.py`. Generated files should keep the `YYYY-MM-DD-slug` pattern.

## Testing Guidelines

Tests use pytest and live in `tests/` as `test_<script_or_feature>.py`. Mock external calls such as Claude CLI, network requests, or Apps Script endpoints. Add tests for parsing, scoring, file naming, and failure paths when changing script behavior. Run `python3 -m pytest` before committing.

## Commit & Pull Request Guidelines

Git history uses short Conventional Commit-style prefixes, especially `feat:`, `fix:`, and `docs:`. Keep commit subjects imperative and scoped, for example `fix: remove em-dash from prompt template`.

Pull requests should include a description, commands run, generated files added under `lettres/`, and configuration changes such as required `.env` keys. Include screenshots only for user-visible document or Apps Script workflow changes.

## Security & Configuration Tips

Do not commit `.env`, credentials, Gmail draft URLs, or local browser/session artifacts. Keep `APPS_SCRIPT_DRAFT_URL` in `.env` and follow `apps_script/README.md` when redeploying `CreateDraft.gs`.
