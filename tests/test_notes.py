import asyncio

import httpx
import pytest

from app.main import app

pytestmark = pytest.mark.usefixtures("db_connection")


def test_note_lifecycle_and_session_isolation() -> None:
    async def check() -> None:
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            a = (await client.post("/sessions", json={"name": "first"})).json()["id"]
            b = (await client.post("/sessions", json={"name": "second"})).json()["id"]
            try:
                root = f"/sessions/{a}/notes"
                created = await client.post(
                    root, json={"title": "Plan", "content": "original"}
                )
                assert created.status_code == 201
                note = created.json()
                assert (
                    await client.patch(
                        f"{root}/{note['id']}", json={"content": "corrected"}
                    )
                ).json()["content"] == "corrected"
                assert (await client.get(f"{root}/{note['id']}")).json()[
                    "title"
                ] == "Plan"
                assert len((await client.get(root)).json()) == 1
                assert (
                    await client.get(f"/sessions/{b}/notes/{note['id']}")
                ).status_code == 404
                assert (
                    await client.patch(
                        f"/sessions/{b}/notes/{note['id']}", json={"title": "wrong"}
                    )
                ).status_code == 404
                assert (
                    await client.patch(f"{root}/{note['id']}", json={"title": None})
                ).status_code == 422
                assert (await client.delete(f"{root}/{note['id']}")).status_code == 204
            finally:
                await client.delete(f"/sessions/{a}")
                await client.delete(f"/sessions/{b}")

    asyncio.run(check())
