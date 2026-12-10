import os

# Tests use a dedicated database unless a test database is explicitly configured.
os.environ.setdefault(
    "DATABASE_URL", "postgresql+psycopg://atreides:atreides@localhost:5432/atreides_test"
)
