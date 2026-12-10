from pydantic import MISSING, BaseModel, ConfigDict, Field


class NoteInput(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str


class NoteUpdate(BaseModel):
    title: str | MISSING = Field(default=MISSING, min_length=1, max_length=200)
    content: str | MISSING = MISSING


class NoteOutput(NoteInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int
