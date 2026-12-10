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
