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

## Run

```bash
uv run fastapi dev
```

## Checks

```bash
uv run ruff check .
uv run ty check
```
