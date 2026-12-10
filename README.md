# atreides-companion-app

Companion API for the Atreides player in the 2019 Dune board game.

See the [glossary](docs/glossary.md) for base-game terms and the information the app records.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.15 (installed automatically by uv from `.python-version`)
- Docker Engine and Docker Compose for the local PostgreSQL database

## Setup

Configure `.env` using `.env.example`, then run:

```bash
uv python install
uv sync
docker compose up -d --wait
uv run alembic upgrade head
```

PostgreSQL persists data in a Docker volume. Changing initialization settings in `.env` does not update an existing database. Environment variables override `.env`; `DATABASE_URL` overrides the individual connection settings.

Create and migrate the test database once:

```bash
docker compose exec db sh -c 'createdb -U "$POSTGRES_USER" "$POSTGRES_TEST_DB"'
uv run alembic -x database=test upgrade head
```

Tests use `POSTGRES_TEST_DB` or the `TEST_DATABASE_URL` override. PostgreSQL must be running for tests and the pre-commit hook.

### Enable the pre-commit hook

```bash
uv run pre-commit install
```

If the previous `.githooks` setup was enabled, first run `git config --local --unset core.hooksPath`.

Run all hooks manually with `uv run pre-commit run --all-files`.

## Run

```bash
uv run fastapi dev
```

API documentation: http://127.0.0.1:8000/docs

## Checks

```bash
uv run ruff check .
uv run ty check
uv run pytest --cov=app --cov-report=term-missing --cov-fail-under=80.01
```
