from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel
from sqlalchemy import select

from ..db.models import (
    Faction,
    SpiceHolding,
    SpiceObservation,
    TraitorObservation,
    TreacheryObservation,
)
from ..schemas.observations import (
    HoldingInput,
    HoldingOutput,
    SpiceInput,
    SpiceOutput,
    SpiceUpdate,
    TraitorInput,
    TraitorOutput,
    TraitorUpdate,
    TreacheryInput,
    TreacheryOutput,
    TreacheryUpdate,
)
from .participants import get_item, save
from .sessions import Db, find_session

router = APIRouter(prefix="/sessions/{session_id}", tags=["observations"], responses={404: {"description": "Resource not found"}, 409: {"description": "Conflicting record"}})
























def register_observations(path, model, input_schema, update_schema, output_schema, nullable_fields):
    def find(db, session_id, item_id):
        find_session(db, session_id)
        item = db.get(model, item_id)
        if item is None or item.session_id != session_id:
            raise HTTPException(status_code=404, detail="Observation not found")
        return item

    def create(session_id: int, payload: BaseModel, db: Db):
        find_session(db, session_id)
        values = payload.model_dump()
        if "faction_id" in values:
            get_item(db, Faction, session_id, values["faction_id"])
        item = model(session_id=session_id, **values)
        db.add(item)
        save(db)
        db.refresh(item)
        return item

    def listing(session_id: int, db: Db):
        find_session(db, session_id)
        stmt = select(model).where(model.session_id == session_id)
        stmt = stmt.order_by(model.position, model.id) if model is SpiceObservation else stmt.order_by(model.id)
        return list(db.scalars(stmt))

    def read(session_id: int, item_id: int, db: Db):
        return find(db, session_id, item_id)

    def update(session_id: int, item_id: int, payload: BaseModel, db: Db):
        item = find(db, session_id, item_id)
        values = payload.model_dump(exclude_unset=True)
        for key, value in values.items():
            if value is None and key not in nullable_fields:
                raise HTTPException(status_code=422, detail=f"{key} cannot be null")
        if "faction_id" in values:
            get_item(db, Faction, session_id, values["faction_id"])
        for key, value in values.items():
            setattr(item, key, value)
        save(db)
        return item

    def delete(session_id: int, item_id: int, db: Db):
        db.delete(find(db, session_id, item_id))
        save(db)
        return Response(status_code=204)

    create.__annotations__["payload"] = input_schema
    update.__annotations__["payload"] = update_schema
    router.add_api_route(path, create, methods=["POST"], response_model=output_schema, status_code=201, name=f"create_{model.__tablename__}")
    router.add_api_route(path, listing, methods=["GET"], response_model=list[output_schema], name=f"list_{model.__tablename__}")
    router.add_api_route(path + "/{item_id}", read, methods=["GET"], response_model=output_schema, name=f"get_{model.__tablename__}")
    router.add_api_route(path + "/{item_id}", update, methods=["PATCH"], response_model=output_schema, name=f"update_{model.__tablename__}")
    router.add_api_route(path + "/{item_id}", delete, methods=["DELETE"], status_code=204, name=f"delete_{model.__tablename__}")


register_observations("/treachery-observations", TreacheryObservation, TreacheryInput, TreacheryUpdate, TreacheryOutput, {"card_name", "context"})
register_observations("/traitor-observations", TraitorObservation, TraitorInput, TraitorUpdate, TraitorOutput, {"context"})
register_observations("/spice-deck-observations", SpiceObservation, SpiceInput, SpiceUpdate, SpiceOutput, {"context"})


@router.get("/spice-holdings/{faction_id}", response_model=HoldingOutput)
def read_holding(session_id: int, faction_id: int, db: Db):
    get_item(db, Faction, session_id, faction_id)
    item = db.scalar(select(SpiceHolding).where(SpiceHolding.session_id == session_id, SpiceHolding.faction_id == faction_id))
    if item is None:
        raise HTTPException(status_code=404, detail="Holding not found")
    return item


@router.put("/spice-holdings/{faction_id}", response_model=HoldingOutput)
def put_holding(session_id: int, faction_id: int, payload: HoldingInput, db: Db):
    get_item(db, Faction, session_id, faction_id)
    item = db.scalar(select(SpiceHolding).where(SpiceHolding.session_id == session_id, SpiceHolding.faction_id == faction_id))
    if item is None:
        item = SpiceHolding(session_id=session_id, faction_id=faction_id)
        db.add(item)
    item.amount = payload.amount
    item.context = payload.context
    save(db)
    db.refresh(item)
    return item
