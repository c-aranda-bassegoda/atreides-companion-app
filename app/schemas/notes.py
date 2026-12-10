from pydantic import BaseModel, ConfigDict, Field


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
