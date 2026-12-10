import os
from collections.abc import Mapping
from pathlib import Path

from dotenv import dotenv_values
from sqlalchemy.engine import URL, make_url


def database_url(
    *, testing: bool = False, environ: Mapping[str, str] | None = None, env_file: str | Path = ".env"
) -> URL:
    """Resolve database configuration without exposing passwords in logs."""
    values = {key: value for key, value in dotenv_values(env_file).items() if value is not None}
    values.update(os.environ if environ is None else environ)
    override = values.get("TEST_DATABASE_URL" if testing else "DATABASE_URL")
    if override:
        return make_url(override)

    database_key = "POSTGRES_TEST_DB" if testing else "POSTGRES_DB"
    required = ("POSTGRES_USER", "POSTGRES_PASSWORD", database_key, "POSTGRES_HOST", "POSTGRES_PORT")
    missing = [key for key in required if not values.get(key)]
    if missing:
        raise ValueError(f"Missing database settings: {', '.join(missing)}")
    return URL.create(
        "postgresql+psycopg",
        username=values["POSTGRES_USER"],
        password=values["POSTGRES_PASSWORD"],
        host=values["POSTGRES_HOST"],
        port=int(values["POSTGRES_PORT"]),
        database=values[database_key],
    )
