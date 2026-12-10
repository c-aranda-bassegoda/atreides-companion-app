import httpx
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.config import database_url
from app.db.session import get_db
from app.main import app


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture
def db_connection():
    engine = create_engine(database_url(testing=True))
    with engine.connect() as connection:
        transaction = connection.begin()

        def override_db():
            with Session(
                bind=connection,
                expire_on_commit=False,
                join_transaction_mode="create_savepoint",
            ) as db:
                yield db

        app.dependency_overrides[get_db] = override_db
        try:
            yield connection
        finally:
            app.dependency_overrides.pop(get_db, None)
            transaction.rollback()
    engine.dispose()


@pytest.fixture
async def client(db_connection):
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        yield client


@pytest.fixture
async def game(client):
    session_id = (await client.post("/sessions", json={"name": "test game"})).json()[
        "id"
    ]
    root = f"/sessions/{session_id}"
    player_id = (
        await client.post(root + "/players", json={"name": "Vladimir"})
    ).json()["id"]
    faction_id = (
        await client.post(
            root + "/factions", json={"name": "harkonnen", "player_id": player_id}
        )
    ).json()["id"]
    return root, faction_id
