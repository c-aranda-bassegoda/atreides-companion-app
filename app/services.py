from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .db.models import Faction, GameSession, Player


def find_session(db: Session, session_id: int) -> GameSession:
    result = db.get(GameSession, session_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return result


def find_participant(db: Session, model: type[Player | Faction], session_id: int, item_id: int):
    find_session(db, session_id)
    item = db.get(model, item_id)
    if item is None or item.session_id != session_id:
        raise HTTPException(status_code=404, detail="Participant not found")
    return item


def save(db: Session) -> None:
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Operation conflicts with existing records") from exc


def find_observation(db: Session, model, session_id: int, item_id: int):
    find_session(db, session_id)
    item = db.get(model, item_id)
    if item is None or item.session_id != session_id:
        raise HTTPException(status_code=404, detail="Observation not found")
    return item


def create_observation(db: Session, model, session_id: int, values: dict):
    find_session(db, session_id)
    if "faction_id" in values:
        find_participant(db, Faction, session_id, values["faction_id"])
    item = model(session_id=session_id, **values)
    db.add(item)
    save(db)
    db.refresh(item)
    return item


def list_observations(db: Session, model, session_id: int, *order_by):
    find_session(db, session_id)
    return list(db.scalars(select(model).where(model.session_id == session_id).order_by(*order_by)))


def update_observation(db: Session, model, session_id: int, item_id: int, values: dict):
    item = find_observation(db, model, session_id, item_id)
    if "faction_id" in values:
        find_participant(db, Faction, session_id, values["faction_id"])
    for key, value in values.items():
        setattr(item, key, value)
    save(db)
    return item


def delete_observation(db: Session, model, session_id: int, item_id: int) -> None:
    db.delete(find_observation(db, model, session_id, item_id))
    save(db)
