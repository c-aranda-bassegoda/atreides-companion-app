import pytest

from app.config import database_url


def test_env_file_and_process_overrides(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "POSTGRES_USER=local\nPOSTGRES_PASSWORD=localpass\nPOSTGRES_DB=app\n"
        "POSTGRES_TEST_DB=app_test\nPOSTGRES_HOST=localhost\nPOSTGRES_PORT=5432\n"
    )
    url = database_url(env_file=env_file, environ={"POSTGRES_PASSWORD": "p@ss:/word"})
    assert url.database == "app"
    assert url.password == "p@ss:/word"
    assert "%40" in url.render_as_string(hide_password=False)
    assert (
        database_url(testing=True, env_file=env_file, environ={}).database == "app_test"
    )


def test_explicit_url_overrides_and_test_isolation(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "POSTGRES_USER=local\nPOSTGRES_PASSWORD=localpass\nPOSTGRES_DB=app\n"
        "POSTGRES_TEST_DB=app_test\nPOSTGRES_HOST=localhost\nPOSTGRES_PORT=5432\n"
        "DATABASE_URL=postgresql+psycopg://user:pass@remote/app\n"
    )
    assert (
        database_url(
            env_file=env_file,
            environ={"DATABASE_URL": "postgresql+psycopg://u:p@other/override"},
        ).database
        == "override"
    )
    assert (
        database_url(testing=True, env_file=env_file, environ={}).database == "app_test"
    )
    assert (
        database_url(
            testing=True,
            env_file=env_file,
            environ={
                "TEST_DATABASE_URL": "postgresql+psycopg://u:p@other/test_override"
            },
        ).database
        == "test_override"
    )


def test_missing_configuration_reports_missing_fields(tmp_path):
    with pytest.raises(ValueError, match="POSTGRES_USER"):
        database_url(env_file=tmp_path / "missing.env", environ={})
