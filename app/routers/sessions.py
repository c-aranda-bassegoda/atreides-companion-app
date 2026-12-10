from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db.models import Faction, GameSession, Player
from ..db.session import get_db
from ..schemas.sessions import SessionDetail, SessionInput, SessionOutput, SessionUpdate

router = APIRouter(prefix="/sessions", tags=["sessions"], responses={404: {"description": "Session not found"}})
Db = Annotated[Session, Depends(get_db)]








def find_session(db: Session, session_id: int) -> GameSession:
    result = db.get(GameSession, session_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return result


@router.post("", response_model=SessionOutput, status_code=status.HTTP_201_CREATED)
def create_session(payload: SessionInput, db: Db) -> GameSession:
    result = GameSession(name=payload.name)
    db.add(result)
    db.commit()
    db.refresh(result)
    return result


@router.get("", response_model=list[SessionOutput])
def list_sessions(db: Db) -> list[GameSession]:
    return list(db.scalars(select(GameSession).order_by(GameSession.id)))


@router.get("/{session_id}", response_model=SessionDetail)
def get_session(session_id: int, db: Db) -> dict:
    item = find_session(db, session_id)
    players = db.scalars(select(Player).where(Player.session_id == session_id)).all()
    factions = db.scalars(select(Faction).where(Faction.session_id == session_id)).all()
    return {"id": item.id, "name": item.name, "players": [{"id": p.id, "name": p.name} for p in players], "factions": [{"id": f.id, "name": f.name, "player_id": f.player_id} for f in factions]}


@router.patch("/{session_id}", response_model=SessionOutput)
def update_session(session_id: int, payload: SessionUpdate, db: Db) -> GameSession:
    result = find_session(db, session_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(result, key, value)
    db.commit()
    return result


@router.delete("/{session_id}", status_code=204)
def delete_session(session_id: int, db: Db) -> Response:
    db.delete(find_session(db, session_id))
    db.commit()
    return Response(status_code=204)
