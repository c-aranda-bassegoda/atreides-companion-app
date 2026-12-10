from enum import StrEnum

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from ..models import Faction, Player
from .sessions import Db, find_session

router = APIRouter(prefix="/sessions/{session_id}", tags=["participants"], responses={404: {"description": "Resource not found"}, 409: {"description": "Conflicting record"}})


class FactionName(StrEnum):
    atreides = "atreides"
    harkonnen = "harkonnen"
    emperor = "emperor"
    fremen = "fremen"
    bene_gesserit = "bene_gesserit"
    spacing_guild = "spacing_guild"


class PlayerInput(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class PlayerOutput(PlayerInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


class FactionInput(BaseModel):
    name: FactionName
    player_id: int


class FactionOutput(FactionInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


def get_item(db: Db, model: type[Player | Faction], session_id: int, item_id: int):
    find_session(db, session_id)
    item = db.get(model, item_id)
    if item is None or item.session_id != session_id:
        raise HTTPException(status_code=404, detail="Participant not found")
    return item


def save(db: Db) -> None:
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Operation conflicts with existing records") from exc


@router.post("/players", response_model=PlayerOutput, status_code=201)
def create_player(session_id: int, payload: PlayerInput, db: Db):
    find_session(db, session_id)
    item = Player(session_id=session_id, **payload.model_dump())
    db.add(item)
    save(db)
    db.refresh(item)
    return item


@router.get("/players", response_model=list[PlayerOutput])
def list_players(session_id: int, db: Db):
    find_session(db, session_id)
    return list(db.scalars(select(Player).where(Player.session_id == session_id).order_by(Player.id)))


@router.get("/players/{item_id}", response_model=PlayerOutput)
def read_player(session_id: int, item_id: int, db: Db):
    return get_item(db, Player, session_id, item_id)


@router.patch("/players/{item_id}", response_model=PlayerOutput)
def update_player(session_id: int, item_id: int, payload: PlayerInput, db: Db):
    item = get_item(db, Player, session_id, item_id)
    item.name = payload.name
    save(db)
    return item


@router.delete("/players/{item_id}", status_code=204)
def delete_player(session_id: int, item_id: int, db: Db):
    db.delete(get_item(db, Player, session_id, item_id))
    save(db)
    return Response(status_code=204)


@router.post("/factions", response_model=FactionOutput, status_code=201)
def create_faction(session_id: int, payload: FactionInput, db: Db):
    get_item(db, Player, session_id, payload.player_id)
    item = Faction(session_id=session_id, **payload.model_dump())
    db.add(item)
    save(db)
    db.refresh(item)
    return item


@router.get("/factions", response_model=list[FactionOutput])
def list_factions(session_id: int, db: Db):
    find_session(db, session_id)
    return list(db.scalars(select(Faction).where(Faction.session_id == session_id).order_by(Faction.id)))


@router.get("/factions/{item_id}", response_model=FactionOutput)
def read_faction(session_id: int, item_id: int, db: Db):
    return get_item(db, Faction, session_id, item_id)


@router.patch("/factions/{item_id}", response_model=FactionOutput)
def update_faction(session_id: int, item_id: int, payload: FactionInput, db: Db):
    item = get_item(db, Faction, session_id, item_id)
    get_item(db, Player, session_id, payload.player_id)
    item.name = payload.name
    item.player_id = payload.player_id
    save(db)
    return item


@router.delete("/factions/{item_id}", status_code=204)
def delete_faction(session_id: int, item_id: int, db: Db):
    db.delete(get_item(db, Faction, session_id, item_id))
    save(db)
    return Response(status_code=204)
