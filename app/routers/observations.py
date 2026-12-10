from fastapi import APIRouter, HTTPException, Response
from sqlalchemy import select

from ..db.models import (
    Faction,
    SpiceHolding,
    SpiceObservation,
    TraitorObservation,
    TreacheryObservation,
)
from ..dependencies import Db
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
from ..services import (
    create_observation,
    delete_observation,
    find_observation,
    find_participant,
    list_observations,
    save,
    update_observation,
)

router = APIRouter(
    prefix="/sessions/{session_id}",
    tags=["observations"],
    responses={
        404: {"description": "Resource not found"},
        409: {"description": "Conflicting record"},
    },
)


@router.post("/treachery-observations", response_model=TreacheryOutput, status_code=201)
def create_treachery(session_id: int, payload: TreacheryInput, db: Db) -> TreacheryObservation:
    return create_observation(
        db, TreacheryObservation, session_id, payload.model_dump()
    )


@router.get("/treachery-observations", response_model=list[TreacheryOutput])
def list_treachery(session_id: int, db: Db) -> list[TreacheryObservation]:
    return list_observations(
        db, TreacheryObservation, session_id, TreacheryObservation.id
    )


@router.get("/treachery-observations/{item_id}", response_model=TreacheryOutput)
def read_treachery(session_id: int, item_id: int, db: Db) -> TreacheryObservation:
    return find_observation(db, TreacheryObservation, session_id, item_id)


@router.patch("/treachery-observations/{item_id}", response_model=TreacheryOutput)
def update_treachery(session_id: int, item_id: int, payload: TreacheryUpdate, db: Db) -> TreacheryObservation:
    return update_observation(
        db,
        TreacheryObservation,
        session_id,
        item_id,
        payload.model_dump(exclude_unset=True),
    )


@router.delete("/treachery-observations/{item_id}", status_code=204)
def delete_treachery(session_id: int, item_id: int, db: Db) -> Response:
    delete_observation(db, TreacheryObservation, session_id, item_id)
    return Response(status_code=204)


@router.post("/traitor-observations", response_model=TraitorOutput, status_code=201)
def create_traitor(session_id: int, payload: TraitorInput, db: Db) -> TraitorObservation:
    return create_observation(db, TraitorObservation, session_id, payload.model_dump())


@router.get("/traitor-observations", response_model=list[TraitorOutput])
def list_traitor(session_id: int, db: Db) -> list[TraitorObservation]:
    return list_observations(db, TraitorObservation, session_id, TraitorObservation.id)


@router.get("/traitor-observations/{item_id}", response_model=TraitorOutput)
def read_traitor(session_id: int, item_id: int, db: Db) -> TraitorObservation:
    return find_observation(db, TraitorObservation, session_id, item_id)


@router.patch("/traitor-observations/{item_id}", response_model=TraitorOutput)
def update_traitor(session_id: int, item_id: int, payload: TraitorUpdate, db: Db) -> TraitorObservation:
    return update_observation(
        db,
        TraitorObservation,
        session_id,
        item_id,
        payload.model_dump(exclude_unset=True),
    )


@router.delete("/traitor-observations/{item_id}", status_code=204)
def delete_traitor(session_id: int, item_id: int, db: Db) -> Response:
    delete_observation(db, TraitorObservation, session_id, item_id)
    return Response(status_code=204)


@router.post("/spice-deck-observations", response_model=SpiceOutput, status_code=201)
def create_spice(session_id: int, payload: SpiceInput, db: Db) -> SpiceObservation:
    return create_observation(db, SpiceObservation, session_id, payload.model_dump())


@router.get("/spice-deck-observations", response_model=list[SpiceOutput])
def list_spice(session_id: int, db: Db) -> list[SpiceObservation]:
    return list_observations(
        db, SpiceObservation, session_id, SpiceObservation.position, SpiceObservation.id
    )


@router.get("/spice-deck-observations/{item_id}", response_model=SpiceOutput)
def read_spice(session_id: int, item_id: int, db: Db) -> SpiceObservation:
    return find_observation(db, SpiceObservation, session_id, item_id)


@router.patch("/spice-deck-observations/{item_id}", response_model=SpiceOutput)
def update_spice(session_id: int, item_id: int, payload: SpiceUpdate, db: Db) -> SpiceObservation:
    return update_observation(
        db,
        SpiceObservation,
        session_id,
        item_id,
        payload.model_dump(exclude_unset=True),
    )


@router.delete("/spice-deck-observations/{item_id}", status_code=204)
def delete_spice(session_id: int, item_id: int, db: Db) -> Response:
    delete_observation(db, SpiceObservation, session_id, item_id)
    return Response(status_code=204)


@router.get("/spice-holdings/{faction_id}", response_model=HoldingOutput)
def read_holding(session_id: int, faction_id: int, db: Db) -> SpiceHolding:
    find_participant(db, Faction, session_id, faction_id)
    item = db.scalar(
        select(SpiceHolding).where(
            SpiceHolding.session_id == session_id, SpiceHolding.faction_id == faction_id
        )
    )
    if item is None:
        raise HTTPException(status_code=404, detail="Holding not found")
    return item


@router.put("/spice-holdings/{faction_id}", response_model=HoldingOutput)
def put_holding(session_id: int, faction_id: int, payload: HoldingInput, db: Db) -> SpiceHolding:
    find_participant(db, Faction, session_id, faction_id)
    item = db.scalar(
        select(SpiceHolding).where(
            SpiceHolding.session_id == session_id, SpiceHolding.faction_id == faction_id
        )
    )
    if item is None:
        item = SpiceHolding(session_id=session_id, faction_id=faction_id)
        db.add(item)
    item.amount = payload.amount
    item.context = payload.context
    save(db)
    db.refresh(item)
    return item
