from pydantic import MISSING, BaseModel, ConfigDict, Field


class SessionInput(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class SessionOutput(SessionInput):
    model_config = ConfigDict(from_attributes=True)
    id: int


class SessionUpdate(BaseModel):
    name: str | MISSING = Field(default=MISSING, min_length=1, max_length=200)


class SessionDetail(SessionOutput):
    players: list[dict]
    factions: list[dict]
