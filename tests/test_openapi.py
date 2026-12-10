from app.main import app


def test_openapi_documents_corrections_and_errors() -> None:
    paths = app.openapi()["paths"]
    for path in (
        "/sessions/{session_id}/notes/{note_id}",
        "/sessions/{session_id}/treachery-observations/{item_id}",
        "/sessions/{session_id}/traitor-observations/{item_id}",
        "/sessions/{session_id}/spice-deck-observations/{item_id}",
    ):
        patch = paths[path]["patch"]
        assert "requestBody" in patch
        assert {"200", "404", "422"} <= set(patch["responses"])


def test_update_schemas_express_omission_without_allowing_null() -> None:
    schemas = app.openapi()["components"]["schemas"]
    note = schemas["NoteUpdate"]
    assert "title" not in note.get("required", [])
    assert note["properties"]["title"]["type"] == "string"
    faction = schemas["FactionUpdate"]
    assert "player_id" not in faction.get("required", [])
    assert faction["properties"]["player_id"]["type"] == "integer"
    card_name = schemas["TreacheryUpdate"]["properties"]["card_name"]
    assert {item["type"] for item in card_name["anyOf"]} == {"string", "null"}


def test_session_detail_describes_nested_participants() -> None:
    schemas = app.openapi()["components"]["schemas"]
    detail = schemas["SessionDetail"]["properties"]
    assert detail["players"]["items"]["$ref"].endswith("/SessionPlayer")
    assert detail["factions"]["items"]["$ref"].endswith("/SessionFaction")
    assert set(schemas["SessionFaction"]["required"]) == {"id", "name", "player_id"}
