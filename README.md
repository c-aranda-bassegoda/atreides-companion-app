# atreides-companion-app

Repository for the Atreides Companion app, an in development companion tool that aids the Atreides player keep track of information during their play session of the Dune 2019 boardgame.

See the [glossary](docs/glossary.md) for base-game terms and the information the app records.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.15 (installed automatically by uv from `.python-version`)
- Docker Engine and Docker Compose for the local PostgreSQL database

## Setup

```bash
uv python install
uv sync
cp .env.example .env
docker compose up -d --wait
uv run alembic upgrade head
```

Copy `.env.example` only when first setting up; edit `.env` to configure the local database. Compose and the application use the same `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` and `POSTGRES_PORT` values. `POSTGRES_HOST` is used by the application, and `POSTGRES_TEST_DB` names the separate test database. The example credentials are for local development only. `.env` is ignored by Git; do not commit real credentials.

Compose stores database data in a named volume and exposes PostgreSQL only on localhost. PostgreSQL uses its initialization variables only when the volume is first created: changing the user, password or database name in `.env` later does not change an existing database. Change existing credentials in PostgreSQL as well, or explicitly create a fresh volume only when its data can be discarded.

The API and Alembic read `.env` and environment variables; environment variables take precedence for the same setting. For deployments, set a complete `DATABASE_URL` in the process environment to override the local fields. Use the deployment platform's secret management for credentials. The app can run without `.env` when this URL is provided.

For database-backed tests, create a separate database once:

```bash
docker compose exec db sh -c 'createdb -U "$POSTGRES_USER" "$POSTGRES_TEST_DB"'
```

Apply the migrations to the test database:

```bash
uv run alembic -x database=test upgrade head
```

Tests use the separate database built from `POSTGRES_TEST_DB`, ignoring `DATABASE_URL`. Set `TEST_DATABASE_URL` only to select a different dedicated test database; never point it at a database containing data you want to keep. Keep PostgreSQL running when using the pre-commit hook.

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
