import os

from app.config import database_url

# Ignore DATABASE_URL so a development or deployment URL cannot select the test database.
os.environ["DATABASE_URL"] = database_url(testing=True).render_as_string(hide_password=False)
