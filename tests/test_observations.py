import pytest

pytestmark = pytest.mark.anyio


async def test_treachery_observations_are_correctable_and_isolated(client, game):
    root, faction = game
    other = (await client.post("/sessions", json={"name": "other"})).json()["id"]
    path = root + "/treachery-observations"
    response = await client.post(
        path, json={"faction_id": faction, "confidence": "unknown", "status": "held"}
    )
    assert response.status_code == 201
    card = response.json()
    assert card["card_name"] is None
    changed = await client.patch(
        f"{path}/{card['id']}", json={"card_name": "Lasgun", "confidence": "known"}
    )
    assert changed.json()["card_name"] == "Lasgun"
    assert (
        await client.patch(f"{path}/{card['id']}", json={"card_name": None})
    ).json()["card_name"] is None
    assert (
        await client.patch(f"{path}/{card['id']}", json={"confidence": None})
    ).status_code == 422
    assert (
        await client.get(f"/sessions/{other}/treachery-observations/{card['id']}")
    ).status_code == 404
    assert (
        await client.post(
            f"/sessions/{other}/treachery-observations",
            json={"faction_id": faction, "confidence": "unknown", "status": "held"},
        )
    ).status_code == 404
    assert len((await client.get(path)).json()) == 1


async def test_traitor_observation_can_be_corrected_and_deleted(client, game):
    root, faction = game
    path = root + "/traitor-observations"
    item = (
        await client.post(
            path,
            json={
                "faction_id": faction,
                "leader_name": "Piter",
                "confidence": "suspected",
            },
        )
    ).json()
    assert (
        await client.patch(f"{path}/{item['id']}", json={"leader_name": "Feyd"})
    ).json()["leader_name"] == "Feyd"
    assert (await client.get(f"{path}/{item['id']}")).status_code == 200
    assert (await client.delete(f"{path}/{item['id']}")).status_code == 204


async def test_spice_deck_observations_order_conflicts_and_corrections(client, game):
    root, _ = game
    path = root + "/spice-deck-observations"
    first = (
        await client.post(
            path, json={"card_name": "Carthag", "position": 2, "status": "next"}
        )
    ).json()
    assert (
        await client.post(
            path, json={"card_name": "Worm", "position": 1, "status": "revealed"}
        )
    ).status_code == 201
    assert (
        await client.post(
            path, json={"card_name": "Worm", "position": 3, "status": "next"}
        )
    ).status_code == 409
    assert (
        await client.post(
            path, json={"card_name": "Worm", "position": 2, "status": "unknown"}
        )
    ).status_code == 409
    assert [x["position"] for x in (await client.get(path)).json()] == [1, 2]
    assert (
        await client.patch(
            f"{path}/{first['id']}", json={"card_name": "Arrakeen", "status": "unknown"}
        )
    ).json()["status"] == "unknown"
    assert (await client.get(f"{path}/{first['id']}")).json()["card_name"] == "Arrakeen"


async def test_spice_holdings_accept_zero_and_unknown(client, game):
    root, faction = game
    other = (await client.post("/sessions", json={"name": "other"})).json()["id"]
    path = f"{root}/spice-holdings/{faction}"
    assert (await client.put(path, json={"amount": 0})).json()["amount"] == 0
    assert (await client.put(path, json={"amount": None})).json()["amount"] is None
    assert (await client.put(path, json={"amount": -1})).status_code == 422
    assert (await client.get(path)).json()["amount"] is None
    assert (
        await client.get(f"/sessions/{other}/spice-holdings/{faction}")
    ).status_code == 404
