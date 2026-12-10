from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select

from ..models import Note
from .sessions import Db, find_session

router = APIRouter(prefix="/sessions/{session_id}/notes", tags=["notes"], responses={404: {"description": "Resource not found"}})


class NoteInput(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str


class NoteUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    content: str | None = None


class NoteOutput(NoteInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


def get_note(db: Db, session_id: int, note_id: int) -> Note:
    find_session(db, session_id)
    note = db.get(Note, note_id)
    if note is None or note.session_id != session_id:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.post("", response_model=NoteOutput, status_code=201)
def create_note(session_id: int, payload: NoteInput, db: Db) -> Note:
    find_session(db, session_id)
    note = Note(session_id=session_id, **payload.model_dump())
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


@router.get("", response_model=list[NoteOutput])
def list_notes(session_id: int, db: Db) -> list[Note]:
    find_session(db, session_id)
    return list(db.scalars(select(Note).where(Note.session_id == session_id).order_by(Note.id)))


@router.get("/{note_id}", response_model=NoteOutput)
def read_note(session_id: int, note_id: int, db: Db) -> Note:
    return get_note(db, session_id, note_id)


@router.patch("/{note_id}", response_model=NoteOutput)
def update_note(session_id: int, note_id: int, payload: NoteUpdate, db: Db) -> Note:
    note = get_note(db, session_id, note_id)
    for key, value in payload.model_dump(exclude_unset=True).items():
        if value is None:
            raise HTTPException(status_code=422, detail=f"{key} cannot be null")
        setattr(note, key, value)
    db.commit()
    return note


@router.delete("/{note_id}", status_code=204)
def delete_note(session_id: int, note_id: int, db: Db) -> Response:
    db.delete(get_note(db, session_id, note_id))
    db.commit()
    return Response(status_code=204)
