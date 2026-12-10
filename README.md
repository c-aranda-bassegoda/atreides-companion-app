# atreides-companion-app

Repository for the Atreides Companion app, an in development companion tool that aids the Atreides player keep track of information during their play session of the Dune 2019 boardgame.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.15 (installed automatically by uv from `.python-version`)
- Docker Engine and Docker Compose for the local PostgreSQL database

## Setup

```bash
uv python install
uv sync
docker compose up -d --wait
uv run alembic upgrade head
```

Compose stores database data in a named volume and exposes PostgreSQL only on localhost. The default local connection is `postgresql+psycopg://atreides:atreides@localhost:5432/atreides`; set `DATABASE_URL` to use another database. These credentials are for local development only.

For database-backed tests, create a separate database once:

```bash
docker compose exec db createdb -U atreides atreides_test
```

Set `DATABASE_URL=postgresql+psycopg://atreides:atreides@localhost:5432/atreides_test` when running database tests or migrations for that test database. Never point tests at a database containing data you want to keep.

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

The API is intended for local use without authentication; do not expose it to the network. Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Checks

```bash
uv run ruff check .
uv run ty check
uv run pytest --cov=app --cov-report=term-missing --cov-fail-under=80.01
```
