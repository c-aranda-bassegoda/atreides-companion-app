# atreides-companion-app

Repository for the Atreides Companion app, an in development companion tool that aids the Atreides player keep track of information during their play session of the Dune 2019 boardgame.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.15 (installed automatically by uv from `.python-version`)

## Setup

```bash
uv python install
uv sync
```

### Enable the pre-commit hook

After setup, run this once in your local clone:

```bash
git config --local core.hooksPath .githooks
```

The hook runs Ruff, ty and the pytest coverage check before each commit. It checks the current working tree, including unstaged changes, and blocks the commit if a check fails. Ensure `uv` is available on your `PATH` when committing. This setting replaces any existing `core.hooksPath` for this clone.

## Run

```bash
uv run fastapi dev
```

## Checks

```bash
uv run ruff check .
uv run ty check
uv run pytest --cov=app --cov-report=term-missing --cov-fail-under=80.01
```
