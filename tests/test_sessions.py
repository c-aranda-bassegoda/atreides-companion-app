import asyncio

import httpx
import pytest

from app.main import app

pytestmark = pytest.mark.usefixtures("db_connection")


def test_session_lifecycle_and_isolation() -> None:
    async def check() -> None:
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            first = (await client.post("/sessions", json={"name": "first game"})).json()
            second = (
                await client.post("/sessions", json={"name": "second game"})
            ).json()
            try:
                assert (await client.get(f"/sessions/{first['id']}")).json()[
                    "name"
                ] == "first game"
                assert (
                    await client.patch(
                        f"/sessions/{first['id']}", json={"name": "corrected"}
                    )
                ).json()["name"] == "corrected"
                ids = {item["id"] for item in (await client.get("/sessions")).json()}
                assert {first["id"], second["id"]} <= ids
                assert (
                    await client.delete(f"/sessions/{first['id']}")
                ).status_code == 204
                assert (await client.get(f"/sessions/{first['id']}")).status_code == 404
                assert (
                    await client.get(f"/sessions/{second['id']}")
                ).status_code == 200
            finally:
                await client.delete(f"/sessions/{first['id']}")
                await client.delete(f"/sessions/{second['id']}")

    asyncio.run(check())


def test_players_and_factions() -> None:
    async def check() -> None:
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            session = (
                await client.post("/sessions", json={"name": "participant game"})
            ).json()
            root = f"/sessions/{session['id']}"
            try:
                player = (
                    await client.post(f"{root}/players", json={"name": "Paul"})
                ).json()
                atreides = (
                    await client.post(
                        f"{root}/factions",
                        json={"name": "atreides", "player_id": player["id"]},
                    )
                ).json()
                assert (
                    await client.post(
                        f"{root}/factions",
                        json={"name": "fremen", "player_id": player["id"]},
                    )
                ).status_code == 201
                assert (
                    await client.post(
                        f"{root}/factions",
                        json={"name": "atreides", "player_id": player["id"]},
                    )
                ).status_code == 409
                assert len((await client.get(root)).json()["factions"]) == 2
                assert (
                    await client.patch(
                        f"{root}/factions/{atreides['id']}", json={"name": "emperor"}
                    )
                ).json()["player_id"] == player["id"]
                assert (
                    await client.patch(
                        f"{root}/factions/{atreides['id']}", json={"player_id": None}
                    )
                ).status_code == 422
                assert (
                    await client.delete(f"{root}/players/{player['id']}")
                ).status_code == 409
                assert (
                    await client.post(
                        f"{root}/treachery-observations",
                        json={
                            "faction_id": atreides["id"],
                            "confidence": "unknown",
                            "status": "held",
                        },
                    )
                ).status_code == 201
                assert (
                    await client.delete(f"{root}/factions/{atreides['id']}")
                ).status_code == 409
                assert (await client.delete(root)).status_code == 204
            finally:
                await client.delete(root)

    asyncio.run(check())
