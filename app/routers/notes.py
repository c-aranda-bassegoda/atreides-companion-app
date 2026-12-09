from fastapi import APIRouter, status

from ..schemas import Note, NoteCreate

router = APIRouter(prefix="/notes", tags=["notes"])


@router.get("")
async def get_notes() -> list[Note]:
    # TODO: implement note persistence.
    return []


@router.post("", status_code=status.HTTP_201_CREATED)
async def store_note(payload: NoteCreate) -> Note:
    # TODO: implement note persistence.
    return Note(id=1, title=payload.title, content=payload.content)
