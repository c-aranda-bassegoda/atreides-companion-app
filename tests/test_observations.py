import asyncio

import httpx

from app.main import app


def test_observations_and_holdings() -> None:
    async def check() -> None:
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
            a = (await client.post("/sessions", json={"name": "one"})).json()["id"]
            b = (await client.post("/sessions", json={"name": "two"})).json()["id"]
            root = f"/sessions/{a}"
            try:
                player = (await client.post(root + "/players", json={"name": "Vladimir"})).json()["id"]
                faction = (await client.post(root + "/factions", json={"name": "harkonnen", "player_id": player})).json()["id"]
                treachery = root + "/treachery-observations"
                response = await client.post(treachery, json={"faction_id": faction, "confidence": "unknown", "status": "held"})
                assert response.status_code == 201
                card = response.json()
                assert card["card_name"] is None
                changed = await client.patch(f"{treachery}/{card['id']}", json={"card_name": "Lasgun", "confidence": "known"})
                assert changed.json()["card_name"] == "Lasgun"
                assert (await client.get(f"/sessions/{b}/treachery-observations/{card['id']}")).status_code == 404
                assert (await client.post(f"/sessions/{b}/treachery-observations", json={"faction_id": faction, "confidence": "unknown", "status": "held"})).status_code == 404
                assert len((await client.get(treachery)).json()) == 1
                traitors = root + "/traitor-observations"
                traitor = (await client.post(traitors, json={"faction_id": faction, "leader_name": "Piter", "confidence": "suspected"})).json()
                assert (await client.patch(f"{traitors}/{traitor['id']}", json={"leader_name": "Feyd"})).json()["leader_name"] == "Feyd"
                assert (await client.get(f"{traitors}/{traitor['id']}")).status_code == 200
                assert (await client.delete(f"{traitors}/{traitor['id']}")).status_code == 204
                spice = root + "/spice-deck-observations"
                first = (await client.post(spice, json={"card_name": "Carthag", "position": 2, "status": "next"})).json()
                assert (await client.post(spice, json={"card_name": "Worm", "position": 1, "status": "revealed"})).status_code == 201
                assert (await client.post(spice, json={"card_name": "Worm", "position": 3, "status": "next"})).status_code == 409
                assert (await client.post(spice, json={"card_name": "Worm", "position": 2, "status": "unknown"})).status_code == 409
                assert [x["position"] for x in (await client.get(spice)).json()] == [1, 2]
                assert (await client.patch(f"{spice}/{first['id']}", json={"card_name": "Arrakeen", "status": "unknown"})).json()["status"] == "unknown"
                assert (await client.get(f"{spice}/{first['id']}")).json()["card_name"] == "Arrakeen"
                holding = f"{root}/spice-holdings/{faction}"
                assert (await client.put(holding, json={"amount": 0})).json()["amount"] == 0
                assert (await client.put(holding, json={"amount": None})).json()["amount"] is None
                assert (await client.put(holding, json={"amount": -1})).status_code == 422
                assert (await client.get(holding)).json()["amount"] is None
                assert (await client.get(f"/sessions/{b}/spice-holdings/{faction}")).status_code == 404
            finally:
                await client.delete(f"/sessions/{a}")
                await client.delete(f"/sessions/{b}")

    asyncio.run(check())
