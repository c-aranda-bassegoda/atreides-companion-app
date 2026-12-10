from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from ..config import database_url


@lru_cache(maxsize=1)
def get_engine():
    return create_engine(database_url())


def get_db() -> Iterator[Session]:
    with Session(get_engine(), expire_on_commit=False) as db:
        yield db
